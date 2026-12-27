"""
Verifies the simulated database against the specification (checks 1-19) and
writes the realism report.

    python simulation/verify_simulation.py [--db PATH]

Prints PASS/FAIL per check with counts and up to 10 offenders, writes
simulation/realism_report.txt and exits non-zero if any check fails. The live
API checks (16-19) run inside a transaction that is rolled back, so logging in
leaves no tokens or other rows behind.
"""
import argparse
import datetime as dt
import os
import re
import statistics
import sys
from collections import Counter, defaultdict

import sim_common as sc
from sim_common import TERMS, PKT, term_label

FAILS = []
REPORT = []


def check(num, name, offenders, detail=''):
    offenders = list(offenders)
    ok = not offenders
    line = f"{'PASS' if ok else 'FAIL'}  [{num:>2}] {name}" + (f' ({detail})' if detail else '')
    print(line, flush=True)
    if not ok:
        FAILS.append(num)
        print(f'        {len(offenders)} offender(s); first 10:')
        for o in offenders[:10]:
            print('         -', o)


def rep(line=''):
    REPORT.append(line)
    print(line)


TERM_INDEX = {term_label(i): i for i in range(len(TERMS))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db')
    args = ap.parse_args()
    sc.setup_django(args.db)
    from django.conf import settings
    settings.ALLOWED_HOSTS = list(settings.ALLOWED_HOSTS) + ['testserver']
    from content import load
    from content.curriculum import (COURSE_META, PREREQS, PLANS, TEMPLATES, THEORY_CATEGORY_NAMES,
                                    LAB_CATEGORY_NAMES, LOADS)
    from core.models import (User, Program, GraduateAttribute, ProgramObjective, Course, MarksCategory, UnitItem,
                             InstructorCourse, CourseAssignment, CLO, OBEQuestion, CourseStudent, StudentMark,
                             OBEStudentMark, FinalResult, SemesterPlan, AdmissionStudent, Student, InstructorProfile)
    from core.views import (_sheet_course_total, _submission_check, _grading_structure_errors, READY1_SCALE,
                            _marks_with_unit, _marks_with_question, _graduated_batches, prefetch_instructor_course)
    outlines = load()
    sem_of, _slots = sc.plan_index(PLANS)
    programs = {p.code: p for p in Program.objects.all()}

    # ── shared data ───────────────────────────────────────────────────────
    ics = list(InstructorCourse.objects.select_related('program', 'catalog_course', 'instructor__user'))
    ic_by_id = {ic.pk: ic for ic in ics}
    units = {}
    for ui in UnitItem.objects.select_related('category'):
        units[ui.pk] = ui
    cats = defaultdict(list)
    for c in MarksCategory.objects.order_by('order'):
        cats[c.course_id].append(c)
    unit_by_cat = defaultdict(list)
    for ui in units.values():
        unit_by_cat[ui.category_id].append(ui)
    questions = list(OBEQuestion.objects.all())
    q_by_ic = defaultdict(list)
    for q in questions:
        q_by_ic[q.course_id].append(q)
    q_by_id = {q.pk: q for q in questions}
    clos = defaultdict(list)
    for c in CLO.objects.select_related('mapped_ga__program').order_by('order'):
        clos[c.course_id].append(c)
    roster = defaultdict(list)
    cs_all = list(CourseStudent.objects.all())
    cs_by_id = {c.pk: c for c in cs_all}
    for c in cs_all:
        roster[c.course_id].append(c)
    finals = list(FinalResult.objects.all())

    # ═════ Structure ═════════════════════════════════════════════════════
    bad = []
    for course in Course.objects.select_related('program'):
        cl = cats[course.pk]
        lab = course.subtype == 'lab'
        if lab != course.code.endswith('L'):
            bad.append(f'{course.code}/{course.program.code}: subtype {course.subtype}')
        names = [c.name for c in cl]
        if names != (LAB_CATEGORY_NAMES if lab else THEORY_CATEGORY_NAMES):
            bad.append(f'{course.code}/{course.program.code}: categories {names}')
        if round(sum(c.percentage for c in cl), 2) != 100:
            bad.append(f'{course.code}/{course.program.code}: percentages sum {sum(c.percentage for c in cl)}')
        for c in cl:
            us = sorted(unit_by_cat[c.pk], key=lambda u: u.unit_no)
            if c.percentage > 0:
                if [u.unit_no for u in us] != list(range(1, c.units + 1)):
                    bad.append(f'{course.code} {c.name}: units {[u.unit_no for u in us]} for {c.units}')
                if round(sum(u.weightage for u in us), 2) != 100:
                    bad.append(f'{course.code} {c.name}: weightages {sum(u.weightage for u in us)}')
                for u in us:
                    if u.passing != u.total_marks / 2:
                        bad.append(f'{course.code} {c.name}-{u.unit_no}: passing {u.passing}')
            elif c.units or us:
                bad.append(f'{course.code} {c.name}: unused category with units')
    check(1, 'Catalog marking structures, category lists and lab/theory subtypes', bad,
          f'{Course.objects.count()} catalog courses')

    bad = []
    course_gas = {c.pk: {g.pk for g in c.mapped_gas.all()} for c in Course.objects.prefetch_related('mapped_gas')}
    for ic in ics:
        cl = clos[ic.pk]
        lab = ic.course_type == 'Lab'
        if not ((2 <= len(cl) <= 3) if lab else (3 <= len(cl) <= 5)) or len(cl) != ic.clo_count:
            bad.append(f'{ic.frontend_id}: {len(cl)} CLOs, clo_count {ic.clo_count}')
        for c in cl:
            if not c.mapped_ga or c.mapped_ga.program_id != ic.program_id:
                bad.append(f'{ic.frontend_id} {c.code}: GA {c.mapped_ga}')
        if {c.mapped_ga_id for c in cl} != course_gas[ic.catalog_course_id]:
            bad.append(f'{ic.frontend_id}: Course.mapped_gas differs from CLO GAs')
    check(2, 'Offering CLOs: count, program GA and Course.mapped_gas', bad, f'{len(ics)} offerings')

    bad = []
    generic = re.compile(r'^Question \d+$', re.I)
    for ic in ics:
        cl = {c.code for c in clos[ic.pk]}
        seen = set()
        for q in q_by_ic[ic.pk]:
            ui = units.get(q.unit_item_id)
            if not ui or ui.category.course_id != ic.catalog_course_id:
                bad.append(f'{ic.frontend_id} {q.frontend_id}: unit item not on the catalog course')
                continue
            if ui.category.name != q.category_name or ui.unit_no != q.unit_no:
                bad.append(f'{ic.frontend_id} {q.frontend_id}: category/unit mismatch')
            if len(q.mapped_clos) != 1 or q.mapped_clos[0] not in cl or q.mapped_clos[0] not in ui.mapped_clos:
                bad.append(f'{ic.frontend_id} {q.question_name[:40]}: mapped_clos {q.mapped_clos} / unit {ui.mapped_clos}')
            # Questions are named by their place in the unit (Q1, Q2, ...): unique within it.
            name = (q.category_name, q.unit_no, q.question_name)
            if generic.match(q.question_name.strip()) or name in seen or len(q.question_name) > 200:
                bad.append(f'{ic.frontend_id}: bad name {q.category_name} {q.unit_no} {q.question_name[:60]}')
            seen.add(name)
    check(3, 'Questions: unit link, exactly one valid CLO in the unit blueprint, names unique in each unit', bad,
          f'{len(questions)} questions')

    bad = []
    for ic in ics:
        by_unit = defaultdict(list)
        for q in q_by_ic[ic.pk]:
            by_unit[q.unit_item_id].append(q)
        for c in cats[ic.catalog_course_id]:
            if c.percentage <= 0:
                continue
            for u in unit_by_cat[c.pk]:
                qs = by_unit.get(u.pk, [])
                if abs(sum(q.max_marks for q in qs) - u.total_marks) > 1e-9:
                    bad.append(f'{ic.frontend_id} {c.name}-{u.unit_no}: {sum(q.max_marks for q in qs)} != {u.total_marks}')
                if {cl for q in qs for cl in q.mapped_clos} != set(u.mapped_clos):
                    bad.append(f'{ic.frontend_id} {c.name}-{u.unit_no}: CLOs used differ from unit blueprint')
    check(4, "Each unit's question marks add up to its total marks (and cover the unit's CLOs)", bad)

    bad = []
    for ic in ics:
        per = defaultdict(list)
        for q in q_by_ic[ic.pk]:
            per[q.mapped_clos[0]].append(q.category_name)
        for c in clos[ic.pk]:
            if len(per[c.code]) < 3 or len(set(per[c.code])) < 2:
                bad.append(f'{ic.frontend_id} {c.code}: {len(per[c.code])} questions in {len(set(per[c.code]))} categories')
        fin = {q.mapped_clos[0] for q in q_by_ic[ic.pk] if q.category_name == 'Final'}
        mid = {q.mapped_clos[0] for q in q_by_ic[ic.pk] if q.category_name == 'Mid Term'}
        if fin != {c.code for c in clos[ic.pk]}:
            bad.append(f'{ic.frontend_id}: Final covers {sorted(fin)}')
        if len(mid) < 2:
            bad.append(f'{ic.frontend_id}: Mid covers {sorted(mid)}')
    check(5, 'Every CLO: 3+ questions in 2+ categories; Final covers all CLOs; Mid covers 2+', bad)

    bad = []
    for code, prog in programs.items():
        per_ga = defaultdict(set)
        for course in Course.objects.filter(program=prog).prefetch_related('mapped_gas'):
            for g in course.mapped_gas.all():
                per_ga[g.ga_id].add(course.code)
        for n in range(1, 11):
            k = f'GA-{code}-{n}'
            if len(per_ga[k]) < 4:
                bad.append(f'{k}: {len(per_ga[k])} courses')
        mapped = set()
        for po in ProgramObjective.objects.filter(program=prog).prefetch_related('ga_mappings__graduate_attribute'):
            gas = [m.graduate_attribute for m in po.ga_mappings.all()]
            if not 2 <= len(gas) <= 4 or any(g.program_id != prog.pk for g in gas):
                bad.append(f'{code} {po.code}: maps {len(gas)} GAs')
            mapped |= {g.ga_id for g in gas}
        missing = {f'GA-{code}-{n}' for n in range(1, 11)} - mapped
        if missing:
            bad.append(f'{code}: GAs not mapped by any PO: {sorted(missing)}')
    check(6, 'GA coverage: 4+ catalog courses per GA per program; POs map 2-4 GAs covering all 10', bad)

    bad = []
    for code, prog in programs.items():
        plans = {p.semester: p.course_codes for p in SemesterPlan.objects.filter(program=prog)}
        if sorted(plans) != sorted(sc.SEMESTER_LABELS):
            bad.append(f'{code}: plans for {sorted(plans)}')
        listed = [c for codes in plans.values() for c in codes]
        catalog = sorted(Course.objects.filter(program=prog).values_list('code', flat=True))
        if sorted(listed) != catalog or len(listed) != len(set(listed)):
            bad.append(f'{code}: plan codes differ from catalog')
    check(7, 'SemesterPlan for 3 programs x 8 semesters listing every catalog code once', bad)

    # ═════ Offerings and timeline ════════════════════════════════════════
    bad = []
    cas = {(a.instructor_id, a.course_id, a.program_id, a.academic_year) for a in CourseAssignment.objects.all()}
    seen = Counter()
    for ic in ics:
        want = (f'course-assigned-{ic.code}-{ic.instructor.employee_id}-{ic.program.code.lower()}-'
                f'{ic.academic_year.lower()}')
        if ic.frontend_id != want or not re.fullmatch(r'(Spring|Fall)-\d{4}', ic.academic_year):
            bad.append(f'{ic.frontend_id} != {want}')
        if (ic.instructor_id, ic.catalog_course_id, ic.program_id, ic.academic_year) not in cas:
            bad.append(f'{ic.frontend_id}: no matching CourseAssignment')
        if ic.semester != sc.SEMESTER_LABELS[sem_of[ic.program.code][ic.code] - 1]:
            bad.append(f'{ic.frontend_id}: semester {ic.semester!r}')
        seen[(ic.code, ic.program_id, ic.academic_year)] += 1
    bad += [f'{k}: {v} sections' for k, v in seen.items() if v != 1]
    check(8, 'frontend_id formula, matching CourseAssignment, semester set, one section per course/program/term', bad)

    # Enrolment history per student.
    adm_term = {}
    for a in AdmissionStudent.objects.all():
        m = re.match(r'(SP|FA)(\d\d)', a.reg_no)
        adm_term[a.reg_no] = TERM_INDEX[f"{'Spring' if m.group(1) == 'SP' else 'Fall'}-20{m.group(2)}"]
    enrol = defaultdict(list)   # reg -> [(term, code, ic)]
    for c in cs_all:
        ic = ic_by_id[c.course_id]
        enrol[c.reg_no].append((TERM_INDEX[ic.academic_year], ic.code, ic, c))
    results = defaultdict(dict)  # reg -> {(term, code): grade}
    for r in finals:
        results[r.student_reg_no][(TERM_INDEX[r.academic_year], r.course_code)] = r.grade_letter
    credits_of = {ic.code: ic.credit_hours for ic in ics}
    points_of = {g: p for g, _th, p in READY1_SCALE}

    def caps(reg, t):
        """(credit cap, retake cap) for a term: 15 and 3 on probation (CGPA below 2.00
        over each course's latest graded attempt before the term), else 21 and 2."""
        latest = {}
        for (tt, cc), g in sorted(results[reg].items()):
            if tt < t and g != 'W':
                latest[cc] = g
        cr = sum(credits_of[c] for c in latest)
        if cr and sum(points_of[g] * credits_of[c] for c, g in latest.items()) / cr < 2.0:
            return 15, 3
        return 21, 2

    bad = []
    dropouts = set()
    last = len(TERMS) - 1
    retakes_in = defaultdict(int)
    for reg, rows in enrol.items():
        rows.sort(key=lambda x: (x[0], x[1]))
        terms = sorted({t for t, *_ in rows})
        if terms[0] < adm_term[reg]:
            bad.append(f'{reg}: enrolled before admission')
        if terms != list(range(adm_term[reg], terms[-1] + 1)):
            bad.append(f'{reg}: gap in enrolment terms {terms}')
        if terms[-1] < last:
            dropouts.add(reg)
        seen_pairs = Counter((t, c) for t, c, *_ in rows)
        bad += [f'{reg}: twice in {c} in term {t}' for (t, c), n in seen_pairs.items() if n > 1]
        load = defaultdict(int)
        for t, code, ic, c in rows:
            load[t] += ic.credit_hours
            prior = [(tt, g) for (tt, cc), g in results[reg].items() if cc == code and tt < t]
            if any(g not in ('F', 'W') for _tt, g in prior):
                bad.append(f'{reg}: retook passed course {code} in {term_label(t)}')
            if prior:
                retakes_in[(reg, t)] += 1
            for p in PREREQS.get(code, []):
                if not any(cc == p and tt < t and g not in ('F', 'W') for (tt, cc), g in results[reg].items()):
                    bad.append(f'{reg}: {code} in {term_label(t)} without passing {p}')
        bad += [f'{reg}: {v} credit hours in {term_label(t)} (cap {caps(reg, t)[0]})'
                for t, v in load.items() if v > caps(reg, t)[0]]
    # Every F or W is followed by a retake, a dropout, or is still waiting behind the retake cap.
    for reg, res in results.items():
        for (t, code), g in res.items():
            if g not in ('F', 'W'):
                continue
            later = [tt for tt, cc, *_ in enrol[reg] if cc == code and tt > t]
            if later or reg in dropouts or t == last:
                continue
            for tt in range(t + 1, last + 1):
                if retakes_in[(reg, tt)] < caps(reg, tt)[1] and any(c[0] == tt for c in enrol[reg]):
                    bad.append(f'{reg}: {g} in {code} ({term_label(t)}) not retaken in {term_label(tt)} '
                               f'with only {retakes_in[(reg, tt)]} retakes')
                    break
    per_intake = Counter(re.match(r'[A-Z]{2}\d\d-[A-Z]+', r).group() for r in dropouts)
    if len(set(per_intake.values())) < 2:
        bad.append(f'dropouts are the same in every intake: {dict(per_intake)}')
    check(9, 'Enrolment: admission term, no duplicates, no passed retakes, prerequisites, credit and retake caps '
             '(probation 15 cr / 3 retakes), dropouts vary by intake, retakes', bad,
          f'{len(cs_all)} enrolments, {len(dropouts)} dropouts')

    bad = []
    teachers = {p.pk: p for p in InstructorProfile.objects.select_related('user')}
    loads = defaultdict(lambda: defaultdict(list))
    for ic in ics:
        loads[ic.instructor_id][ic.academic_year].append(ic)
    for pid, per in loads.items():
        p = teachers[pid]
        lo, hi = LOADS[p.designation]
        first = min(TERM_INDEX[y] for y in per)
        for t in range(first, last + 1):
            n = len(per.get(term_label(t), []))
            if not lo <= n <= hi:
                bad.append(f'{p.employee_id} {p.designation}: {n} sections in {term_label(t)}')
        if p.designation == 'Lab Engineer' and any(ic.course_type != 'Lab' for v in per.values() for ic in v):
            bad.append(f'{p.employee_id}: lab engineer teaching theory')
    check(10, 'Teacher loads within designation limits every term; lab engineers teach labs only', bad,
          f'{len(teachers)} teachers')

    # ═════ Marks and results ═════════════════════════════════════════════
    bad = []
    om_rows = list(OBEStudentMark.objects.values_list('student_id', 'question_id', 'score'))
    om_by_student = defaultdict(dict)
    for sid, qid, score in om_rows:
        om_by_student[sid][qid] = score
        q = q_by_id[qid]
        if not 0 <= score <= q.max_marks or abs(score * 2 - round(score * 2)) > 1e-9:
            bad.append(f'mark {score} on {q.frontend_id} (max {q.max_marks})')
    mid_start = {term_label(t): sc.at(sc.calendar(t)['mid'][0], 0) for t in range(len(TERMS))}
    for c in cs_all:
        ic = ic_by_id[c.course_id]
        qs = q_by_ic[ic.pk]
        got = om_by_student[c.pk]
        if not c.result_status:
            if len(got) != len(qs):
                bad.append(f'{ic.frontend_id} {c.reg_no}: {len(got)} of {len(qs)} question marks')
        elif c.result_status == 'withdrawn':
            for qid in got:
                q = q_by_id[qid]
                made = dt.datetime.fromtimestamp(int(q.frontend_id.split('-')[1]) / 1000, tz=PKT)
                if q.category_name in ('Mid Term', 'Final') or made >= mid_start[ic.academic_year]:
                    bad.append(f'{ic.frontend_id} {c.reg_no}: withdrawn student has a mark in {q.category_name}-{q.unit_no}')
                    break
        elif c.result_status == 'absent':
            if any(q_by_id[qid].category_name == 'Final' for qid in got):
                bad.append(f'{ic.frontend_id} {c.reg_no}: absent student has final marks')
            if len(got) != sum(1 for q in qs if q.category_name != 'Final'):
                bad.append(f'{ic.frontend_id} {c.reg_no}: absent student missing non-final marks')
    sums = defaultdict(float)
    for sid, qid, score in om_rows:
        sums[(sid, q_by_id[qid].unit_item_id)] += score
    sm_rows = list(StudentMark.objects.values_list('student_id', 'unit_item_id', 'score'))
    sm_keys = set()
    for sid, uid, score in sm_rows:
        sm_keys.add((sid, uid))
        if abs(sums.get((sid, uid), -1) - score) > 1e-9:
            bad.append(f'StudentMark {sid}/{uid} = {score}, questions sum {sums.get((sid, uid))}')
    bad += [f'unit {k} has question marks but no StudentMark' for k in sums if k not in sm_keys]
    check(11, 'Marks complete for regular students; W only before mid; absent without final; 0..max in 0.5 steps; '
              'StudentMark = sum', bad, f'{len(om_rows)} question marks, {len(sm_rows)} unit marks')

    def prefetched(ids):
        return list(prefetch_instructor_course(InstructorCourse.objects.filter(pk__in=ids)))

    bad = []
    handed = [ic.pk for ic in ics if ic.status == 'closed' or ic.submitted_at]
    for ic in prefetched(handed):
        chk = _submission_check(ic)
        if chk['errors'] or chk['missing'] or chk['warnings'] or _grading_structure_errors(ic):
            bad.append(f"{ic.frontend_id}: {chk['errors'] or chk['missing'] or chk['warnings']}")
    check(12, '_submission_check and _grading_structure_errors clean for every submitted or closed offering', bad,
          f'{len(handed)} offerings')

    bad = []
    fr = {(r.student_reg_no, r.course_code, r.academic_year): r for r in finals}
    closed = [ic.pk for ic in ics if ic.status == 'closed']
    for ic in prefetched(closed):
        for s in ic.students.all():
            r = fr.get((s.reg_no, ic.code, ic.academic_year))
            if not r or r.source_course_id != ic.pk:
                bad.append(f'{ic.frontend_id} {s.reg_no}: no FinalResult')
                continue
            tot = _sheet_course_total(s)['total']
            grade = next(g for g, th, _p in READY1_SCALE if tot >= th)
            if s.result_status == 'withdrawn':
                grade = 'W'
            if r.final_percentage != round(tot, 2) or r.grade_letter != grade:
                bad.append(f'{ic.frontend_id} {s.reg_no}: {r.final_percentage}/{r.grade_letter} vs {round(tot, 2)}/{grade}')
    check(13, 'FinalResult for every student of every closed offering, matching the sheet total and READY1 grade', bad,
          f'{len(finals)} results')

    bad = []
    fa26 = [ic for ic in ics if ic.academic_year == 'Fall-2026']
    eighth = [ic for ic in fa26 if ic.semester == '8th']
    others = [ic for ic in fa26 if ic.semester != '8th']
    bad += [f'{ic.frontend_id}: 8th semester not closed' for ic in eighth if ic.status != 'closed' or not ic.submitted_at]
    returned = [ic for ic in others if ic.returned_at]
    submitted = [ic for ic in others if ic.submitted_at and ic.status == 'active']
    active = [ic for ic in others if not ic.submitted_at and ic.status == 'active']
    if len(returned) != 2:
        bad.append(f'{len(returned)} returned sections')
    for ic in returned:
        if ic.submitted_at or ic.status != 'active' or ic.returned_at.astimezone(PKT).date() != dt.date(2026, 12, 12) \
                or not ic.return_note:
            bad.append(f'{ic.frontend_id}: returned state wrong')
    if len({ic.instructor_id for ic in returned}) != 2 or len({ic.program_id for ic in returned}) != 2:
        bad.append('returned sections not from different teachers and programs')
    share = len(submitted) / len(others) if others else 0
    if not 0.55 <= share <= 0.65:
        bad.append(f'submitted share {share:.2f}')
    if any(ic.status == 'closed' for ic in others):
        bad.append('a non-8th FA26 section is closed')
    for code, prog in programs.items():
        if 'SP23' not in _graduated_batches(prog):
            bad.append(f'SP23 not graduated in {code}')
    check(14, 'FA26 states: 8th semester finalized, ~60% submitted, exactly 2 returned, rest active; SP23 graduated', bad,
          f'{len(eighth)} finalized, {len(submitted)} submitted ({share:.0%}), {len(returned)} returned, {len(active)} active')

    bad = []
    from django.apps import apps
    from django.db import models as djm
    limit = dt.datetime(2026, 12, 14, 0, 0, tzinfo=PKT)
    for model in apps.get_models():
        for f in model._meta.get_fields():
            if isinstance(f, (djm.DateTimeField, djm.DateField)) and getattr(f, 'concrete', False):
                v = model.objects.aggregate(m=djm.Max(f.name))['m']
                if v is None:
                    continue
                if isinstance(v, dt.datetime):
                    late = v > limit
                else:
                    late = v > dt.date(2026, 12, 13)
                if late:
                    bad.append(f'{model.__name__}.{f.name} max {v}')
    first_ic = {}
    for reg, rows in enrol.items():
        first_ic[reg] = min(ic.created_at for _t, _c, ic, _cs in rows)
    stu_user = {s.user_id: s.reg_no for s in Student.objects.all()}
    first_ca = defaultdict(lambda: None)
    for a in CourseAssignment.objects.select_related('instructor'):
        cur = first_ca[a.instructor.user_id]
        first_ca[a.instructor.user_id] = a.created_at if cur is None else min(cur, a.created_at)
    adm_created = {a.reg_no: a.created_at for a in AdmissionStudent.objects.all()}
    for u in User.objects.all():
        if u.role == 'student':
            reg = stu_user[u.pk]
            if not (adm_created[reg] <= u.date_joined < first_ic[reg]):
                bad.append(f'{u.email}: joined {u.date_joined}, first course {first_ic[reg]}')
        elif u.role == 'instructor':
            if first_ca[u.pk] and not u.date_joined < first_ca[u.pk]:
                bad.append(f'{u.email}: joined after first assignment')
        if u.last_login and u.last_login < u.date_joined:
            bad.append(f'{u.email}: last login before joining')
    check(15, 'No timestamp after 2026-12-13; every date_joined precedes the user\'s first activity', bad)

    live_checks(teachers)

    realism(ics, finals, cs_all, clos, q_by_ic, om_by_student, enrol, dropouts, loads, teachers, programs)

    print()
    print('ALL CHECKS PASSED' if not FAILS else f'FAILED CHECKS: {sorted(set(FAILS))}')
    sys.exit(1 if FAILS else 0)


def live_checks(teachers):
    from django.db import transaction
    from django.test.utils import override_settings
    from rest_framework.test import APIClient
    from core.models import (InstructorCourse, CourseStudent, FinalResult, InstructorProfile, Program, AdmissionStudent,
                             User)

    class Rollback(Exception):
        pass

    try:
        with override_settings(ALLOWED_HOSTS=['*'], CACHES={'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}):
            with transaction.atomic():
                _live(teachers)
                raise Rollback()
    except Rollback:
        pass


def _live(teachers):
    from rest_framework.test import APIClient
    from core.models import (InstructorCourse, CourseStudent, FinalResult, Program, AdmissionStudent, User,
                             InstructorProfile, OBEStudentMark)

    def client_for(user):
        c = APIClient(raise_request_exception=False)
        c.force_authenticate(user=user)
        return c

    # 16: logins
    bad = []
    le = InstructorProfile.objects.filter(designation='Lab Engineer').order_by('employee_id').first()
    fa26 = AdmissionStudent.objects.filter(reg_no__startswith='FA26').order_by('reg_no').first()
    repeat = (CourseStudent.objects.filter(reg_no__in=FinalResult.objects.filter(grade_letter='F')
                                           .values('student_reg_no')).order_by('reg_no').first())
    emails = ['computing@test.com', 'qa@test.com', 'admission@test.com', 'teacher1@test.com', le.user.email,
              'student1@test.com', User.objects.get(student_profile__reg_no=fa26.reg_no).email,
              User.objects.get(student_profile__reg_no=repeat.reg_no).email]
    anon = APIClient()
    for e in emails:
        r = anon.post('/api/auth/login/', {'email': e, 'password': 'zeeshan123'}, format='json')
        if r.status_code != 200 or 'access' not in r.json():
            bad.append(f'{e}: {r.status_code}')
    check(16, 'Login returns 200 and a token', bad, ', '.join(emails))

    # 17: teacher dashboards create no stub courses
    bad = []
    before = InstructorCourse.objects.count()
    for p in InstructorProfile.objects.select_related('user').order_by('employee_id'):
        r = client_for(p.user).get('/api/instructor/courses/')
        if r.status_code != 200:
            bad.append(f'{p.employee_id}: {r.status_code}')
            continue
        got = {c['id'] for c in r.json()}
        want = set(InstructorCourse.objects.filter(instructor=p, academic_year='Fall-2026', status='active',
                                                   submitted_at__isnull=True).values_list('frontend_id', flat=True))
        if got != want:
            bad.append(f'{p.employee_id}: sees {sorted(got)} expected {sorted(want)}')
    after = InstructorCourse.objects.count()
    if after != before:
        bad.append(f'InstructorCourse count {before} -> {after}')
    check(17, 'Every teacher\'s course list: no duplicate stubs, exactly their active unsubmitted FA26 sections', bad,
          f'{before} offerings before and {after} after')

    # 18: student endpoints for a sample of 20
    bad = []
    regs = []
    for status in ('withdrawn', 'absent'):
        regs += list(CourseStudent.objects.filter(result_status=status).order_by('reg_no')
                     .values_list('reg_no', flat=True)[:2])
    regs += list(FinalResult.objects.filter(grade_letter='F').order_by('student_reg_no')
                 .values_list('student_reg_no', flat=True).distinct()[:4])
    regs += ['SP23-BSCS-001', 'FA26-BSSE-001']
    pool = sorted(AdmissionStudent.objects.values_list('reg_no', flat=True))
    step = max(1, len(pool) // 12)
    regs += pool[::step]
    regs = list(dict.fromkeys(regs))[:20]
    for reg in regs:
        u = User.objects.get(student_profile__reg_no=reg)
        c = client_for(u)
        r = c.get('/api/student/courses/')
        if r.status_code != 200:
            n = OBEStudentMark.objects.filter(student__reg_no=reg).count()
            bad.append(f'{reg}: /api/student/courses/ returned {r.status_code} ({n} question marks; '
                       f'app bug core/views.py:2089, see README)')
            r2 = c.get('/api/reports/final-results/')
            res = {(x.course_code, x.academic_year): x.grade_letter for x in FinalResult.objects.filter(student_reg_no=reg)}
            if r2.status_code != 200 or {(x['courseCode'], x['academicYear']): x['grade'] for x in r2.json()['results']} != res:
                bad.append(f'{reg}: final-results endpoint mismatch')
            continue
        got = {(x['code'], x['academicYear']): x for x in r.json()}
        want = {(cs.course.code, cs.course.academic_year): cs for cs in
                CourseStudent.objects.filter(reg_no=reg).select_related('course')}
        if set(got) != set(want):
            bad.append(f'{reg}: course list differs')
        res = {(x.course_code, x.academic_year): x.grade_letter for x in FinalResult.objects.filter(student_reg_no=reg)}
        for k, x in got.items():
            if k in res and x['grade'] != res[k]:
                bad.append(f'{reg} {k}: dashboard {x["grade"]} vs transcript {res[k]}')
        r2 = c.get('/api/reports/final-results/')
        if r2.status_code != 200 or r2.json()['count'] != len(res) or \
                {(x['courseCode'], x['academicYear']): x['grade'] for x in r2.json()['results']} != res:
            bad.append(f'{reg}: final-results endpoint mismatch')
    check(18, 'Student courses and final-results endpoints match the records (20 students incl. W, absent, repeaters)',
          bad, ', '.join(regs))

    # 19: reports
    bad = []
    qa = client_for(User.objects.get(email='qa@test.com'))
    admin = client_for(User.objects.get(email='computing@test.com'))

    def get(c, path, **params):
        r = c.get(path, params)
        if r.status_code != 200:
            bad.append(f'{path} {params}: {r.status_code}')
            return None
        return r.json()

    def varied(name, values):
        values = [v for v in values if v is not None]
        if not values:
            bad.append(f'{name}: empty')
        elif len(set(values)) < 2:
            bad.append(f'{name}: uniform {values[:3]}')

    summary = []
    for prog in ['bscs', 'bsai', 'bsse']:
        d = get(qa, '/api/reports/program-ga-attainment/', programId=prog)
        if d:
            varied(f'{prog} program GA', [a['averageAttainment'] for a in d['attributes']])
            summary.append((prog, {a['id'].split('-')[-1]: a['averageAttainment'] for a in d['attributes']}))
        d = get(qa, '/api/reports/program-ga-attainment-by-semester/', programId=prog)
        if d:
            varied(f'{prog} GA by semester', [a['averageAttainment'] for s in d['semesters'] for a in s['attributes']])
        for batch in ['sp23', 'fa24', 'sp26']:
            d = get(qa, '/api/reports/batch-ga-attainment/', batch=batch, departmentId='computing', programId=prog)
            if d:
                varied(f'{prog} {batch} batch GA', [a['averageAttainment'] for a in d['attributes']])
        d = get(qa, '/api/reports/course-attainment/', courseCode='CMC251', programId=prog)
        if d:
            varied(f'{prog} CMC251 course attainment', [c['attainmentPercentage'] for c in d['clos']])
        d = get(qa, '/api/reports/clo-cqi/', departmentId='computing', programId=prog, academicYear='Spring-2026')
        if d:
            varied(f'{prog} CLO CQI', [c['passed'] for co in d['courses'] for c in co['clos']])
        d = get(qa, '/api/reports/po-attainment/', programId=prog)
        if d:
            varied(f'{prog} PO attainment', [p['directPercent'] for p in d['pos']])
        d = get(admin, '/api/reports/at-risk-students/', programId=prog)
        if d:
            varied(f'{prog} at-risk', [len(s['failedCLOs']) for s in d['students']])
        d = get(qa, '/api/reports/cohort-ga/', programId=prog)
        if d:
            varied(f'{prog} cohort-level GA (direct)', [a['direct'] for a in d['attributes']])
            if 'SP23' not in d['graduatedBatches']:
                bad.append(f'{prog} cohort-level GA: SP23 not graduated')
    check(19, 'QA and admin reports return 200 with non-empty, non-uniform data for each program', bad)
    LIVE['ga'] = summary


LIVE = {}


def realism(ics, finals, cs_all, clos, q_by_ic, om_by_student, enrol, dropouts, loads, teachers, programs):
    from content.curriculum import COURSE_META
    from core.views import ATTAINMENT_THRESHOLD
    rep()
    rep('=' * 78)
    rep('REALISM REPORT')
    rep('=' * 78)
    fr_by_ic = defaultdict(list)
    for r in finals:
        fr_by_ic[r.source_course_id].append(r)
    cs_by_ic = defaultdict(list)
    for c in cs_all:
        cs_by_ic[c.course_id].append(c)
    rep('\nPer term (targets: section averages 63-75%, 0-4 repeaters per section)')
    rep(f"{'term':<12}{'sections':>9}{'students':>9}{'enrol':>7}{'retakes':>8}{'W':>4}{'abs':>5}{'drop':>5}"
        f"{'avg p10':>9}{'median':>8}{'p90':>6}{'rep>4':>6}")
    repeat_of = {}
    for reg, rows in enrol.items():
        seen = set()
        for t, code, ic, c in sorted(rows, key=lambda x: x[0]):
            repeat_of[c.pk] = code in seen
            seen.add(code)
    last_term = {reg: max(t for t, *_ in rows) for reg, rows in enrol.items()}
    for t in range(len(TERMS)):
        tl = term_label(t)
        offs = [ic for ic in ics if ic.academic_year == tl]
        rows = [c for ic in offs for c in cs_by_ic[ic.pk]]
        avgs = []
        reps = []
        for ic in offs:
            pcts = [r.final_percentage for r in fr_by_ic[ic.pk] if r.grade_letter != 'W']
            regular = {c.reg_no for c in cs_by_ic[ic.pk] if not c.result_status}
            pcts = [r.final_percentage for r in fr_by_ic[ic.pk] if r.student_reg_no in regular]
            if len(pcts) >= 5:
                avgs.append(statistics.mean(pcts))
            reps.append(sum(1 for c in cs_by_ic[ic.pk] if repeat_of[c.pk]))
        avgs.sort()
        q = (lambda f: avgs[int(f * (len(avgs) - 1))]) if avgs else (lambda f: float('nan'))
        drop = sum(1 for r in dropouts if last_term[r] == t)
        rep(f"{tl:<12}{len(offs):>9}{len({c.reg_no for c in rows}):>9}{len(rows):>7}"
            f"{sum(1 for c in rows if repeat_of[c.pk]):>8}{sum(1 for c in rows if c.result_status == 'withdrawn'):>4}"
            f"{sum(1 for c in rows if c.result_status == 'absent'):>5}{drop:>5}"
            f"{q(.1):>9.1f}{q(.5):>8.1f}{q(.9):>6.1f}{sum(1 for x in reps if x > 4):>6}")
    allrows = len(cs_all)
    rep(f"Withdrawn {sum(1 for c in cs_all if c.result_status == 'withdrawn') / allrows:.2%} (target 0.5-1%), "
        f"absent {sum(1 for c in cs_all if c.result_status == 'absent') / allrows:.2%} (target 0.2-0.4%), "
        f"dropouts {len(dropouts)} of {len({c.reg_no for c in cs_all})} students")

    order = ['A', 'B+', 'B', 'C+', 'C', 'F', 'W']

    def dist(rows):
        n = len(rows)
        c = Counter(r.grade_letter for r in rows)
        return f'n={n:<6}' + ' '.join(f'{g}:{c[g] / n * 100:5.1f}' for g in order) if n else 'n=0'
    rep('\nGrade distribution (targets theory A 8-14 B+ 12-18 B 18-24 C+ 18-24 C 14-20 F 6-12;'
        ' hard F 12-20; easy F 0-4; labs F 1-5)')
    groups = defaultdict(list)
    for r in finals:
        kind = COURSE_META[r.course_code][4]
        groups['lab' if kind == 'lab' else 'theory'].append(r)
        groups[kind].append(r)
        groups['program ' + r.program.code if r.program_id else '?'].append(r)
    for k in ['theory', 'normal', 'hard', 'easy', 'lab', 'program BSCS', 'program BSAI', 'program BSSE']:
        rep(f'  {k:<14}{dist(groups[k])}')

    rep('\nCLO attainment per CLO-offering: share of graded students scoring >= 50% on the CLO')
    rep("  (targets: most pairs 65-100%; 20-30% below 60%, mostly CLOs of the GAs students don't get)")
    pairs = []
    for ic in ics:
        qs = q_by_ic[ic.pk]
        students = [c for c in cs_by_ic[ic.pk] if c.result_status != 'withdrawn' and om_by_student[c.pk]]
        if not students:
            continue
        for cl in clos[ic.pk]:
            cq = [q for q in qs if q.mapped_clos == [cl.code]]
            mx = sum(q.max_marks for q in cq)
            att = sum(1 for s in students
                      if sum(om_by_student[s.pk].get(q.pk, 0) for q in cq) / mx * 100 >= ATTAINMENT_THRESHOLD)
            pairs.append((att / len(students) * 100, ic, cl, len(students)))
    vals = sorted(p[0] for p in pairs)
    bands = [(0, 50), (50, 60), (60, 65), (65, 90), (90, 100.01)]
    rep('  ' + '  '.join(f'{a}-{b if b <= 100 else 100}%: {sum(1 for v in vals if a <= v < b) / len(vals):.1%}'
                         for a, b in bands) + f'  (n={len(vals)})')
    rep('  Lowest 15 CLO-offerings:')
    for v, ic, cl, n in sorted(pairs, key=lambda p: p[0])[:15]:
        rep(f'    {v:5.1f}%  {ic.code:<8}{ic.program.code}  {ic.academic_year:<12}{cl.code}  n={n:<3} {cl.description[:60]}')

    rep('\nGA attainment per program, all terms (program GA report: share of the mapped courses that attain')
    rep('  the GA, attained at 50%; targets: 2-3 GAs unattained per program, a few borderline)')
    for prog, vals_ in LIVE.get('ga', []):
        un = sorted((k for k, v in vals_.items() if v < ATTAINMENT_THRESHOLD), key=int)
        rep(f'  {prog.upper()}: ' + ' '.join(f'GA{k}:{v:.0f}' for k, v in sorted(vals_.items(), key=lambda kv: int(kv[0])))
            + f'   unattained: {", ".join("GA" + k for k in un) or "none"}')
    from rest_framework.test import APIClient
    from core.models import User
    c = APIClient()
    c.force_authenticate(User.objects.get(email='qa@test.com'))
    rep('GA unattained per program and term (program GA report with the Term filter; target: 1-4 in most terms)')
    for prog in ['bscs', 'bsai', 'bsse']:
        cells = []
        for t in range(len(TERMS)):
            d = c.get('/api/reports/program-ga-attainment/', {'programId': prog, 'term': term_label(t)}).json()
            un = sum(1 for a in d['attributes'] if not a['kpiMet'])
            cells.append(f'{sc.term_code(t)} {un}/{len(d["attributes"])}')
        rep(f'  {prog.upper()}: ' + '  '.join(cells))
    rep("GA attainment per batch (batch GA report: share of the batch's students who attain the GA)")
    for prog in ['bscs', 'bsai', 'bsse']:
        for t in range(len(TERMS)):
            b = sc.term_code(t).lower()
            d = c.get('/api/reports/batch-ga-attainment/', {'batch': b, 'departmentId': 'computing', 'programId': prog}).json()
            rep(f'  {prog.upper()} {b.upper()}: ' + ' '.join(f"GA{a['id'].split('-')[-1]}:{a['averageAttainment']:.0f}"
                                                         for a in d['attributes']))

    rep('\nTeacher loads per term (sections per teacher, by designation)')
    by_desig = defaultdict(lambda: defaultdict(list))
    for pid, per in loads.items():
        for y, lst in per.items():
            by_desig[TERM_INDEX[y]][teachers[pid].designation].append(len(lst))
    for t in range(len(TERMS)):
        rep(f'  {term_label(t):<12}' + '  '.join(f'{d}: {len(v)} x avg {statistics.mean(v):.1f}'
                                                for d, v in sorted(by_desig[t].items())))
    rep(f'  Staff: {len(teachers)} teachers ' + str(dict(Counter(p.designation for p in teachers.values()))))

    rep('\nCGPA of the SP23 batch (latest attempt of each course, W excluded; targets: top 3.6-3.95, median 2.7-3.1)')
    gp = {'A': 4, 'B+': 3.5, 'B': 3, 'C+': 2.5, 'C': 2, 'F': 0}
    best = defaultdict(dict)
    for r in sorted(finals, key=lambda r: TERM_INDEX[r.academic_year]):
        if r.student_reg_no.startswith('SP23') and r.grade_letter != 'W':
            best[r.student_reg_no][r.course_code] = (gp[r.grade_letter], r.credit_hours)
    cg = sorted(sum(g * c for g, c in v.values()) / sum(c for _g, c in v.values())
                for reg, v in best.items() if reg not in dropouts)
    rep(f'  n={len(cg)} min {cg[0]:.2f} p25 {cg[len(cg) // 4]:.2f} median {statistics.median(cg):.2f} '
        f'p75 {cg[3 * len(cg) // 4]:.2f} top {[round(x, 2) for x in cg[-5:]]}')
    hist = Counter(min(int(x * 2) / 2, 3.5) for x in cg)
    rep('  ' + ' '.join(f'{k:.1f}+:{hist[k]}' for k in sorted(hist)))
    with open(os.path.join(sc.HERE, 'realism_report.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(REPORT) + '\n')


if __name__ == '__main__':
    main()

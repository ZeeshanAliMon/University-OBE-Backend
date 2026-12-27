"""
Survey responses as QA gets them: Microsoft Forms "Open results in Excel" files
for the internship feedback (supervisors, summer 2026), the graduating exit
survey (SP23, December 2026), the alumni survey (graduates of 2024 and 2025,
autumn 2026) and the employer survey (their employers), written to
simulation/surveys/. With --upload they are sent through the app's own upload
endpoint as qa@test.com, the same request the Surveys > Upload Responses page
makes, so they show under Uploaded Responses.

    python simulation/make_surveys.py            # write the four .xlsx files
    python simulation/make_surveys.py --upload   # ... and upload them (backend running on :8000)
    python simulation/make_surveys.py --upload --direct --forms alumni,employer
                                                 # upload some, in this process, no server needed

Ratings follow each student's results (better students rate and are rated higher),
and investigation and life-long learning rate lowest, as in real returns. Questions
mapped to a GA the programme is weak in (see build_simulation.PROG_GA_WEAK) rate
lower too, as do alumni and employer questions mapped to a PO whose GAs are weak,
so run simulation/map_surveys.py first: the ratings follow the saved mapping.
"""
import argparse
import datetime as dt
import json
import os
import random
import sys
import urllib.request
from collections import defaultdict

import sim_common as sc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'surveys')
API = 'http://localhost:8000/api'
SEED = 20260821

# Internship hosts (fictional) and the kind of free-text answers forms collect.
ORGS = [('Bytecraft Solutions', 'Software House'), ('NexaSoft Technologies', 'Software House'),
        ('CloudNine Systems', 'Software House'), ('Datavise Analytics', 'Software House'),
        ('Qubit Labs', 'Startup'), ('Hikma Health Tech', 'Startup'), ('Rahbar Fintech', 'Startup'),
        ('Pak Telecom Services', 'Telecom'), ('Sindh Revenue Board IT Wing', 'Government'),
        ('Karachi Port Trust IT Department', 'Government'), ('Meezan Digital Banking Unit', 'Bank'),
        ('Alpha Retail Group', 'Corporate'), ('Indus Logistics', 'Corporate'), ('Zarai Data Services', 'NGO')]
SUPERVISORS = ['Kamran Siddiqui', 'Sana Rafiq', 'Usman Tariq', 'Hira Naveed', 'Adnan Qureshi', 'Mehwish Akram',
               'Faisal Rehman', 'Ayesha Baig', 'Bilal Chaudhry', 'Nida Farooq', 'Imran Shah', 'Rabia Anwar',
               'Saad Hameed', 'Maryam Iqbal', 'Junaid Aslam', 'Sadia Khalid']
INTERNSHIP_COMMENTS = [''] * 9 + ['.', 'No comment', 'N/A', 'Good', 'Hardworking and willing to learn.',
                       'Needs to improve communication with the team.', 'Was often late in the first weeks.',
                       'Picked up our stack quickly. We would hire this intern.', 'Technical basics are weak, especially databases.',
                       'Should ask questions instead of staying stuck.', 'Excellent attitude.',
                       'Good at coding but documentation was poor.']
EXIT_COMMENTS = [''] * 8 + ['-', 'no', 'None', 'Overall good experience.', 'More practical labs please.',
                 'Teach industry tools like Docker and cloud.', 'FYP supervision was not consistent.',
                 'Some teachers were excellent, some just read slides.', 'Internship placement support should be better.',
                 'Labs need better computers.', 'The course content is outdated in some subjects.',
                 'Thank you to the faculty.', 'Too many quizzes, not enough projects.']
# How each question rates relative to the others (question number: shift on the 1-5 scale).
INTERNSHIP_ADJ = {1: 0.05, 2: -0.1, 3: -0.05, 4: -0.35, 5: 0.15, 6: 0.3, 7: 0.0, 8: -0.15, 9: 0.2, 10: -0.3}
EXIT_ADJ = {1: 0.2, 2: 0.0, 3: -0.05, 4: -0.3, 5: -0.15, 6: 0.25, 7: 0.05, 8: 0.0, 9: 0.15, 10: -0.25}
# How each GA rates, on the 1-5 scale: department-wide and the programme's weak GAs,
# the same GAs the marks are weak in (build_simulation.GAP_BASE and PROG_GA_WEAK).
GA_SURVEY_ADJ = {1: 0.0, 2: 0.0, 3: -0.25, 4: -0.2, 5: 0.1, 6: 0.15, 7: 0.0, 8: -0.1, 9: 0.05, 10: -0.35}
PROG_SURVEY_WEAK = {'BSCS': {3: -0.6, 8: -0.6, 10: -0.6}, 'BSAI': {1: -0.6, 4: -0.6, 9: -0.6},
                    'BSSE': {2: -0.6, 8: -0.6, 10: -0.6}}


def ga_adj(prog, ga_id):
    n = int(str(ga_id).rsplit('-', 1)[-1]) if str(ga_id).rsplit('-', 1)[-1].isdigit() else 0
    return GA_SURVEY_ADJ.get(n, 0.0) + PROG_SURVEY_WEAK.get(prog, {}).get(n, 0.0)


def target_adj():
    """{(program code, form): {question no: shift}} from the saved question mapping."""
    from core.models import POGAMapping, Program
    from core.surveys import SURVEY_FORMS, current_mapping
    out = {}
    for program in Program.objects.all():
        prog = program.code.upper()
        po_gas = defaultdict(list)
        for m in POGAMapping.objects.filter(program_objective__program=program).select_related(
                'program_objective', 'graduate_attribute'):
            po_gas[m.program_objective.code].append(m.graduate_attribute.ga_id)
        for form, spec in SURVEY_FORMS.items():
            shifts = {}
            for no, target in current_mapping(program, form).items():
                if not target:
                    continue
                if spec['usedFor'] == 'GA':
                    shifts[no] = ga_adj(prog, target)
                elif po_gas.get(target):
                    shifts[no] = sum(ga_adj(prog, g) for g in po_gas[target]) / len(po_gas[target])
            out[(prog, form)] = shifts
    return out


TARGET_ADJ = {}


def students_by_term():
    """{reg_no: (name, program, terms enrolled, mean final %)} from the database."""
    from core.models import CourseStudent, FinalResult
    info = {}
    for cs in CourseStudent.objects.select_related('course__program').only(
            'reg_no', 'name', 'course__academic_year', 'course__program__code', 'course__program__name'):
        row = info.setdefault(cs.reg_no, {'name': cs.name, 'program': cs.course.program, 'terms': set(), 'pcts': []})
        row['terms'].add(cs.course.academic_year)
    for r in FinalResult.objects.only('student_reg_no', 'final_percentage'):
        if r.student_reg_no in info and r.final_percentage is not None:
            info[r.student_reg_no]['pcts'].append(float(r.final_percentage))
    return info


def z_of(row):
    """A student's standing from their mean result: about -1.5 to +1.5."""
    pcts = row['pcts']
    return ((sum(pcts) / len(pcts)) - 72) / 9 if pcts else 0.0


def rating(rng, z, adj, sd):
    return max(1, min(5, round(3.45 + 0.45 * z + adj + rng.gauss(0, sd))))


def forms_time(rng, d0, d1):
    day = d0 + dt.timedelta(days=rng.randint(0, (d1 - d0).days))
    start = dt.datetime(day.year, day.month, day.day, rng.randint(9, 21), rng.randint(0, 59), rng.randint(0, 59))
    return start, start + dt.timedelta(seconds=rng.randint(70, 600))


def fmt(t):
    return f'{t.month}/{t.day}/{t.year} {t.hour}:{t.minute:02d}:{t.second:02d}'


def internship_rows(rng, info, questions):
    rows = []
    for reg, row in sorted(info.items()):
        if not (reg.startswith('SP23-') or reg.startswith('FA23-')) or 'Spring-2026' not in row['terms'] or rng.random() > 0.78:
            continue
        org, kind = rng.choice(ORGS)
        sup = rng.choice(SUPERVISORS)
        lean = rng.gauss(0, 0.35)          # some supervisors rate everyone high
        start, done = forms_time(rng, dt.date(2026, 8, 18), dt.date(2026, 9, 12))
        rec = {'ID': len(rows) + 1, 'Start time': fmt(start), 'Completion time': fmt(done),
               'Email': 'anonymous', 'Name': sup, 'Program': row['program'].name, 'Internship Year': 'Summer 2026',
               'Reg No': reg, 'Employee Name': row['name'],
               'Designation': rng.choice(['Intern', 'Software Engineering Intern', 'Trainee Developer', 'Intern']),
               'Organization': org, 'Organization Type': kind}
        for no, text in enumerate(questions, 1):
            shift = TARGET_ADJ.get((row['program'].code.upper(), 'internship'), {}).get(no, 0.0)
            rec[text] = rating(rng, z_of(row), INTERNSHIP_ADJ[no] + shift + lean, 0.9)
        rec['Comments'] = rng.choice(INTERNSHIP_COMMENTS)
        rows.append(rec)
    return rows


def exit_rows(rng, info, questions):
    rows = []
    for reg, row in sorted(info.items()):
        if not reg.startswith('SP23-') or 'Fall-2026' not in row['terms'] or rng.random() > 0.82:
            continue
        mood = rng.gauss(0, 0.4)
        start, done = forms_time(rng, dt.date(2026, 12, 1), dt.date(2026, 12, 11))
        rec = {'ID': len(rows) + 1, 'Start time': fmt(start), 'Completion time': fmt(done),
               'Email': row.get('email', 'anonymous'), 'Name': row['name'], 'Program': row['program'].name,
               'Reg No': reg, 'Batch': 'Spring 2023', 'Graduation Year': 2026}
        for no, text in enumerate(questions, 1):
            shift = TARGET_ADJ.get((row['program'].code.upper(), 'exit'), {}).get(no, 0.0)
            rec[text] = rating(rng, 0.5 * z_of(row), EXIT_ADJ[no] + shift + mood - 0.1, 0.9)
        rec['Suggestions for improvement'] = rng.choice(EXIT_COMMENTS)
        rows.append(rec)
    return rows


# Alumni and employer surveys (PO). The simulated students start with the SP23
# batch, which only graduates in December 2026, so the alumni are earlier,
# fictional batches: FA20 and SP21 (graduated 2024), FA21 and SP22 (graduated
# 2025), surveyed in October-November 2026, and their employers.
ALUMNI_BATCHES = [('FA20', 'Fall 2020', 2024), ('SP21', 'Spring 2021', 2024),
                  ('FA21', 'Fall 2021', 2025), ('SP22', 'Spring 2022', 2025)]
EMPLOYERS = ORGS + [('Systems Limited', 'Software House'), ('TechVerse Pakistan', 'Software House'),
                    ('Mehran Data Centre', 'Corporate'), ('Ufone Digital', 'Telecom')]
JOB_TITLES = ['Software Engineer', 'Associate Software Engineer', 'Data Analyst', 'Machine Learning Engineer',
              'QA Engineer', 'Web Developer', 'DevOps Engineer', 'Business Analyst', 'Mobile App Developer']
EMPLOYER_TITLES = ['Engineering Manager', 'Team Lead', 'HR Manager', 'Project Manager', 'CTO', 'Head of Data']
ALUMNI_COMMENTS = [''] * 8 + ['-', 'No comments', 'nil', 'Add more industry-oriented electives.',
                   'Career counselling and alumni network should be stronger.',
                   'Soft skills training would help a lot in interviews.',
                   'Cloud and DevOps should be part of the curriculum.',
                   'The FYP helped me the most in my first job.', 'More focus on communication and report writing.',
                   'Proud to be a graduate of this department.']
EMPLOYER_COMMENTS = [''] * 6 + ['None', 'N/A', 'Good technical base, needs more practical exposure.',
                     'Communication skills should be improved.', 'Very professional and punctual.',
                     'Quick learner. We would like to hire more graduates from your department.',
                     'Needs more exposure to version control and teamwork tools.',
                     'Strong problem solving, weak documentation.']
# Alumni rate their education lower on report writing and challenging environments;
# employers rate knowledge high and communication lower.
ALUMNI_ADJ = {1: 0.25, 2: 0.1, 3: -0.1, 4: 0.05, 5: 0.15, 6: -0.2, 7: 0.2,
              8: 0.25, 9: -0.25, 10: 0.0, 11: -0.05, 12: -0.15, 13: -0.35}
EMPLOYER_ADJ = {1: 0.2, 2: -0.1, 3: 0.15, 4: 0.1, 5: 0.2, 6: 0.0, 7: 0.05,
                8: 0.25, 9: -0.3, 10: -0.1, 11: -0.2}
PROGRAMS = [('BSCS', 'BS Computer Science'), ('BSAI', 'BS Artificial Intelligence'), ('BSSE', 'BS Software Engineering')]


def person(rng, used):
    from content.names import FEMALE, MALE, SURNAMES
    while True:
        name = f'{rng.choice(rng.choice([MALE, FEMALE]))} {rng.choice(SURNAMES)}'
        if name not in used:
            used.add(name)
            return name


def alumni_rows(rng, questions):
    """Graduates of 2024 and 2025 answering in October-November 2026, with their jobs."""
    rows, used = [], set()
    for code, batch, grad in ALUMNI_BATCHES:
        for prog, prog_name in PROGRAMS:
            # BSAI admitted its first batch in Fall 2021.
            if prog == 'BSAI' and code in ('FA20', 'SP21'):
                continue
            for n in rng.sample(range(1, 41), rng.randint(7, 12)):
                z = rng.gauss(0, 1)
                name = person(rng, used)
                status = rng.choices(['Employed', 'Freelancer', 'Entrepreneur', 'Unemployed'], [72, 12, 5, 11])[0]
                org, kind = rng.choice(EMPLOYERS) if status == 'Employed' else ('', '')
                start, done = forms_time(rng, dt.date(2026, 10, 5), dt.date(2026, 11, 20))
                rec = {'ID': len(rows) + 1, 'Start time': fmt(start), 'Completion time': fmt(done),
                       'Email': f"{name.lower().replace(' ', '.')}{n}@gmail.com", 'Name': name,
                       'Program': prog_name, 'Reg No': f'{code}-{prog}-{n:03d}', 'Batch': batch,
                       'Graduation Year': grad, 'Survey Year': 2026, 'Employment Status': status,
                       'Organization': org or ('Self-employed' if status in ('Freelancer', 'Entrepreneur') else ''),
                       'Designation': rng.choice(JOB_TITLES) if status == 'Employed' else '',
                       'Working Since': f'{rng.choice(["Jan", "Mar", "Jun", "Aug", "Oct"])} {grad + rng.choice([0, 0, 1])}' if org else ''}
                for no, text in enumerate(questions, 1):
                    shift = TARGET_ADJ.get((prog, 'alumni'), {}).get(no, 0.0)
                    rec[text] = rating(rng, 0.6 * z, ALUMNI_ADJ[no] + shift - 0.15, 0.9)
                rec['Comments'] = rng.choice(ALUMNI_COMMENTS)
                rows.append(rec)
                rec['_employed'] = status == 'Employed'
    return rows


def employer_rows(rng, questions, alumni):
    """Supervisors of about half the employed alumni, rating them in November 2026."""
    rows, used = [], set()
    for a in alumni:
        if not a['_employed'] or rng.random() > 0.55:
            continue
        start, done = forms_time(rng, dt.date(2026, 11, 2), dt.date(2026, 11, 30))
        name = person(rng, used)
        z = rng.gauss(0, 1)
        rec = {'ID': len(rows) + 1, 'Start time': fmt(start), 'Completion time': fmt(done),
               'Email': 'anonymous', 'Name': name, 'Designation': rng.choice(EMPLOYER_TITLES),
               'Organization': a['Organization'],
               'Organization Type': dict(EMPLOYERS).get(a['Organization'], 'Corporate'),
               'Employee Name': a['Name'], 'Program': a['Program'], 'Graduation Year': a['Graduation Year'],
               'Survey Year': 2026, 'Working Since': a['Working Since']}
        prog = next(code for code, name in PROGRAMS if name == a['Program'])
        for no, text in enumerate(questions, 1):
            shift = TARGET_ADJ.get((prog, 'employer'), {}).get(no, 0.0)
            rec[text] = rating(rng, 0.6 * z, EMPLOYER_ADJ[no] + shift - 0.05, 0.85)
        rec['Comments'] = rng.choice(EMPLOYER_COMMENTS)
        rows.append(rec)
    return rows


def write_xlsx(path, rows):
    rows = [{k: v for k, v in r.items() if not k.startswith('_')} for r in rows]
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = 'Sheet1'
    headers = list(rows[0])
    ws.append(headers)
    for c in ws[1]:
        c.font = Font(bold=True)
    for r in rows:
        ws.append([r[h] for h in headers])
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = min(45, max(10, len(str(col[0].value)) * 0.9))
    wb.save(path)


# The page's column matching, for these files: detail field -> column.
DETAIL = {
    'internship': {'program': 'Program', 'year': 'Internship Year', 'regNo': 'Reg No', 'respondentName': 'Name',
                   'supervisorName': 'Name', 'employeeName': 'Employee Name', 'designation': 'Designation',
                   'organization': 'Organization', 'organizationType': 'Organization Type',
                   'comment': 'Comments', 'submittedAt': 'Completion time'},
    'exit': {'program': 'Program', 'regNo': 'Reg No', 'batch': 'Batch', 'graduationYear': 'Graduation Year',
             'respondentName': 'Name', 'respondentEmail': 'Email', 'comment': 'Suggestions for improvement',
             'submittedAt': 'Completion time'},
    'alumni': {'program': 'Program', 'year': 'Survey Year', 'regNo': 'Reg No', 'batch': 'Batch',
               'graduationYear': 'Graduation Year', 'respondentName': 'Name', 'respondentEmail': 'Email',
               'employmentStatus': 'Employment Status', 'organization': 'Organization',
               'designation': 'Designation', 'workingSince': 'Working Since', 'comment': 'Comments',
               'submittedAt': 'Completion time'},
    'employer': {'program': 'Program', 'year': 'Survey Year', 'graduationYear': 'Graduation Year',
                 'respondentName': 'Name', 'respondentEmail': 'Email', 'designation': 'Designation',
                 'organization': 'Organization', 'organizationType': 'Organization Type',
                 'employeeName': 'Employee Name', 'workingSince': 'Working Since', 'comment': 'Comments',
                 'submittedAt': 'Completion time'},
}


def read_xlsx(path):
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True).active
    it = ws.iter_rows(values_only=True)
    headers = [str(h) for h in next(it)]
    return [dict(zip(headers, r)) for r in it]


def upload(form, path, questions, year, direct=False):
    rows = read_xlsx(path)
    payload_rows = []
    for r in rows:
        out = {k: ('' if r.get(col) is None else str(r.get(col))) for k, col in DETAIL[form].items()}
        out['ratings'] = {str(no): r[text] for no, text in enumerate(questions, 1)}
        payload_rows.append(out)
    body = {'formType': form, 'year': year, 'fileName': os.path.basename(path), 'rows': payload_rows, 'dryRun': False}
    if direct:
        # The same upload view, called in this process: no backend server needed.
        from rest_framework.test import APIRequestFactory, force_authenticate
        from core.models import User
        from core.survey_views import SurveyUploadView
        request = APIRequestFactory().post('/api/surveys/uploads/', body, format='json')
        force_authenticate(request, user=User.objects.get(email='qa@test.com'))
        res = SurveyUploadView.as_view()(request).data
    else:
        login = post('/auth/login/', {'email': 'qa@test.com', 'password': 'zeeshan123'})
        res = post('/surveys/uploads/', body, login['access'])
    print(f'  uploaded {os.path.basename(path)}: {res.get("accepted")} accepted, {res.get("skipped")} skipped, '
          f'programmes {res.get("programs")}, batches {res.get("batches")}')


def post(path, body, token=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(), method='POST',
                                 headers={'Content-Type': 'application/json', **({'Authorization': f'Bearer {token}'} if token else {})})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--upload', action='store_true')
    ap.add_argument('--direct', action='store_true', help='upload in this process, without the backend server')
    ap.add_argument('--forms', default='internship,exit,alumni,employer', help='which forms to upload')
    ap.add_argument('--db')
    args = ap.parse_args()
    sc.setup_django(args.db)
    from core.surveys import SURVEY_FORMS
    from core.models import Student
    info = students_by_term()
    emails = dict(Student.objects.values_list('reg_no', 'user__email'))
    for reg, row in info.items():
        row['email'] = emails.get(reg, 'anonymous')
    TARGET_ADJ.update(target_adj())
    os.makedirs(OUT, exist_ok=True)
    rng = random.Random(SEED)
    files = []
    for form, title, make, year in [('internship', 'Internship Feedback Summer 2026', internship_rows, ''),
                                     ('exit', 'Graduating Exit Survey Fall 2026', exit_rows, '2026')]:
        questions = SURVEY_FORMS[form]['questions']
        rows = make(rng, info, questions)
        path = os.path.join(OUT, f'{title}.xlsx')
        write_xlsx(path, rows)
        per = defaultdict(int)
        for r in rows:
            per[r['Program']] += 1
        print(f'{title}.xlsx: {len(rows)} responses {dict(per)}')
        files.append((form, path, questions, year))
    # PO surveys: alumni of 2024 and 2025, then their employers.
    alumni = alumni_rows(rng, SURVEY_FORMS['alumni']['questions'])
    employers = employer_rows(rng, SURVEY_FORMS['employer']['questions'], alumni)
    for form, title, rows in [('alumni', 'Alumni Survey 2026', alumni), ('employer', 'Employer Survey 2026', employers)]:
        path = os.path.join(OUT, f'{title}.xlsx')
        write_xlsx(path, rows)
        per = defaultdict(int)
        for r in rows:
            per[(r['Program'], r['Graduation Year'])] += 1
        print(f'{title}.xlsx: {len(rows)} responses {dict(per)}')
        files.append((form, path, SURVEY_FORMS[form]['questions'], ''))
    if args.upload:
        wanted = set(args.forms.split(','))
        for f in files:
            if f[0] in wanted:
                upload(*f, direct=args.direct)


if __name__ == '__main__':
    main()

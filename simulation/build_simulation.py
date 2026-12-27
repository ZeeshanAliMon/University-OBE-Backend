"""
Builds the simulated history of the Computing and Technology department, from
the Spring 2023 intake to the Fall 2026 finals, through the Django ORM.

    python simulation/build_simulation.py [--terms N] [--db PATH] [--dry]

  --terms N  stop after the first N terms (default 8: SP23 .. FA26)
  --db PATH  build into another SQLite file instead of db.sqlite3
  --dry      run the simulation in memory only (no database), for calibration

Refuses to run on a database that already has users. See README.md.
"""
import argparse
import datetime as dt
import math
import random
import sys
import time
from collections import defaultdict, deque

import sim_common as sc
from sim_common import TERMS, PKT, LATEST, calendar, term_label, term_code, rand_dt, at

SEED = 20230201
PASSWORD = 'zeeshan123'
BATCH = 500


# ═══════════════════════════════════════════════════════════════════════════
# Random streams: every purpose gets its own deterministic stream, so a change
# in one part of the simulation does not reshuffle the rest.
# ═══════════════════════════════════════════════════════════════════════════

def R(*key):
    return random.Random('|'.join(str(k) for k in (SEED,) + key))


# ═══════════════════════════════════════════════════════════════════════════
# Content
# ═══════════════════════════════════════════════════════════════════════════

from content import load as load_outlines  # noqa: E402
from content.curriculum import (  # noqa: E402
    COURSE_META, PREREQS, PLANS, ELECTIVE_ABILITY_BIAS, TEMPLATES,
    THEORY_CATEGORY_NAMES, LAB_CATEGORY_NAMES, AREA_OF, PROFILES, LOADS,
)
from content.institution import DEPARTMENT, PROGRAMS, GRADUATE_ATTRIBUTES, PROGRAM_OBJECTIVES  # noqa: E402
from content import names as NAMES  # noqa: E402
from content._dsl import CAT_NAMES  # noqa: E402
import paper  # noqa: E402

OUTLINES = load_outlines()
SEM_OF, SLOTS = sc.plan_index(PLANS)
CAT_KEY = {v: k for k, v in CAT_NAMES.items()}

# ═══════════════════════════════════════════════════════════════════════════
# Mark model
# ═══════════════════════════════════════════════════════════════════════════

# (mean fraction of marks, sensitivity to student ability) per unit type.
CAT_MODEL = {
    'A': (0.84, 0.085), 'Q': (0.725, 0.13), 'M': (0.685, 0.15), 'F': (0.66, 0.155),
    'CP': (0.81, 0.075), 'P': (0.81, 0.075), 'OEL': (0.78, 0.08), 'PBL': (0.785, 0.085),
    'PR': (0.81, 0.065), 'CPt': (0.84, 0.055), 'LP': (0.815, 0.075), 'LR': (0.795, 0.065),
    'V': (0.76, 0.095), 'OA': (0.785, 0.075),
}
FYP_EXAM = (0.75, 0.09)         # FYP mid and final evaluations are rubric based
DIFFICULTY = {'hard': -0.005, 'normal': 0.0, 'easy': 0.14, 'lab': 0.045}
BLOOM_ADJ = {'C1': 0.03, 'C2': 0.015, 'C3': 0.0, 'C4': -0.02, 'C5': -0.03, 'C6': -0.035,
             'P3': 0.01, 'P4': 0.0, 'P5': -0.01, 'A2': 0.01, 'A3': 0.0, 'A4': -0.01}
LOW_TAIL = 0.38
STUDENT_CLO_SD = 0.06        # unevenness across CLOs of a strong student (0.55 made top students fail CLOs every term)
WEAK_CLO_SD = 0.35           # ... and of a weak one: weaker students have CLOs they never got
QUESTION_SD = 0.30           # per-question swing: real papers are lumpy
MEAN_SHIFT = 0.09
ABIL_SCALE = 1.55
CLO_OFFERING_SD = 0.17
AFFINITY_SD = 0.25
TOP_CAP = 1.35               # ability above this counts half
# How hard each GA's CLOs are, relative to the course: analysis and design are where
# students struggle most; teamwork, ethics and communication tasks score higher.
GA_ADJ = {1: -0.02, 2: -0.04, 3: -0.06, 4: -0.05, 5: -0.03, 6: 0.03, 7: 0.02, 8: 0.02, 9: 0.03, 10: -0.04}
GA_STUDENT_SD = 0.2         # a student's lasting strength or weakness in each GA
GA_SCALE = 6.0
# GAs a student never got in a course: likelier for weaker students. That GA's
# questions drop by MISS_DROP; the others make it up, so totals don't move.
MISS_BASE = 0.0
MISS_WEAK = 0.8
MISS_DROP = 0.45
MISS_SLOPE = 3.5         # strong students almost never miss one
# A GA's topics that went badly for a whole section (rushed, poorly taught, a hard paper).
P_BAD_CLO = 0.15
BAD_CLO_DROP = 0.6
RETAKE_BONUS = {1: 0.0, 2: 0.6, 3: 1.0, 4: 1.2}
# GAs students don't get. In each section, the chance that a student doesn't get a GA's
# topics comes from how hard the GA is department-wide, the programme's known weak GAs
# and lasting programme, course and section effects; weaker students miss it more often,
# a GA carrying most of the course's marks is never missed alone, and labs less often. A student
# who misses it scores just under half on most of its questions (applied after the cap
# at full marks, so it shows even for strong students) and makes the marks up on the
# course's other questions, so totals and grades don't move. This is what leaves GAs
# unattained in courses and programmes.
# Department-wide: design (GA3), investigation (GA4) and life-long learning (GA10) are
# hardest; modern tools and teamwork easiest.
GAP_BASE = {1: 0.35, 2: 0.35, 3: 0.82, 4: 0.70, 5: 0.23, 6: 0.18, 7: 0.59, 8: 0.59, 9: 0.35, 10: 0.94}
# Each programme's known weak GAs. One GA of each pair a course assesses together
# (GA8/GA9, GA7/GA10, GA2/GA3) so the weakness shows against the other.
PROG_GA_WEAK = {'BSCS': {3: 0.585, 8: 0.70, 10: 0.35},
                'BSAI': {1: 0.45, 4: 0.65, 9: 1.3},
                'BSSE': {2: 1.0, 8: 0.95, 10: 0.35}}
PROG_GA_SD = 0.05
COURSE_GA_SD = 0.18
SECTION_GA_SD = 0.10
GAP_ABIL = 0.9               # the chance scales by exp(-GAP_ABIL x ability): top students rarely miss a GA
GAP_HIT = 0.85               # share of the GA's questions a student who missed it gets wrong
GAP_KEEP = (0.35, 0.49)      # ... scoring this fraction of what they would have
GAP_SHARE_CAP = 0.6          # a GA carrying more of the course's marks than this is the course itself: never missed alone
GAP_LAB = 0.4                # labs: hands-on work, GAs are missed less often
GAP_COMP = 1.0               # share of the lost marks made up on the course's other questions

# Academic probation: a CGPA below 2.00 limits the next term to 15 credit hours,
# with up to 3 retakes taken first to clear the backlog. Otherwise 21 and 2.
GRADE_POINTS = {'A': 4.0, 'B+': 3.5, 'B': 3.0, 'C+': 2.5, 'C': 2.0, 'F': 0.0}   # READY1_SCALE
PROBATION_CGPA = 2.0
MAX_CREDITS, PROBATION_MAX_CREDITS = 21, 15
MAX_RETAKES, PROBATION_MAX_RETAKES = 2, 3
# Students leaving per program intake: 0 to 3, about 5.5% on average.
DROPOUTS_PER_INTAKE = [(0, 0.30), (1, 0.38), (2, 0.22), (3, 0.10)]

P_WITHDRAW = 0.0085
P_ABSENT = 0.0032
P_NO_SUBMIT = 0.04
P_SKIP_LAST = 0.025


def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))


# ═══════════════════════════════════════════════════════════════════════════
# People
# ═══════════════════════════════════════════════════════════════════════════

class Student:
    def __init__(self, **kw):
        self.__dict__.update(kw)
        self.electives = {}
        self.history = defaultdict(list)   # code -> [(term, grade, pct)]
        self.attempts = defaultdict(int)
        self.enrolled = {}                 # term -> [codes]
        self.retakes = {}                  # term -> [codes]
        self.dropped_after = None
        self.aff = {}

    @property
    def name(self):
        return f'{self.first} {self.last}'

    def semester(self, t):
        return min(t - self.intake + 1, 8)

    def latest(self, code):
        h = self.history.get(code)
        return h[-1][1] if h else None

    def passed(self, code):
        g = self.latest(code)
        return g is not None and g not in ('F', 'W')

    def active(self, t):
        return self.intake <= t and (self.dropped_after is None or self.dropped_after >= t)

    def cgpa(self):
        """CGPA over each course's latest graded attempt (a W is not graded), or None."""
        points = credits = 0.0
        for code, h in self.history.items():
            graded = [g for _t, g, _p in h if g != 'W']
            if graded:
                cr = COURSE_META[code][1]
                points += GRADE_POINTS[graded[-1]] * cr
                credits += cr
        return points / credits if credits else None

    def on_probation(self):
        g = self.cgpa()
        return g is not None and g < PROBATION_CGPA


class Teacher:
    def __init__(self, **kw):
        self.__dict__.update(kw)
        self.taught = defaultdict(list)    # term -> [(code, prog)]

    @property
    def name(self):
        return f'{self.first} {self.last}'


class NamePool:
    def __init__(self):
        self.used = set()

    def take(self, rng, gender):
        firsts = NAMES.MALE if gender == 'M' else NAMES.FEMALE
        for _ in range(10000):
            first, last = rng.choice(firsts), rng.choice(NAMES.SURNAMES)
            if f'{first} {last}' not in self.used:
                self.used.add(f'{first} {last}')
                return first, last
        raise RuntimeError('name pool exhausted')


# ═══════════════════════════════════════════════════════════════════════════
# Min-cost flow for teacher assignment
# ═══════════════════════════════════════════════════════════════════════════

class MinCostFlow:
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(n)]

    def add(self, u, v, cap, cost):
        self.g[u].append([v, cap, cost, len(self.g[v])])
        self.g[v].append([u, 0, -cost, len(self.g[u]) - 1])
        return (u, len(self.g[u]) - 1)

    def run(self, s, t):
        """Successive shortest paths with Dijkstra on reduced costs. Node ids are in
        topological order of the initial graph, so one ordered pass gives exact potentials."""
        import heapq
        inf = float('inf')
        n = self.n
        dist = [inf] * n
        dist[s] = 0
        for u in range(n):
            if dist[u] == inf:
                continue
            for v, cap, cost, _r in self.g[u]:
                if cap > 0 and dist[u] + cost < dist[v]:
                    dist[v] = dist[u] + cost
        pot = [x if x < inf else 0 for x in dist]
        flow = 0
        while True:
            dist = [inf] * n
            prev = [None] * n
            dist[s] = 0
            pq = [(0, s)]
            while pq:
                du, u = heapq.heappop(pq)
                if du > dist[u]:
                    continue
                for i, (v, cap, cost, _r) in enumerate(self.g[u]):
                    if cap > 0:
                        nd = du + cost + pot[u] - pot[v]
                        if nd < dist[v]:
                            dist[v] = nd
                            prev[v] = (u, i)
                            heapq.heappush(pq, (nd, v))
            if dist[t] == inf:
                return flow
            for v in range(n):
                if dist[v] < inf:
                    pot[v] += dist[v]
            v = t
            while v != s:
                u, i = prev[v]
                e = self.g[u][i]
                e[1] -= 1
                self.g[v][e[3]][1] += 1
                v = u
            flow += 1


def solve_assignment(sections, teachers, t):
    """sections: [(code, prog)]. Returns ({section index: teacher}, loads, ok)."""
    n_s, n_t = len(sections), len(teachers)
    S, T = 0, 1 + n_s + n_t
    f = MinCostFlow(T + 1)
    edges = {}
    rng = R('assign-noise', t)
    for i, (code, prog) in enumerate(sections):
        f.add(S, 1 + i, 1, 0)
        for j, tch in enumerate(teachers):
            if code not in tch.profile:
                continue
            last = tch.taught.get(t - 1, [])
            if (code, prog) in last:
                cost = 0
            elif any(c == code for c, _p in last):
                cost = 20
            elif any(c == code for tt in tch.taught.values() for c, _p in tt):
                cost = 40
            else:
                cost = 70
            cost += rng.randint(0, 15)
            edges[(i, j)] = f.add(1 + i, 1 + n_s + j, 1, cost)
    for j, tch in enumerate(teachers):
        lo, hi = LOADS[tch.designation]
        f.add(1 + n_s + j, T, lo, -10000)
        for k in range(hi - lo):
            f.add(1 + n_s + j, T, 1, 120 * (k + 1))
    f.run(S, T)
    assign, loads = {}, defaultdict(int)
    for (i, j), (u, k) in edges.items():
        if f.g[u][k][1] == 0:
            assign[i] = teachers[j]
            loads[teachers[j].idx] += 1
    ok = len(assign) == n_s and all(
        loads[tch.idx] >= LOADS[tch.designation][0] for tch in teachers)
    return assign, loads, ok


# ═══════════════════════════════════════════════════════════════════════════
# The simulation
# ═══════════════════════════════════════════════════════════════════════════

class Simulation:
    def __init__(self, writer):
        self.w = writer
        self.names = NamePool()
        self.students = []
        self.teachers = []
        self.intakes = {}            # (t, prog) -> dict
        self.prev_papers = {}        # (code, prog) -> {(key, no): set(names)}
        self.stats = defaultdict(lambda: defaultdict(int))
        self.offerings_by_term = {}
        self.withdrew = set()
        self.term_records = {}
        # Teacher names are reserved first so that no student shares one.
        self.teacher_names = []
        rng = R('teacher-names')
        for _ in range(80):
            g = 'M' if rng.random() < 0.62 else 'F'
            first, last = self.names.take(rng, g)
            self.teacher_names.append((g, first, last))

    # ── admissions ────────────────────────────────────────────────────────
    def admit(self, t):
        season, year = TERMS[t]
        new = []
        for prog in sc.PROGRAM_CODES:
            rng = R('intake', t, prog)
            n = rng.randint(20, 24) if season == 'Fall' else rng.randint(16, 20)
            max_drop = 7 - t      # semesters this intake completes before FA26 starts
            drop_plan = []        # the semester after which each leaver goes
            if max_drop >= 1:
                drng = R('dropplan', t, prog)
                r, n_drop = drng.random(), 0
                for n_drop, p in DROPOUTS_PER_INTAKE:
                    r -= p
                    if r < 0:
                        break
                for _ in range(n_drop):
                    x = drng.random()
                    drop_plan.append(min(1 if x < 0.55 else (2 if x < 0.9 else 3), max_drop))
            intake = {'t': t, 'prog': prog, 'batch_eff': rng.gauss(0, 0.10), 'drop_plan': drop_plan,
                      'dropouts': [], 'students': []}
            self.intakes[(t, prog)] = intake
            for roll in range(1, n + 1):
                gender = 'M' if rng.random() < 0.55 else 'F'
                first, last = self.names.take(rng, gender)
                z = rng.gauss(0, 1)
                s = Student(
                    idx=len(self.students) + 1, reg=f'{term_code(t)}-{prog}-{roll:03d}',
                    first=first, last=last, gender=gender, prog=prog, intake=t,
                    z=z, cons=rng.uniform(0.7, 1.3), trend=rng.gauss(0, 0.06),
                    batch=intake,
                )
                self.students.append(s)
                intake['students'].append(s)
                new.append(s)
        return new

    # ── electives ─────────────────────────────────────────────────────────
    def choose_electives(self, t):
        for (tb, prog), intake in sorted(self.intakes.items()):
            sem = t - tb + 1
            for slot, a, b, ssem in SLOTS[prog]:
                if ssem != sem:
                    continue
                rng = R('elective', tb, prog, slot)
                pool = [s for s in intake['students'] if s.active(t)]
                bias = ELECTIVE_ABILITY_BIAS.get((prog, slot), 0.0)
                share = rng.uniform(0.38, 0.62)
                ranked = sorted(pool, key=lambda s: -(bias * s.z + rng.gauss(0, 1)))
                k = round(share * len(ranked))
                for i, s in enumerate(ranked):
                    s.electives[slot] = a if i < k else b

    def required(self, s, sem):
        out = []
        for i, entries in enumerate(PLANS[s.prog][:sem], start=1):
            for e in entries:
                if isinstance(e, tuple):
                    code = s.electives.get(e[0])
                    if code:
                        out.append(code)
                else:
                    out.append(e)
        return out

    # ── enrolment ─────────────────────────────────────────────────────────
    def enrol(self, t):
        sections = defaultdict(list)     # (code, prog) -> [(student, attempt)]
        for s in self.students:
            if not s.active(t):
                continue
            sem = s.semester(t)
            req = self.required(s, sem)
            failed = [c for c in req if s.latest(c) in ('F', 'W')]
            failed.sort(key=lambda c: (SEM_OF[s.prog][c], c))
            probation = s.on_probation()
            cap = PROBATION_MAX_CREDITS if probation else MAX_CREDITS
            retakes = failed[:PROBATION_MAX_RETAKES if probation else MAX_RETAKES]
            todo = [c for c in req if s.latest(c) is None]
            eligible = [c for c in todo if all(s.passed(p) for p in PREREQS.get(c, []))]
            load = sum(COURSE_META[c][1] for c in retakes)
            eligible.sort(key=lambda c: (SEM_OF[s.prog][c], c))
            regular = []
            for c in eligible:
                regular.append(c)
            while regular and load + sum(COURSE_META[c][1] for c in regular) > cap:
                # Defer the highest-semester course first.
                drop = max(regular, key=lambda c: (SEM_OF[s.prog][c], COURSE_META[c][1], c))
                regular.remove(drop)
            codes = retakes + regular
            s.enrolled[t] = codes
            s.retakes[t] = retakes
            for c in codes:
                s.attempts[c] += 1
                sections[(c, s.prog)].append((s, s.attempts[c]))
        return sections

    # ── teachers ──────────────────────────────────────────────────────────
    TARGET = {'Professor': 2.8, 'Associate Professor': 3.7, 'Assistant Professor': 3.7,
              'Lecturer': 4.7, 'Lab Engineer': 5.5}

    def staff_term(self, t, section_keys):
        hired = []
        demand = defaultdict(list)
        for code, prog in section_keys:
            demand[AREA_OF[code]].append(code)
        # Hire so that each area's staff can carry its sections at typical loads.
        for area in sorted(demand):
            while sum(self.TARGET[x.designation] for x in self.teachers if x.area == area) < len(demand[area]) - 0.5:
                tch = self.hire(t, area, demand[area])
                if tch is None:
                    break
                hired.append(tch)
        for _ in range(200):
            assign, loads, ok = solve_assignment(section_keys, self.teachers, t)
            if ok:
                break
            unassigned = [section_keys[i] for i in range(len(section_keys)) if i not in assign]
            under = [x for x in self.teachers if loads[x.idx] < LOADS[x.designation][0]]
            if not self._broaden(t, unassigned, under, loads, demand, assign, section_keys):
                if not unassigned:
                    raise RuntimeError(f'term {t}: teachers under minimum load: {[(x.idx, x.area) for x in under]}')
                area = AREA_OF[unassigned[0][0]]
                tch = self.hire(t, area, demand[area], force=True)
                hired.append(tch)
        else:
            raise RuntimeError(f'term {t}: could not staff all sections')
        for i, tch in assign.items():
            tch.taught[t].append(section_keys[i])
        return assign, hired

    def _broaden(self, t, unassigned, under, loads, demand, assign=None, keys=None):
        """A teacher picks up one more related course in their own area (profiles stay within 8 courses)."""
        if unassigned:
            code = unassigned[0][0]
            cands = [x for x in self.teachers if x.area == AREA_OF[code] and code not in x.profile
                     and len(x.profile) < 8 and loads[x.idx] < LOADS[x.designation][1]]
            if cands:
                x = min(cands, key=lambda x: (loads[x.idx] - LOADS[x.designation][1], len(x.profile), x.idx))
                x.profile.append(code)
                return True
        for x in under:
            if len(x.profile) >= 8:
                continue
            # Courses in the area taught this term by someone above their minimum load.
            spare = defaultdict(int)
            for i, other in (assign or {}).items():
                code = keys[i][0]
                if other.area == x.area and code not in x.profile and loads[other.idx] > LOADS[other.designation][0]:
                    spare[code] += 1
            if spare:
                x.profile.append(max(sorted(spare), key=lambda c: spare[c]))
                return True
            others = sorted({c for c in demand[x.area] if c not in x.profile})
            if others:
                x.profile.append(R('broaden', t, x.idx, len(x.profile)).choice(others))
                return True
        return False

    def hire(self, t, area, codes, force=False):
        rng = R('hire', t, len(self.teachers))
        floor = sum(LOADS[x.designation][0] for x in self.teachers if x.area == area)
        used = defaultdict(int)
        for tch in self.teachers:
            used[tuple(tch.profile[:4])] += 1
        covered_by_staff = defaultdict(float)
        for tch in self.teachers:
            for c in tch.profile:
                covered_by_staff[c] += 1
        profile = max(PROFILES[area], key=lambda p: (sum(1 for c in codes if c in p and covered_by_staff[c] < 1),
                                                    sum(1 for c in codes if c in p), -used[tuple(p[:4])]))
        if area == 'LAB':
            if floor + 4 > len(codes) and not force:
                return None
            designation = 'Lab Engineer'
        else:
            mix = [('Lecturer', 0.38), ('Assistant Professor', 0.32),
                   ('Associate Professor', 0.18), ('Professor', 0.12)]
            faculty = [x for x in self.teachers if x.designation != 'Lab Engineer']
            n = len(faculty) + 1
            in_profile = sum(1 for c in codes if c in profile) + (8 - len(profile))
            fits = [d for d, _w in mix if floor + LOADS[d][0] <= len(codes) and LOADS[d][0] <= in_profile]
            if not fits:
                if not force:
                    return None
                fits = ['Professor']
            # The designation furthest below its share of the faculty, with a little randomness.
            designation = max(fits, key=lambda d: dict(mix)[d] * n - sum(1 for x in faculty if x.designation == d)
                              + rng.random() * 0.3)
        g, first, last = self.teacher_names[len(self.teachers)]
        idx = len(self.teachers) + 1
        tch = Teacher(idx=idx, emp=f'INS-COMP-{idx:03d}', email=f'teacher{idx}@test.com',
                      first=first, last=last, gender=g, designation=designation, area=area,
                      profile=list(profile), hire_term=t, leniency=max(-0.03, min(0.04, rng.gauss(0, 0.017))))
        self.teachers.append(tch)
        return tch

    # ── papers and marks ──────────────────────────────────────────────────
    def build_offering(self, t, code, prog, tch, roster):
        o = OUTLINES[code]
        tmpl = COURSE_META[code][3]
        rng = R('paper', t, code, prog)
        units = paper.build_paper(o, tmpl, rng, previous=self.prev_papers.get((code, prog)))
        self.prev_papers[(code, prog)] = {(u['key'], u['no']): {q['text'] for q in u['questions']} for u in units}
        cal = calendar(t)
        crng = R('dates', t, code, prog)
        assign_at = rand_dt(crng, *cal['assign'])
        mid_day = cal['mid'][0] + dt.timedelta(days=crng.randint(0, 4))
        final_day = cal['finals'][0] + dt.timedelta(days=crng.randint(0, (cal['finals'][1] - cal['finals'][0]).days))
        c0, c1 = cal['classes']
        span = (c1 - c0).days
        qid = 0
        for u in units:
            key, no, n = u['key'], u['no'], u['units']
            if key == 'M':
                day = mid_day
            elif key == 'F':
                day = final_day
            else:
                frac = unit_fraction(key, no, n, tmpl)
                day = c0 + dt.timedelta(days=int(frac * span))
            u['date'] = at(day, crng.randint(9, 15), crng.randint(0, 59))
            lead = crng.randint(3, 10) if key in ('M', 'F') else crng.randint(1, 6)
            made = max(u['date'] - dt.timedelta(days=lead), assign_at + dt.timedelta(days=1))
            made = made.replace(hour=crng.randint(9, 17), minute=crng.randint(0, 59))
            for k, q in enumerate(u['questions']):
                qid += 1
                q['qid'] = qid
                ms = int((made + dt.timedelta(seconds=40 * k + crng.randint(0, 30))).timestamp() * 1000)
                q['fid'] = f'q-{ms}-{base36(crng, 4)}'
        fids = [q['fid'] for u in units for q in u['questions']]
        assert len(set(fids)) == len(fids)
        mid_start = at(cal['mid'][0], 0)
        off = {
            't': t, 'code': code, 'prog': prog, 'teacher': tch, 'units': units, 'tmpl': tmpl,
            'outline': o, 'assign_at': assign_at, 'mid_start': mid_start, 'final_day': final_day,
            'semester': SEM_OF[prog][code], 'roster': roster, 'status': {}, 'marks': {},
            # Lower-case term, as the admin's "assign teacher" action creates it.
            'frontend_id': f'course-assigned-{code}-{tch.emp}-{prog.lower()}-{term_label(t).lower()}',
        }
        return off

    def mark_offering(self, off):
        t, code, prog = off['t'], off['code'], off['prog']
        rng = R('marks', t, code, prog)
        o = off['outline']
        diff = DIFFICULTY[COURSE_META[code][4]]
        tch = off['teacher']
        off_eff = max(-0.03, min(0.03, rng.gauss(0, 0.018)))
        clo_eff = {c: rng.gauss(0, CLO_OFFERING_SD) for c in range(1, len(o['clos']) + 1)}
        clo_share = defaultdict(float)
        for u in off['units']:
            for q in u['questions']:
                clo_share[q['clo']] += q['marks'] * u['pct'] / u['total'] / u['units']
        tot_share = sum(clo_share.values())
        _m = sum(clo_eff[c] * clo_share[c] for c in clo_share) / tot_share
        clo_eff = {c: clo_eff[c] - _m for c in clo_eff}
        # GA difficulty, zero-sum over the course's marks: hard-GA questions are harder and
        # easy-GA ones easier without moving course totals, so students who pass the
        # course can still miss a hard GA (retakes would erase it otherwise).
        ga_eff = {c: GA_SCALE * GA_ADJ[o['clos'][c - 1]['ga']] for c in clo_share}
        _g = sum(ga_eff[c] * clo_share[c] for c in clo_share) / tot_share
        for c in clo_share:
            clo_eff[c] += ga_eff[c] - _g
        clo_ga = {c: o['clos'][c - 1]['ga'] for c in clo_share}
        if len(set(clo_ga.values())) > 1 and rng.random() < P_BAD_CLO:
            bad = rng.choice(sorted(set(clo_ga.values())))
            bad_eff = {c: (-BAD_CLO_DROP if clo_ga[c] == bad else 0.0) for c in clo_share}
            _b = sum(bad_eff[c] * clo_share[c] for c in clo_share) / tot_share
            for c in clo_share:
                clo_eff[c] += bad_eff[c] - _b
        ga_share = defaultdict(float)
        for c, g in clo_ga.items():
            ga_share[g] += clo_share[c] / tot_share
        lab_factor = GAP_LAB if o['is_lab'] else 1.0
        gap = {g: p * lab_factor for g, p in self._ga_gap(off, clo_ga).items() if ga_share[g] <= GAP_SHARE_CAP}
        gap_rng = R('ga-gap', t, code, prog)
        q_eff = {}
        for u in off['units']:
            for q in u['questions']:
                q_eff[q['qid']] = rng.gauss(0, 0.05)
        is_fyp = off['tmpl'] in ('F1', 'F2')
        theory = not o['is_lab']
        final_unit = [u for u in off['units'] if u['key'] == 'F'][0]
        roster = sorted(off['roster'], key=lambda x: x[0].reg)
        for s, attempt in roster:
            st = off['status'].get(s.reg, '')
            aff = s.aff.setdefault(code, rng.gauss(0, AFFINITY_SD))
            a = (s.z + s.trend * (s.semester(t) - 1) + s.batch['batch_eff'] + aff
                 + RETAKE_BONUS.get(attempt, 1.0))
            if a > TOP_CAP:
                a = TOP_CAP + 0.5 * (a - TOP_CAP)
            # The student's relative strength in each CLO, zero-sum over the course's marks.
            # Strong students are even across CLOs; weaker ones have CLOs they never got.
            clo_sd = STUDENT_CLO_SD + (WEAK_CLO_SD - STUDENT_CLO_SD) * sigmoid(-3.0 * a)
            raw = {c: rng.gauss(0, clo_sd * s.cons) for c in clo_share}
            mean = sum(raw[c] * clo_share[c] for c in raw) / tot_share
            sclo = {c: raw[c] - mean for c in raw}
            # Each student's lasting strengths and weaknesses by GA (good at coding, weak
            # at analysis...), the same in every course, zero-sum so totals don't move.
            if not hasattr(s, 'ga_aff'):
                grng = R('ga-aff', s.reg)
                s.ga_aff = {g: grng.gauss(0, 1) for g in range(1, 11)}
            graw = {c: GA_STUDENT_SD * s.ga_aff[o['clos'][c - 1]['ga']] for c in clo_share}
            gmean = sum(graw[c] * clo_share[c] for c in clo_share) / tot_share
            sclo = {c: sclo[c] + graw[c] - gmean for c in sclo}
            if len(set(clo_ga.values())) > 1:
                p_miss = MISS_BASE + MISS_WEAK * sigmoid(-MISS_SLOPE * a)
                missed = {g for g in set(clo_ga.values()) if rng.random() < p_miss}
                miss = {c: (-MISS_DROP if clo_ga[c] in missed else 0.0) for c in clo_share}
                if any(miss.values()) and not all(miss.values()):
                    mmean = sum(miss[c] * clo_share[c] for c in clo_share) / tot_share
                    sclo = {c: sclo[c] + miss[c] - mmean for c in sclo}
            # GAs a student doesn't get in a course: at most half of its marks between them,
            # so the rest of the course can make up for them.
            abil_factor = math.exp(-GAP_ABIL * a)
            drawn = [g for g, p in gap.items() if gap_rng.random() < min(0.95, p * abil_factor)]
            gap_rng.shuffle(drawn)
            gap_missed = set()
            for g in drawn:
                if sum(ga_share[x] for x in gap_missed) + ga_share[g] <= GAP_SHARE_CAP:
                    gap_missed.add(g)
            marks, scores, lost, room = {}, {}, 0.0, []
            for u in off['units']:
                if st == 'withdrawn' and u['date'] >= off['mid_start']:
                    continue
                if st == 'absent' and u['key'] == 'F':
                    continue
                mean, sens = (FYP_EXAM if (is_fyp and u['key'] in ('M', 'F')) else CAT_MODEL[u['key']])
                abil = ABIL_SCALE * sens * (a if a >= 0 else LOW_TAIL * a)
                unit_noise = rng.gauss(0, 0.05 * s.cons)
                skip_unit = (u['key'] == 'A' and rng.random() < P_NO_SUBMIT * 2 * sigmoid(-1.2 * a))
                for q in u['questions']:
                    if skip_unit:
                        marks[q['qid']] = 0.0
                        continue
                    bloom = BLOOM_ADJ.get(o['clos'][q['clo'] - 1]['bloom'], 0.0)
                    f = (mean + MEAN_SHIFT + diff + bloom + tch.leniency + off_eff + clo_eff[q['clo']]
                         + q_eff[q['qid']] + sclo[q['clo']] + abil + unit_noise + rng.gauss(0, QUESTION_SD * s.cons))
                    f = min(1.0, max(0.0, f))
                    w = q['marks'] * u['pct'] / u['total'] / u['units']
                    if gap_missed and clo_ga[q['clo']] in gap_missed:
                        if gap_rng.random() < GAP_HIT:
                            missed_f = f * gap_rng.uniform(*GAP_KEEP)
                            lost += (f - missed_f) * w
                            f = missed_f
                    elif gap_missed:
                        room.append((q['qid'], w))
                    scores[q['qid']] = (f, q['marks'])
            if lost and room:
                # Made up on the other questions, in proportion to the room left on each.
                head = sum((1.0 - scores[qid][0]) * w for qid, w in room)
                if head > 0:
                    k = min(1.0, GAP_COMP * lost / head)
                    for qid, _w in room:
                        f, mx = scores[qid]
                        scores[qid] = (f + (1.0 - f) * k, mx)
            for qid, (f, mx) in scores.items():
                marks[qid] = min(mx, max(0.0, round(f * mx * 2) / 2))
            if theory and not st and rng.random() < P_SKIP_LAST:
                marks[final_unit['questions'][-1]['qid']] = 0.0
            off['marks'][s.reg] = marks
        self._avoid_empty_units(off)

    def _lasting_ga(self, kind, key):
        cache = self.__dict__.setdefault('_lasting', {})
        if (kind, key) not in cache:
            grng = R(kind, key)
            cache[(kind, key)] = {g: grng.gauss(0, 1) for g in range(1, 11)}
        return cache[(kind, key)]

    def _ga_gap(self, off, clo_ga):
        """{GA: chance a student of this section doesn't get it}, for sections with 2+ GAs."""
        gas = set(clo_ga.values())
        if len(gas) < 2:
            return {}
        prog, code = off['prog'], off['code']
        weak = PROG_GA_WEAK.get(prog, {})
        pg, cg = self._lasting_ga('prog-ga', prog), self._lasting_ga('course-ga', code)
        srng = R('section-ga', off['t'], code, prog)
        sg = {g: srng.gauss(0, 1) for g in range(1, 11)}
        gap = {g: GAP_BASE[g] + weak.get(g, 0.0) + PROG_GA_SD * pg[g] + COURSE_GA_SD * cg[g] + SECTION_GA_SD * sg[g]
               for g in sorted(gas)}
        return {g: p for g, p in gap.items() if p > 0}

    def _avoid_empty_units(self, off):
        """A unit where no regular student scored above 0 is flagged by the app; never happens in practice."""
        regular = [s for s, _a in off['roster'] if not off['status'].get(s.reg)]
        if not regular:
            return
        for u in off['units']:
            if not any(off['marks'][s.reg].get(q['qid'], 0) > 0 for s in regular for q in u['questions']):
                best = max(regular, key=lambda s: s.z)
                q = u['questions'][0]
                off['marks'][best.reg][q['qid']] = min(q['marks'], max(0.5, round(q['marks'] * 0.6 * 2) / 2))

    def moderate(self, off):
        """
        Results moderation: when more than 30% of a section would fail, the teacher
        re-marks the final more leniently (at most +4 of its marks per student, spread
        over the questions where the student lost marks) until no more than 25% fail.
        """
        regular = [s for s, _a in off['roster'] if not off['status'].get(s.reg)]
        if len(regular) < 8:
            return 0
        final = [u for u in off['units'] if u['key'] == 'F'][0]

        def fail_share():
            return sum(1 for s in regular if sc.sheet_total(off['units'], off['marks'][s.reg]) < 60) / len(regular)
        if fail_share() <= 0.30:
            return 0
        steps = 0
        while fail_share() > 0.25 and steps < 8:
            steps += 1
            for s in regular:
                m = off['marks'][s.reg]
                room = [q for q in final['questions'] if m.get(q['qid'], 0) <= q['marks'] - 0.5]
                if room:
                    q = max(room, key=lambda q: q['marks'] - m[q['qid']])
                    m[q['qid']] += 0.5
        return steps

    def lift(self, off):
        """A generous teacher nudges one or two students from just under 60% to just over it."""
        tch = off['teacher']
        if tch.leniency < 0.014:
            return []
        rng = R('lift', off['t'], off['code'], off['prog'])
        cands = []
        for s, _a in off['roster']:
            if off['status'].get(s.reg):
                continue
            tot = sc.sheet_total(off['units'], off['marks'][s.reg])
            if 57.0 <= tot < 60.0:
                cands.append((tot, s))
        cands.sort(key=lambda x: -x[0])
        lifted = []
        for tot, s in cands:
            if len(lifted) >= (1 if rng.random() < 0.6 else 2):
                break
            done = self._try_lift(off, s, 60.0 - tot)
            if done:
                lifted.append(s.reg)
        return lifted

    def _try_lift(self, off, s, need):
        # Sessional units ordered by how much one raw mark is worth.
        cat_max = defaultdict(float)
        for u in off['units']:
            cat_max[u['cat']] += sum(q['marks'] for q in u['questions'])
        options = []
        for u in off['units']:
            if u['key'] in ('M', 'F', 'Q'):
                continue
            worth = u['pct'] / cat_max[u['cat']]
            options.append((-worth, u['key'], u['no'], u, worth))
        options.sort(key=lambda x: x[:3])
        marks = off['marks'][s.reg]
        for _w, _k, _n, u, worth in options:
            raw = math.ceil((need + 0.005) / worth * 2) / 2
            if raw > 2.0:
                continue
            room = [(q, q['marks'] - marks.get(q['qid'], 0.0)) for q in u['questions']]
            if sum(r for _q, r in room) < raw:
                continue
            left = raw
            for q, r in sorted(room, key=lambda x: -x[1]):
                add = min(r, left)
                if add > 0:
                    marks[q['qid']] = marks.get(q['qid'], 0.0) + add
                    left -= add
                if left <= 0:
                    break
            new = sc.sheet_total(off['units'], marks)
            assert new >= 60.0, (s.reg, new)
            return True
        return False

    def choose_statuses(self, off):
        rng = R('status', off['t'], off['code'], off['prog'])
        for s, attempt in sorted(off['roster'], key=lambda x: x[0].reg):
            w = 2 * sigmoid(-1.1 * (s.z + s.batch['batch_eff']))
            r = rng.random()
            if r < P_WITHDRAW * w and (off['t'], s.reg) not in self.withdrew:
                off['status'][s.reg] = 'withdrawn'
                self.withdrew.add((off['t'], s.reg))
            elif r < (P_WITHDRAW + P_ABSENT) * w:
                off['status'][s.reg] = 'absent'

    # ── the term loop ─────────────────────────────────────────────────────
    def run(self, n_terms):
        for t in range(n_terms):
            t0 = time.time()
            new_students = self.admit(t)
            self.choose_electives(t)
            sections = self.enrol(t)
            keys = sorted(sections, key=lambda k: (SEM_OF[k[1]][k[0]], k[0], sc.PROGRAM_CODES.index(k[1])))
            assign, hired = self.staff_term(t, keys)
            offerings = []
            self.offerings_by_term[t] = offerings
            for i, (code, prog) in enumerate(keys):
                off = self.build_offering(t, code, prog, assign[i], sections[(code, prog)])
                self.choose_statuses(off)
                offerings.append(off)
            moderated = 0
            for off in offerings:
                self.mark_offering(off)
                off['moderated'] = self.moderate(off)
                moderated += 1 if off['moderated'] else 0
            lifted = 0
            for off in offerings:
                off['lifted'] = self.lift(off)
                lifted += len(off['lifted'])
            self.plan_fa26_states(t, offerings)
            grades = self.w.write_term(self, t, new_students, hired, offerings)
            self.apply_grades(t, offerings, grades)
            self.dropouts(t)
            n_enr = sum(len(o['roster']) for o in offerings)
            n_marks = sum(len(m) for o in offerings for m in o['marks'].values())
            n_ret = sum(1 for o in offerings for _s, a in o['roster'] if a > 1)
            print(f'{term_label(t)}: {len(offerings)} sections, {n_enr} enrolments ({n_ret} retakes), '
                  f'{len(new_students)} admitted, {len(hired)} teachers hired ({len(self.teachers)} total), '
                  f'{n_marks} question marks, {moderated} moderated, {lifted} lifted, {time.time() - t0:.1f}s', flush=True)
            for o in offerings:          # marks are in the database now
                if t < len(TERMS) - 1 and not isinstance(self.w, DryWriter):
                    o['marks'] = {reg: None for reg in o['marks']}

    def plan_fa26_states(self, t, offerings):
        for o in offerings:
            o['state'] = 'closed'
        if t != len(TERMS) - 1:
            return
        rng = R('fa26-states')
        others = [o for o in offerings if o['semester'] != 8]
        for o in offerings:
            if o['semester'] == 8:
                o['state'] = 'closed'
        # Teachers either hand in all their remaining sections or none yet; aim for ~60%.
        by_teacher = defaultdict(list)
        for o in others:
            by_teacher[o['teacher'].idx].append(o)
        tids = sorted(by_teacher)
        rng.shuffle(tids)
        target = round(0.6 * len(others))
        done = 0
        for tid in tids:
            group = by_teacher[tid]
            state = 'submitted' if done + len(group) <= target + 2 and done < target else 'active'
            for o in group:
                o['state'] = state
            if state == 'submitted':
                done += len(group)
        # Exactly two sections were sent back: different teachers and programs.
        subs = [o for o in others if o['state'] == 'submitted' and o['tmpl'] not in ('F1', 'F2')
                and any(not o['status'].get(s.reg) for s, _a in o['roster'])]
        rng.shuffle(subs)
        first = subs[0]
        second = next(o for o in subs[1:] if o['prog'] != first['prog'] and o['teacher'] is not first['teacher'])
        for o, kind in ((first, 'mid'), (second, 'assignment' if any(u['key'] == 'A' for u in second['units']) else 'mid')):
            o['state'] = 'returned'
            o['return_kind'] = kind

    def apply_grades(self, t, offerings, grades):
        for o in offerings:
            pcts = [grades[(s.reg, o['code'])][0] for s, _a in o['roster']
                    if (s.reg, o['code']) in grades and not o['status'].get(s.reg)]
            o['avg'] = sum(pcts) / len(pcts) if pcts else None
            for s, _a in o['roster']:
                g = grades.get((s.reg, o['code']))
                if g is not None:
                    s.history[o['code']].append((t, g[1], g[0]))

    def dropouts(self, t):
        for (tb, prog), intake in sorted(self.intakes.items()):
            due = sum(1 for ds in intake['drop_plan'] if tb + ds - 1 == t)
            if not due:
                continue
            pool = [s for s in intake['students'] if s.active(t) and s.enrolled.get(t)]

            def badness(s):
                rows = [(c, s.history[c][-1]) for c in s.enrolled[t] if s.history.get(c) and s.history[c][-1][0] == t]
                fails = sum(1 for _c, h in rows if h[1] in ('F', 'W'))
                avg = sum(h[2] for _c, h in rows) / len(rows) if rows else 100
                return (fails, -avg)
            if not pool:
                continue
            for s in sorted(pool, key=lambda x: (badness(x), x.reg), reverse=True)[:due]:
                s.dropped_after = t
                intake['dropouts'].append(s)


def unit_fraction(key, no, n, tmpl):
    table = {
        'A': {3: [0.28, 0.58, 0.86], 2: [0.35, 0.82]},
        'Q': {3: [0.22, 0.55, 0.80], 4: [0.18, 0.38, 0.62, 0.84]},
        'LP': {6: [0.10, 0.25, 0.40, 0.56, 0.72, 0.88]},
        'LR': {4: [0.22, 0.42, 0.66, 0.88]},
        'CP': {1: [0.93], 2: [0.38, 0.85]},
    }
    if key in table:
        return table[key][n][no - 1]
    if key == 'PR':
        return 0.20 if tmpl == 'F1' else 0.95
    return {'PBL': 0.92, 'P': 0.94, 'OEL': 0.78, 'CPt': 0.99, 'V': 0.97, 'OA': 0.42}[key]


def base36(rng, k):
    return ''.join(rng.choice('0123456789abcdefghijklmnopqrstuvwxyz') for _ in range(k))


# ═══════════════════════════════════════════════════════════════════════════
# Dry run: grades from the in-memory sheet total (calibration only)
# ═══════════════════════════════════════════════════════════════════════════

class DryWriter:
    def write_term(self, sim, t, new_students, hired, offerings):
        from core.views import READY1_SCALE
        grades = {}
        for o in offerings:
            if o['state'] != 'closed':
                continue
            for s, _a in o['roster']:
                st = o['status'].get(s.reg, '')
                tot = sc.sheet_total(o['units'], o['marks'][s.reg])
                g = next(gr for gr, th, _p in READY1_SCALE if tot >= th)
                grades[(s.reg, o['code'])] = (round(tot, 2), 'W' if st == 'withdrawn' else g)
        return grades


# ═══════════════════════════════════════════════════════════════════════════
# Database writer
# ═══════════════════════════════════════════════════════════════════════════

class DBWriter:
    def __init__(self):
        from django.contrib.auth.hashers import make_password
        self.pw = make_password(PASSWORD)
        self.ga = {}          # (prog, n) -> GraduateAttribute
        self.course = {}      # (code, prog) -> Course
        self.units = {}       # (course pk, cat name, unit no) -> UnitItem
        self.users = {}

    # ── one-off setup in January 2023 ─────────────────────────────────────
    def setup(self):
        from django.db import transaction
        from core.models import (User, Department, Program, GraduateAttribute, ProgramObjective, POGAMapping,
                                 DeptAdminProfile, QAProfile, AdmissionProfile, Course, MarksCategory,
                                 UnitItem, SemesterPlan)
        rng = R('setup')
        with transaction.atomic():
            def user(email, role, when, **extra):
                first, last = NAMES.STAFF[email]
                u = User.objects.create(username=email, email=email, first_name=first, last_name=last,
                                        role=role, password=self.pw, must_change_password=False,
                                        is_active=True, date_joined=when, **extra)
                self.users[email] = u
                return u
            day = dt.date(2023, 1, 2)
            user('admin@test.com', 'admin', at(day, 9, 12), is_staff=True, is_superuser=True)
            dept = Department.objects.create(**DEPARTMENT)
            Department.objects.filter(pk=dept.pk).update(created_at=at(dt.date(2023, 1, 3), 10, 5),
                                                         updated_at=at(dt.date(2023, 1, 3), 10, 5))
            self.dept = dept
            progs = {}
            for i, p in enumerate(PROGRAMS):
                prog = Program.objects.create(department=dept, **p)
                when = at(dt.date(2023, 1, 3), 10, 20 + i * 7)
                Program.objects.filter(pk=prog.pk).update(created_at=when, updated_at=when)
                progs[p['code']] = prog
            self.progs = progs
            for pi, code in enumerate(sc.PROGRAM_CODES):
                for n, (name, desc) in enumerate(GRADUATE_ATTRIBUTES, start=1):
                    ga = GraduateAttribute.objects.create(ga_id=f'GA-{code}-{n}', name=name, description=desc,
                                                          department=dept, program=progs[code])
                    self.ga[(code, n)] = ga
                GraduateAttribute.objects.filter(program=progs[code]).update(
                    created_at=at(dt.date(2023, 1, 4), 11, 10 + pi * 9))
                for po_code, text, gas in PROGRAM_OBJECTIVES[code]:
                    po = ProgramObjective.objects.create(program=progs[code], code=po_code, description=text)
                    for n in gas:
                        POGAMapping.objects.create(program_objective=po, graduate_attribute=self.ga[(code, n)])
            adm = user('computing@test.com', 'dept_admin', at(dt.date(2023, 1, 4), 9, 40))
            self.admin_profile = DeptAdminProfile.objects.create(user=adm, employee_id='ADM-COMP-001', department=dept)
            qa = user('qa@test.com', 'qa', at(dt.date(2023, 1, 4), 9, 55))
            QAProfile.objects.create(user=qa, employee_id='QA-COMP-001', department=dept)
            ad = user('admission@test.com', 'admission', at(dt.date(2023, 1, 5), 10, 15))
            AdmissionProfile.objects.create(user=ad, employee_id='ADMN-COMP-001', department=dept)

            # Catalog courses, marking structures and semester plans.
            for pi, prog in enumerate(sc.PROGRAM_CODES):
                for code in sorted(SEM_OF[prog], key=lambda c: (SEM_OF[prog][c], c)):
                    title, cr, ctype, tmpl, _d = COURSE_META[code]
                    o = OUTLINES[code]
                    c = Course.objects.create(code=code, title=title, type=ctype,
                                              subtype='lab' if o['is_lab'] else 'theory',
                                              department=dept, program=progs[prog], credit_hours=cr)
                    c.mapped_gas.set(sorted({self.ga[(prog, x['ga'])] for x in o['clos']}, key=lambda g: g.pk))
                    self.course[(code, prog)] = c
                    names = LAB_CATEGORY_NAMES if o['is_lab'] else THEORY_CATEGORY_NAMES
                    tpl = {CAT_NAMES[k]: (k, pct, n, tot) for k, pct, n, tot in TEMPLATES[tmpl]}
                    for order, cname in enumerate(names):
                        if cname in tpl:
                            k, pct, n, tot = tpl[cname]
                            cat = MarksCategory.objects.create(course=c, name=cname, percentage=pct, units=n, order=order)
                            for no, wgt in zip(range(1, n + 1), sc.unit_weightages(n)):
                                ui = UnitItem.objects.create(
                                    category=cat, unit_no=no, passing=tot / 2, total_marks=tot, weightage=wgt,
                                    mapped_clos=[f'CLO-{x}' for x in o['bp'][(k, no)]])
                                self.units[(c.pk, cname, no)] = ui
                        else:
                            MarksCategory.objects.create(course=c, name=cname, percentage=0, units=0, order=order)
                Course.objects.filter(program=progs[prog]).update(
                    created_at=at(dt.date(2023, 1, 6 + pi), 10, 0), updated_at=at(dt.date(2023, 1, 9 + pi), 15, 30))
                for i, entries in enumerate(PLANS[prog], start=1):
                    codes = []
                    for e in entries:
                        codes.extend(e[1:] if isinstance(e, tuple) else [e])
                    sp = SemesterPlan.objects.create(program=progs[prog], semester=sc.SEMESTER_LABELS[i - 1],
                                                     course_codes=codes, updated_by=self.admin_profile)
                    when = at(dt.date(2023, 1, 9 + pi), 16, 5 + i)
                    SemesterPlan.objects.filter(pk=sp.pk).update(created_at=when, updated_at=when)

    # ── a term ────────────────────────────────────────────────────────────
    def write_term(self, sim, t, new_students, hired, offerings):
        from django.db import transaction
        with transaction.atomic():
            self._people(t, new_students, hired)
            ics = self._offerings(t, offerings)
            self._marks(offerings, ics)
            self._crosscheck(offerings, ics)
            return self._close(t, offerings, ics)

    def _people(self, t, new_students, hired):
        from core.models import User, Student as StudentProfile, AdmissionStudent, InstructorProfile, semester_from_reg_no
        cal = calendar(t)
        rng = R('people', t)
        season = TERMS[t][0]
        users, adms, created = [], [], {}
        for s in new_students:
            when = rand_dt(rng, *cal['intake'])
            created[s.reg] = when
            email = f'student{s.idx}@test.com'
            users.append(User(username=email, email=email, first_name=s.first, last_name=s.last, role='student',
                              password=self.pw, must_change_password=False, is_active=True,
                              date_joined=when + dt.timedelta(milliseconds=rng.randint(120, 600))))
            adms.append(AdmissionStudent(reg_no=s.reg, name=s.name, email=email, department=self.dept,
                                         program=self.progs[s.prog], batch=season,
                                         semester=semester_from_reg_no(s.reg, sc.TODAY)))
        User.objects.bulk_create(users, batch_size=BATCH)
        AdmissionStudent.objects.bulk_create(adms, batch_size=BATCH)
        by_email = {u.email: u for u in User.objects.filter(email__in=[u.email for u in users])}
        StudentProfile.objects.bulk_create([
            StudentProfile(user=by_email[f'student{s.idx}@test.com'], reg_no=s.reg, program=self.progs[s.prog],
                           department=self.dept, batch_year=TERMS[t][1]) for s in new_students], batch_size=BATCH)
        rows = list(AdmissionStudent.objects.filter(reg_no__in=[s.reg for s in new_students]))
        for a in rows:
            a.created_at = a.updated_at = created[a.reg_no]
        AdmissionStudent.objects.bulk_update(rows, ['created_at', 'updated_at'], batch_size=BATCH)
        start = cal['term_start']
        for tch in hired:
            when = rand_dt(rng, start - dt.timedelta(days=21), start - dt.timedelta(days=7))
            u = User.objects.create(username=tch.email, email=tch.email, first_name=tch.first, last_name=tch.last,
                                    role='instructor', password=self.pw, must_change_password=False,
                                    is_active=True, date_joined=when)
            tch.profile_obj = InstructorProfile.objects.create(user=u, employee_id=tch.emp, department=self.dept,
                                                               designation=tch.designation)

    def _offerings(self, t, offerings):
        from core.models import CourseAssignment, InstructorCourse, CLO
        cas, ics = [], []
        for o in offerings:
            course = self.course[(o['code'], o['prog'])]
            cas.append(CourseAssignment(instructor=o['teacher'].profile_obj, course=course,
                                        program=self.progs[o['prog']], assigned_by=self.admin_profile,
                                        academic_year=term_label(t)))
            ics.append(InstructorCourse(
                instructor=o['teacher'].profile_obj, catalog_course=course, frontend_id=o['frontend_id'],
                course_type='Lab' if o['outline']['is_lab'] else 'Theory', code=o['code'], title=course.title,
                department=self.dept, program=self.progs[o['prog']], credit_hours=course.credit_hours,
                clo_count=len(o['outline']['clos']), selected_grading_system='ready1',
                semester=sc.SEMESTER_LABELS[o['semester'] - 1], academic_year=term_label(t)))
        CourseAssignment.objects.bulk_create(cas, batch_size=BATCH)
        InstructorCourse.objects.bulk_create(ics, batch_size=BATCH)
        for o, ca, ic in zip(offerings, cas, ics):
            ca.created_at = ca.updated_at = o['assign_at']
            ic.created_at = ic.updated_at = o['assign_at'] + dt.timedelta(milliseconds=350)
            o['ic_id'] = ic.pk
        CourseAssignment.objects.bulk_update(cas, ['created_at', 'updated_at'], batch_size=BATCH)
        clos = []
        for o, ic in zip(offerings, ics):
            for k, c in enumerate(o['outline']['clos'], start=1):
                clos.append(CLO(course=ic, code=f'CLO-{k}', description=c['text'],
                                mapped_ga=self.ga[(o['prog'], c['ga'])], order=k))
        CLO.objects.bulk_create(clos, batch_size=BATCH)
        return ics

    def _marks(self, offerings, ics):
        from core.models import OBEQuestion, CourseStudent, OBEStudentMark, StudentMark
        qrows, keys = [], []
        for o, ic in zip(offerings, ics):
            cpk = self.course[(o['code'], o['prog'])].pk
            seq = sorted(((u['date'], i, k, u, q) for i, u in enumerate(o['units'])
                          for k, q in enumerate(u['questions'])), key=lambda x: (x[0], x[1], x[2]))
            for order, (_d, _i, _k, u, q) in enumerate(seq):
                ui = self.units[(cpk, u['cat'], u['no'])]
                qrows.append(OBEQuestion(course=ic, unit_item=ui, frontend_id=q['fid'], category_name=u['cat'],
                                         unit_no=u['no'], question_name=q['name'], max_marks=q['marks'],
                                         mapped_clos=[f"CLO-{q['clo']}"], order=order))
                keys.append((o['frontend_id'], q['qid']))
        OBEQuestion.objects.bulk_create(qrows, batch_size=BATCH)
        qpk = {k: r.pk for k, r in zip(keys, qrows)}
        cs_rows = []
        for o, ic in zip(offerings, ics):
            for s, _a in sorted(o['roster'], key=lambda x: x[0].reg):
                cs_rows.append(CourseStudent(course=ic, reg_no=s.reg, name=s.name,
                                             result_status=o['status'].get(s.reg, '')))
        CourseStudent.objects.bulk_create(cs_rows, batch_size=BATCH)
        cs_pk = {(r.course_id, r.reg_no): r.pk for r in cs_rows}
        om, sm = [], []
        for o, ic in zip(offerings, ics):
            cpk = self.course[(o['code'], o['prog'])].pk
            for reg, marks in sorted(o['marks'].items()):
                spk = cs_pk[(ic.pk, reg)]
                for u in o['units']:
                    got = [marks[q['qid']] for q in u['questions'] if q['qid'] in marks]
                    if not got:
                        continue
                    assert len(got) == len(u['questions'])
                    for q in u['questions']:
                        om.append(OBEStudentMark(student_id=spk, question_id=qpk[(o['frontend_id'], q['qid'])],
                                                 score=marks[q['qid']]))
                    sm.append(StudentMark(student_id=spk, unit_item=self.units[(cpk, u['cat'], u['no'])],
                                          score=sum(got)))
            if len(om) > 20000:
                OBEStudentMark.objects.bulk_create(om, batch_size=BATCH)
                om = []
        OBEStudentMark.objects.bulk_create(om, batch_size=BATCH)
        StudentMark.objects.bulk_create(sm, batch_size=BATCH)

    def _prefetched(self, ids):
        from core.models import InstructorCourse
        from core.views import _marks_with_unit, _marks_with_question
        return list(InstructorCourse.objects.filter(pk__in=ids).select_related(
            'instructor__user', 'department', 'program', 'catalog_course').prefetch_related(
            _marks_with_unit(), _marks_with_question(), 'obe_questions', 'grade_scale',
            'catalog_course__markscategories__unit_items__questions').order_by('pk'))

    def _crosscheck(self, offerings, ics):
        """The app's mark-sheet total must equal the simulation's for every student."""
        from core.views import _sheet_course_total
        by_id = {o['ic_id']: o for o in offerings}
        for ic in self._prefetched([o['ic_id'] for o in offerings]):
            o = by_id[ic.pk]
            for cs in ic.students.all():
                mine = sc.sheet_total(o['units'], o['marks'][cs.reg_no])
                app = _sheet_course_total(cs)['total']
                assert abs(mine - app) < 1e-6, (ic.frontend_id, cs.reg_no, mine, app)

    def _close(self, t, offerings, ics):
        from core.models import InstructorCourse, FinalResult
        from core.views import _submission_check, _grading_structure_errors, _finalize_offering
        cal = calendar(t)
        rng = R('close', t)
        admin = self.users['computing@test.com']
        by_id = {o['ic_id']: o for o in offerings}
        last_term = t == len(TERMS) - 1
        stamps = {}
        for ic in self._prefetched(list(by_id)):
            o = by_id[ic.pk]
            check = _submission_check(ic)
            errs = _grading_structure_errors(ic)
            assert not (check['errors'] or check['missing'] or check['warnings'] or errs), (ic.frontend_id, check, errs)
            state = o['state']
            if last_term:
                if o['semester'] == 8:
                    sub = rand_dt(rng, dt.date(2026, 12, 11), dt.date(2026, 12, 11))
                    fin = rand_dt(rng, dt.date(2026, 12, 12), dt.date(2026, 12, 12), 10, 17)
                else:
                    sub = rand_dt(rng, dt.date(2026, 12, 11), dt.date(2026, 12, 12))
                    fin = None
            else:
                sub = rand_dt(rng, *cal['submit'])
                fin = rand_dt(rng, max(sub.date() + dt.timedelta(days=1), cal['finalize'][0]), cal['finalize'][1])
            if state == 'closed':
                ic.submitted_at = sub
                ic.submission_warnings = []
                ic.save(update_fields=['submitted_at', 'submission_warnings'])
                _finalize_offering(ic, admin)
                stamps[ic.pk] = {'submitted_at': sub, 'closed_at': fin, 'updated_at': fin}
            elif state == 'submitted':
                stamps[ic.pk] = {'submitted_at': sub, 'updated_at': sub}
            elif state == 'returned':
                sub = rand_dt(rng, dt.date(2026, 12, 11), dt.date(2026, 12, 11))
                ret = rand_dt(rng, dt.date(2026, 12, 12), dt.date(2026, 12, 12), 10, 17)
                stamps[ic.pk] = {'submitted_at': None, 'returned_at': ret, 'updated_at': ret,
                                 'return_note': self._return_note(o)}
            else:
                last_save = rand_dt(rng, dt.date(2026, 12, 10), dt.date(2026, 12, 12), 10, 22)
                stamps[ic.pk] = {'updated_at': min(last_save, LATEST)}
        # Backdate everything the app stamped with "now".
        rows = list(InstructorCourse.objects.filter(pk__in=list(stamps)))
        for ic in rows:
            for f, v in stamps[ic.pk].items():
                setattr(ic, f, v)
            ic.created_at = by_id[ic.pk]['assign_at'] + dt.timedelta(milliseconds=350)
        InstructorCourse.objects.bulk_update(
            rows, ['submitted_at', 'closed_at', 'updated_at', 'created_at', 'returned_at', 'return_note'],
            batch_size=BATCH)
        for pk, st in stamps.items():
            if st.get('closed_at'):
                FinalResult.objects.filter(source_course_id=pk).update(finalized_at=st['closed_at'])
        grades = {}
        for r in FinalResult.objects.filter(academic_year=term_label(t)).values_list(
                'student_reg_no', 'course_code', 'final_percentage', 'grade_letter'):
            grades[(r[0], r[1])] = (r[2], r[3])
        return grades

    def _return_note(self, o):
        regular = [s for s, _a in sorted(o['roster'], key=lambda x: x[0].reg) if not o['status'].get(s.reg)]
        s = regular[len(regular) // 2]
        if o['return_kind'] == 'mid':
            mid = [u for u in o['units'] if u['key'] == 'M'][0]
            q = mid['questions'][-1]['name'].split(':')[0]
            o['return_detail'] = (s.reg, f'Mid Term {q}')
            return (f'Mid term {q} marks of {s.reg} look wrong. The total on the answer script does not match '
                    f'the mark sheet. Please recheck against the answer script and resubmit.')
        a = [u for u in o['units'] if u['key'] == 'A'][-1]
        o['return_detail'] = (s.reg, f"Assignment {a['no']}")
        return (f"Assignment {a['no']} marks of {s.reg} do not match the marked copy uploaded on the LMS. "
                f"Please recheck and resubmit.")

    def finish(self, sim):
        """Last logins and other per-user timestamps."""
        from core.models import User
        rng = R('logins')
        rows = []
        for u in User.objects.all():
            if u.role == 'student':
                when = rand_dt(rng, dt.date(2026, 12, 1), dt.date(2026, 12, 12), 8, 23)
            elif u.role == 'instructor':
                when = rand_dt(rng, dt.date(2026, 12, 10), dt.date(2026, 12, 12), 9, 20)
            else:
                when = rand_dt(rng, dt.date(2026, 12, 12), dt.date(2026, 12, 12), 9, 18)
            dropped = None
            if u.role == 'student':
                s = sim.by_email.get(u.email)
                if s and s.dropped_after is not None:
                    end = calendar(s.dropped_after)['finalize'][1]
                    when = rand_dt(rng, end, end + dt.timedelta(days=10), 9, 22)
                    dropped = True
            u.last_login = min(when, LATEST) if not dropped else when
            rows.append(u)
        User.objects.bulk_update(rows, ['last_login'], batch_size=BATCH)


# ═══════════════════════════════════════════════════════════════════════════

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--terms', type=int, default=len(TERMS))
    ap.add_argument('--db')
    ap.add_argument('--dry', action='store_true')
    args = ap.parse_args()
    started = time.time()
    sc.setup_django(args.db)
    from django.conf import settings
    from core.models import User
    if args.dry:
        writer = DryWriter()
    else:
        if User.objects.exists():
            print(f"REFUSING TO RUN: the database {settings.DATABASES['default']['NAME']} already has "
                  f"{User.objects.count()} users. This generator only fills an empty, freshly migrated "
                  f"database (see README: backup -> delete -> migrate -> build).", file=sys.stderr)
            sys.exit(2)
        writer = DBWriter()
        writer.setup()
    sim = Simulation(writer)
    sim.run(args.terms)
    sim.by_email = {f'student{s.idx}@test.com': s for s in sim.students}
    if not args.dry:
        writer.finish(sim)
    if args.dry:
        report_dry(sim)
    print(f'Done in {time.time() - started:.0f}s')
    return sim


def report_dry(sim):
    shares, ga = [], defaultdict(list)
    for offs in sim.offerings_by_term.values():
        for o in offs:
            regs = [s.reg for s, _a in o['roster'] if o['status'].get(s.reg) != 'withdrawn' and o['marks'].get(s.reg)]
            if not regs:
                continue
            qs = [q for u in o['units'] for q in u['questions']]
            for c in range(1, len(o['outline']['clos']) + 1):
                cq = [q for q in qs if q['clo'] == c]
                mx = sum(q['marks'] for q in cq)
                att = sum(1 for r in regs if sum(o['marks'][r].get(q['qid'], 0) for q in cq) / mx >= 0.5)
                shares.append(att / len(regs) * 100)
                passq = [sum(1 for q in cq if o['marks'][r].get(q['qid'], 0) / q['marks'] >= 0.5) / len(cq) for r in regs]
                ga[o['outline']['clos'][c - 1]['ga']].append(sum(1 for p in passq if p >= 0.5) / len(regs) * 100)
    shares.sort()
    n = len(shares)
    print(f'CLO attainment pairs n={n}: <50 {sum(1 for v in shares if v < 50) / n:.1%}  50-60 '
          f'{sum(1 for v in shares if 50 <= v < 60) / n:.1%}  60-65 {sum(1 for v in shares if 60 <= v < 65) / n:.1%}  '
          f'65-90 {sum(1 for v in shares if 65 <= v < 90) / n:.1%}  >=90 {sum(1 for v in shares if v >= 90) / n:.1%}')
    print('GA-like course scores by GA: ' + ' '.join(f'GA{g}:{sum(v) / len(v):.0f}' for g, v in sorted(ga.items())))
    avgs = sorted(o['avg'] for offs in sim.offerings_by_term.values() for o in offs if o.get('avg') is not None and len(o['roster']) >= 5)
    if avgs:
        q = lambda f: avgs[int(f * (len(avgs) - 1))]
        print(f'section averages: n={len(avgs)} min {avgs[0]:.1f} p10 {q(.1):.1f} median {q(.5):.1f} p90 {q(.9):.1f} max {avgs[-1]:.1f}')
    grades = defaultdict(int)
    for s in sim.students:
        for code, h in s.history.items():
            for _t, g, _p in h:
                key = 'lab' if code.endswith('L') else COURSE_META[code][4]
                grades[(key, g)] += 1
    gp = {'A': 4, 'B+': 3.5, 'B': 3, 'C+': 2.5, 'C': 2, 'F': 0}
    cg = []
    for st in sim.students:
        if st.intake != 0 or st.dropped_after is not None:
            continue
        pts = crs = 0
        for code, h in st.history.items():
            g = h[-1][1]
            if g == 'W':
                continue
            pts += gp[g] * COURSE_META[code][1]
            crs += COURSE_META[code][1]
        cg.append(pts / crs)
    cg.sort()
    print(f'SP23 CGPA n={len(cg)} min {cg[0]:.2f} median {cg[len(cg)//2]:.2f} top3 {[round(x, 2) for x in cg[-3:]]}')
    print('teachers', len(sim.teachers), dict(sorted(defaultdict(int, {d: sum(1 for x in sim.teachers if x.designation == d) for d in LOADS}).items())))
    drops = sum(1 for st in sim.students if st.dropped_after is not None)
    print('students', len(sim.students), 'dropouts', drops, 'W', sum(1 for o in sum(sim.offerings_by_term.values(), []) for v in o['status'].values() if v == 'withdrawn'),
          'absent', sum(1 for o in sum(sim.offerings_by_term.values(), []) for v in o['status'].values() if v == 'absent'),
          'enrolments', sum(len(o['roster']) for o in sum(sim.offerings_by_term.values(), [])))
    rep = [sum(1 for _s, a in o['roster'] if a > 1) for o in sum(sim.offerings_by_term.values(), [])]
    print('repeaters per section: max', max(rep), 'share with >4', sum(1 for r in rep if r > 4) / len(rep))
    for key in ('theory', 'normal', 'hard', 'easy', 'lab'):
        if key == 'theory':
            for g in ['A', 'B+', 'B', 'C+', 'C', 'F', 'W']:
                grades[('theory', g)] = sum(grades[(k, g)] for k in ('normal', 'hard', 'easy'))
        tot = sum(v for (k, _g), v in grades.items() if k == key)
        print(key, tot, ' '.join(f"{g}:{grades[(key, g)] / tot * 100:.1f}" for g in ['A', 'B+', 'B', 'C+', 'C', 'F', 'W']))


if __name__ == '__main__':
    main()

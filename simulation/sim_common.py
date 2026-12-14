"""
Shared helpers for build_simulation.py and verify_simulation.py: Django setup,
the term calendar, curriculum lookups and small utilities.
"""
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BACKEND = os.path.dirname(HERE)
for p in (HERE, BACKEND):
    if p not in sys.path:
        sys.path.insert(0, p)

UTC = dt.timezone.utc
PKT = dt.timezone(dt.timedelta(hours=5))
TODAY = dt.date(2026, 12, 13)
# Nothing the simulation writes is later than this moment (13 Dec 2026, 10:00 PKT).
LATEST = dt.datetime(2026, 12, 13, 10, 0, tzinfo=PKT)

TERMS = [('Spring', 2023), ('Fall', 2023), ('Spring', 2024), ('Fall', 2024),
         ('Spring', 2025), ('Fall', 2025), ('Spring', 2026), ('Fall', 2026)]
SEMESTER_LABELS = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th']
PROGRAM_CODES = ['BSCS', 'BSAI', 'BSSE']


def setup_django(db_path=None):
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'obe.settings')
    from django.conf import settings
    if db_path:
        settings.DATABASES['default']['NAME'] = db_path
    import django
    django.setup()


def term_label(t):
    season, year = TERMS[t]
    return f'{season}-{year}'


def term_code(t):
    season, year = TERMS[t]
    return f"{'SP' if season == 'Spring' else 'FA'}{year % 100:02d}"


def d(y, m, day):
    return dt.date(y, m, day)


def calendar(t):
    """Key dates of term t (dates, not datetimes)."""
    season, y = TERMS[t]
    if season == 'Spring':
        return {
            'intake': (d(y, 1, 10), d(y, 1, 25)),
            'assign': (d(y, 1, 26), d(y, 1, 31)),
            'classes': (d(y, 2, 1), d(y, 5, 22)),
            'mid': (d(y, 3, 23), d(y, 3, 27)),
            'finals': (d(y, 5, 25), d(y, 6, 5)),
            'submit': (d(y, 6, 6), d(y, 6, 14)),
            'finalize': (d(y, 6, 15), d(y, 6, 25)),
            'term_start': d(y, 2, 1),
        }
    return {
        'intake': (d(y, 8, 10), d(y, 8, 25)),
        'assign': (d(y, 8, 26), d(y, 8, 31)),
        'classes': (d(y, 9, 1), d(y, 11, 27)),
        'mid': (d(y, 10, 12), d(y, 10, 16)),
        'finals': (d(y, 11, 30), d(y, 12, 10)),
        'submit': (d(y, 12, 11), d(y, 12, 20)),
        'finalize': (d(y, 12, 21), d(y, 12, 31)),
        'term_start': d(y, 9, 1),
    }


def at(day, hour, minute=0, second=0, micro=0):
    """Aware datetime for a Pakistan wall-clock time on a date."""
    return dt.datetime(day.year, day.month, day.day, hour, minute, second, micro, tzinfo=PKT)


def rand_dt(rng, day0, day1, h0=9, h1=17):
    """Random office-hours moment between two dates (inclusive), Pakistan time."""
    span = (day1 - day0).days
    day = day0 + dt.timedelta(days=rng.randint(0, max(span, 0)))
    return at(day, rng.randint(h0, h1 - 1), rng.randint(0, 59), rng.randint(0, 59), rng.randint(0, 999) * 1000)


def plan_index(plans):
    """{program: {code: semester number}} and {program: [(slot, opt1, opt2, sem)]}."""
    sem_of, slots = {}, {}
    for prog, sems in plans.items():
        sem_of[prog], slots[prog] = {}, []
        for i, sem in enumerate(sems, start=1):
            for entry in sem:
                if isinstance(entry, tuple):
                    slot, a, b = entry
                    slots[prog].append((slot, a, b, i))
                    sem_of[prog][a] = i
                    sem_of[prog][b] = i
                else:
                    sem_of[prog][entry] = i
    return sem_of, slots


def unit_weightages(n):
    return {1: [100.0], 2: [50.0, 50.0], 3: [33.3, 33.3, 33.4], 4: [25.0] * 4,
            6: [16.7, 16.7, 16.7, 16.7, 16.6, 16.6]}[n]


def sheet_total(units, qmarks):
    """
    Course total for complete question marks: per weighted category,
    obtained / maximum * percentage. Used only to cross-check that the app's
    _sheet_course_total sees the same numbers (and to pick near-pass students
    a generous teacher lifts); grades always come from the app.
    """
    by_cat = {}
    for u in units:
        got = sum(qmarks.get(q['qid'], 0.0) for q in u['questions'])
        mx = sum(q['marks'] for q in u['questions'])
        g, m, pct = by_cat.get(u['cat'], (0.0, 0.0, u['pct']))
        by_cat[u['cat']] = (g + got, m + mx, pct)
    return sum(g / m * pct for g, m, pct in by_cat.values() if m > 0)

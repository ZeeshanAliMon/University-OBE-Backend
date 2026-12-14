"""
Survey responses as QA gets them: Microsoft Forms "Open results in Excel" files
for the internship feedback (supervisors, summer 2026) and the graduating exit
survey (SP23, December 2026), written to simulation/surveys/. With --upload they
are sent through the app's own upload endpoint as qa@test.com, the same request
the Surveys > Upload Responses page makes, so they show under Uploaded Responses.

    python simulation/make_surveys.py            # write the two .xlsx files
    python simulation/make_surveys.py --upload   # ... and upload them (backend running on :8000)

Ratings follow each student's results (better students rate and are rated higher),
and investigation and life-long learning rate lowest, as in real returns.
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
            rec[text] = rating(rng, z_of(row), INTERNSHIP_ADJ[no] + lean, 0.9)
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
            rec[text] = rating(rng, 0.5 * z_of(row), EXIT_ADJ[no] + mood - 0.1, 0.9)
        rec['Suggestions for improvement'] = rng.choice(EXIT_COMMENTS)
        rows.append(rec)
    return rows


def write_xlsx(path, rows):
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
}


def read_xlsx(path):
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True).active
    it = ws.iter_rows(values_only=True)
    headers = [str(h) for h in next(it)]
    return [dict(zip(headers, r)) for r in it]


def upload(form, path, questions, year):
    rows = read_xlsx(path)
    payload_rows = []
    for r in rows:
        out = {k: ('' if r.get(col) is None else str(r.get(col))) for k, col in DETAIL[form].items()}
        out['ratings'] = {str(no): r[text] for no, text in enumerate(questions, 1)}
        payload_rows.append(out)
    login = post('/auth/login/', {'email': 'qa@test.com', 'password': 'zeeshan123'})
    body = {'formType': form, 'year': year, 'fileName': os.path.basename(path), 'rows': payload_rows, 'dryRun': False}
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
    ap.add_argument('--db')
    args = ap.parse_args()
    sc.setup_django(args.db)
    from core.surveys import SURVEY_FORMS
    from core.models import Student
    info = students_by_term()
    emails = dict(Student.objects.values_list('reg_no', 'user__email'))
    for reg, row in info.items():
        row['email'] = emails.get(reg, 'anonymous')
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
    if args.upload:
        for f in files:
            upload(*f)


if __name__ == '__main__':
    main()

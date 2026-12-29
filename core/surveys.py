"""
The four NCEAC surveys (OBE Framework for NCEAC, 2-07-2024, pages 30-37) and the
calculations on their responses. The forms themselves run in Microsoft Forms; QA
uploads the downloaded responses.

Survey KPI: answers are not averaged. For each question, at least 50% of the
responses must score 3 or above on the 1-5 scale.
"""
import re

from .models import SurveyMapping, SurveyQuestionText, SurveyResponse, SurveyUpload

RATING_PASS = 3
SURVEY_KPI = 50.0
RATING_WORDS = {'excellent': 5, 'very good': 4, 'good': 3, 'average': 2, 'fail': 1}


SURVEY_FORMS = {
    'internship': {
        'title': 'Internship Feedback', 'usedFor': 'GA',
        'questions': [
            'Possess and apply relevant knowledge and skill',
            'Analytical approach towards solving a problem',
            'Ability to design/develop solutions for different problems',
            'Ability to investigate design process',
            'Has the potential to use modern tools',
            'Ability to work as a team member',
            'Interpersonal and communication skills',
            'Possess knowledge to assess societal, health, safety, legal and cultural issues and aware of responsibilities relevant to professional computing practice',
            'Punctuality and discipline',
            'Demonstrate lifelong learning through consistent commitment for continuous improvement',
        ],
    },
    'exit': {
        'title': 'Graduating (Exit) Survey', 'usedFor': 'GA',
        'questions': [
            'The program provides adequate Computing knowledge',
            'The program provides sufficient problem analysis skills',
            'The program helps design and develop solutions to technical problems',
            'The program helps perform investigation of a technical problem',
            'The program provides adequate skills to use modern tools',
            'The program gives an opportunity to work as an individual or in team',
            'The program enhances the skills of oral and written communication',
            'The program teaches professional responsibilities and to work for society',
            'The program teaches ethical responsibilities',
            'The program opens a way for lifelong learning',
        ],
    },
    'alumni': {
        'title': 'Alumni Survey', 'usedFor': 'PO',
        'questions': [
            'Computing knowledge',
            'Problem formulation and solving skills',
            'Collecting and analyzing appropriate data',
            'Ability to design a system/component/process/program/module',
            'Appreciation of ethical values and difference of opinion',
            'Taking part in activities to build better society',
            'Desire of improving personal skills/personality',
            'Ability to work in teams and listen to others',
            'Ability to work in challenging environments',
            'Able to think independently and make decisions',
            'Ability to meet deadlines/manage time',
            'Communication and presentation skills',
            'Technical report writing skills',
        ],
        'defaultPOs': {1: 'PO1', 2: 'PO1', 3: 'PO2', 4: 'PO2', 5: 'PO4', 6: 'PO4', 7: 'PO3',
                       8: 'PO4', 9: 'PO3', 10: 'PO2', 11: 'PO3', 12: 'PO4', 13: 'PO4'},
    },
    'employer': {
        'title': 'Employer Survey', 'usedFor': 'PO',
        'questions': [
            'Able to demonstrate professional knowledge concerning his/her area of specialization',
            'Able to investigate, analyze and design solutions for complex computing problems',
            'Tends to learn and adopt to the latest technology',
            'Is self-motivated, committed and punctual',
            'Able to demonstrate/uphold professional ethics while exercising his/her profession',
            'Demonstrates responsible behavior towards the environment and society',
            'Appreciates the difference of opinion and ethical values of others',
            'Able to work in a team and cooperate with others',
            'Possesses necessary communication skills',
            'Able to meet deadlines and manage time constraints',
            'Capable to think independently and can work in challenging environments',
        ],
        'defaultPOs': {1: 'PO1', 2: 'PO2', 3: 'PO2', 4: 'PO3', 5: 'PO4', 6: 'PO3', 7: 'PO4',
                       8: 'PO4', 9: 'PO4', 10: 'PO3', 11: 'PO2'},
    },
}
GA_FORMS = ('internship', 'exit')
PO_FORMS = ('alumni', 'employer')


SEASONS = {'FALL': 'FA', 'SPRING': 'SP', 'SUMMER': 'SU'}


def batch_code(value):
    """
    'SP23' from a batch or reg number in any layout: 'CS-SP-23', '052-SP23-22144',
    'Fall 22', 'Fall 2022'. '' when it has no season, as in a bare '2022'.
    """
    m = re.search(r'(FALL|SPRING|SUMMER|FA|SP|SU|SM|WI)[-\s]?(\d{2,4})(?!\d)', str(value or '').upper())
    if not m:
        return ''
    return f'{SEASONS.get(m.group(1), m.group(1))}{int(m.group(2)) % 100:02d}'


def batch_sort_key(code):
    """Batches in the order they were admitted: SP22, FA22, SP23."""
    m = re.match(r'([A-Z]{2})(\d{2})$', code or '')
    return (int(m.group(2)), {'SP': 0, 'SU': 1, 'FA': 2}.get(m.group(1), 3)) if m else (99, 9)


def batch_graduation_year(code):
    """The year a batch finishes its 8 semesters: FA22 in 2026 (Spring), SP23 in 2026 (Fall)."""
    m = re.match(r'(FA|SP)(\d{2})$', code or '')
    if not m:
        return None
    return 2000 + int(m.group(2)) + (4 if m.group(1) == 'FA' else 3)


EMPLOYMENT_STATUSES = ['Employed', 'Freelancer', 'Entrepreneur', 'Unemployed']


def employment_status(value):
    """Employed, Freelancer, Entrepreneur or Unemployed from a form's answer; other answers as written."""
    text = re.sub(r'\s+', ' ', str(value or '')).strip()
    plain = text.lower()
    if not plain:
        return ''
    if 'unemploy' in plain or 'not employed' in plain or 'jobless' in plain or 'looking for' in plain:
        return 'Unemployed'
    if 'freelanc' in plain:
        return 'Freelancer'
    if 'entrepreneur' in plain or 'own business' in plain or 'business owner' in plain or 'self employ' in plain or 'self-employ' in plain:
        return 'Entrepreneur'
    if 'employ' in plain or 'job' in plain:
        return 'Employed'
    return text[:40]


NOT_COMMENTS = {'no comment', 'no comments', 'none', 'nil', 'na', 'n a', 'nothing', 'no', 'nope', 'ok', 'okay'}


def meaningful_comment(text):
    """False for '.', '-', 'No comment' and the like, which forms are full of."""
    plain = re.sub(r'[^a-z ]+', ' ', str(text or '').lower()).strip()
    plain = re.sub(r'\s+', ' ', plain)
    return len(plain.replace(' ', '')) > 3 and plain not in NOT_COMMENTS


def rating_stats(responses, question_count):
    """
    Each question's average rating (1-5) and share rated 3 or above, the way the
    university reports them: a KPI is Achieved when the majority rate it 3 or above.
    """
    rows = []
    for no in range(1, question_count + 1):
        ratings = [r.ratings[str(no)] for r in responses if str(no) in (r.ratings or {})]
        ok = sum(1 for v in ratings if v >= RATING_PASS)
        percent = _pct(ok, len(ratings))
        rows.append({
            'no': no, 'responses': len(ratings),
            'average': round(sum(ratings) / len(ratings), 2) if ratings else None,
            'percent': percent, 'achieved': percent is not None and percent >= SURVEY_KPI,
        })
    averages = [r['average'] for r in rows if r['average'] is not None]
    return {
        'responses': len(responses),
        'overallAverage': round(sum(averages) / len(averages), 2) if averages else None,
        'kpis': rows,
    }


def parse_year(value):
    """2026 from 2026, '2026', 'Summer 2026' or 'Fall-2025'. None if there is no year."""
    m = re.search(r'(?<!\d)(20\d{2})(?!\d)', str(value if value is not None else ''))
    return int(m.group(1)) if m else None


def parse_rating(value):
    """1-5 from 5, '5', '5 = Excellent' or 'Excellent'. None if blank. Raises ValueError if neither."""
    text = str(value if value is not None else '').strip().lower()
    if not text:
        return None
    m = re.match(r'^([1-5])(\.0+)?(\b|$)', text)
    if m:
        return int(m.group(1))
    if text in RATING_WORDS:
        return RATING_WORDS[text]
    raise ValueError(f'"{value}" is not a rating from 1 to 5')


def _ga_number(ga_id):
    numbers = re.findall(r'\d+', ga_id or '')
    return int(numbers[-1]) if numbers else None


def form_questions(department, form_type):
    """The form's question texts in order: QA's wording over the framework's."""
    questions = list(SURVEY_FORMS[form_type]['questions'])
    for row in SurveyQuestionText.objects.filter(department=department, form_type=form_type):
        if row.question_no <= len(questions):
            questions[row.question_no - 1] = row.text
    return questions


def current_mapping(program, form_type):
    """
    {question no: target}, a GA id or a PO code. QA chooses each question's GA, so
    a GA question starts unmapped; a PO question starts at the framework's default.
    """
    form = SURVEY_FORMS[form_type]
    if form['usedFor'] == 'GA':
        mapping = {n: '' for n in range(1, len(form['questions']) + 1)}
    else:
        mapping = dict(form['defaultPOs'])
    for row in SurveyMapping.objects.filter(program=program, form_type=form_type):
        mapping[row.question_no] = row.target
    return mapping


def department_targets(programs, form_type):
    """{question no: 'GA7'} over a department's programs; 'GA2, GA7' where they map it differently."""
    uses_ga = SURVEY_FORMS[form_type]['usedFor'] == 'GA'
    labels = {}
    for program in programs:
        for no, target in current_mapping(program, form_type).items():
            label = f'GA{_ga_number(target)}' if uses_ga and target else target
            if label and label not in labels.setdefault(no, []):
                labels[no].append(label)
    return {no: ', '.join(sorted(found, key=lambda t: _ga_number(t) or 0)) for no, found in labels.items() if found}


def _pct(ok, n):
    return round(ok / n * 100, 2) if n else None


def question_results(program, form_type, year=None, batches=None, graduation_year=None, graduation_years=None):
    """
    One row per (question, target), pooled over the form's uploads. Each upload
    counts under the mapping saved with it, so changing a mapping leaves past
    results as they were. graduation_years limits it to graduates of those years.
    """
    responses = SurveyResponse.objects.filter(program=program, upload__form_type=form_type).select_related('upload')
    if year:
        responses = responses.filter(year=year)
    if graduation_year:
        responses = responses.filter(graduation_year=graduation_year)
    if graduation_years is not None:
        responses = responses.filter(graduation_year__in=graduation_years)
    if batches is not None:
        responses = responses.filter(batch__in=batches)

    fallback = current_mapping(program, form_type)
    rows = {}
    response_count = 0
    for response in responses:
        response_count += 1
        snapshot = (response.upload.mapping_snapshot or {}).get(program.code.upper(), {})
        for key, rating in (response.ratings or {}).items():
            no = int(key)
            target = snapshot.get(str(no), fallback.get(no, ''))
            row = rows.setdefault((no, target), {'questionNo': no, 'target': target, 'counts': {str(r): 0 for r in range(1, 6)}})
            row['counts'][str(rating)] += 1

    questions = form_questions(program.department, form_type)
    out = []
    for (no, target) in sorted(rows):
        row = rows[(no, target)]
        n = sum(row['counts'].values())
        ok = sum(v for r, v in row['counts'].items() if int(r) >= RATING_PASS)
        percent = _pct(ok, n)
        out.append({**row, 'text': questions[no - 1] if no <= len(questions) else '',
                    'responses': n, 'scoredThreeOrAbove': ok, 'percent': percent,
                    'kpiMet': percent is not None and percent >= SURVEY_KPI})
    return out, response_count


def target_results(program, form_type, **filters):
    """{target: {percent, questions, responses}}: the average of its questions' percentages."""
    rows, response_count = question_results(program, form_type, **filters)
    out = {}
    for row in rows:
        if row['target']:
            out.setdefault(row['target'], []).append(row)
    return ({
        target: {'percent': round(sum(r['percent'] for r in rs) / len(rs), 2), 'questions': rs,
                 'responses': max(r['responses'] for r in rs)}
        for target, rs in out.items()
    }, response_count)


def indirect_ga(program, batches=None, year=None, forms=GA_FORMS):
    """
    {ga_id: {internship, exit, indirect}}: the percentage scoring 3 or above on
    each form, and their average. The two forms count equally; with responses on
    only one form, that form alone is the indirect figure. forms limits it to some.
    """
    results = {f: target_results(program, f, batches=batches, year=year) for f in forms}
    counts = {f: results[f][1] for f in forms}
    out = {}
    for f in forms:
        for ga_id, r in results[f][0].items():
            out.setdefault(ga_id, {})[f] = r
    for row in out.values():
        values = [row[f]['percent'] for f in forms if f in row]
        row['indirect'] = round(sum(values) / len(values), 2)
    return out, counts


def indirect_po(program, graduation_year=None, graduation_years=None):
    """
    {po_code: {percent, alumni, employer, questions}} over the alumni and employer
    questions mapped to the PO: percent is the average of all its questions'
    percentages, alumni and employer the average of each survey's alone (None
    when that survey has no question or response for it).
    """
    out = {}
    counts = {}
    for f in PO_FORMS:
        results, counts[f] = target_results(program, f, graduation_year=graduation_year, graduation_years=graduation_years)
        for po, r in results.items():
            row = out.setdefault(po, {'questions': []})
            row['questions'] += [{**q, 'formType': f} for q in r['questions']]
    for row in out.values():
        row['percent'] = round(sum(q['percent'] for q in row['questions']) / len(row['questions']), 2)
        for f in PO_FORMS:
            own = [q['percent'] for q in row['questions'] if q['formType'] == f]
            row[f] = round(sum(own) / len(own), 2) if own else None
    return out, counts


def graduation_years(program):
    return sorted(set(SurveyResponse.objects.filter(
        program=program, upload__form_type__in=PO_FORMS, graduation_year__isnull=False,
    ).values_list('graduation_year', flat=True)))

"""
Tiny parser for the course outline files.

Every outline file calls course(...) once per course code. The text blocks are
line based so the outlines stay readable:

  clos   "GA | outcome text [C3 – Apply]"          one line per CLO, in teaching order
  weeks  theory: "CLO | topic"                     one line per week
         lab:    "CLO | experiment :: task :: task" one line per lab session
  bp     "A1:1 A2:2 A3:3,4 Q1:1 ... M1:1,2 F1:1,2,3,4"   unit -> CLOs it assesses
  bank   "1S question text"                        CLO digit + size (S/M/L): written questions
                                                   for assignments, quizzes, mid and final
  exam   same format as bank: lab mid/final exam tasks
  proj, oel, pres, part, viva   "CLO | criterion or question"
  fyp    {unit key: "CLO | rubric criterion" block}   FYP evaluation rubrics

Unit keys: A Assignments, Q Quizzes, CPt Class Participation, CP Class Project,
PR Presentation, PBL Problem Based Learning, OA Other Activities, M Mid Term,
F Final, LP Lab Performance, LR Lab Reports, V Viva, OEL Open Ended Lab, P Project.
"""
import re

COURSES = {}

CAT_NAMES = {
    'A': 'Assignments', 'Q': 'Quizzes', 'CPt': 'Class Participation',
    'CP': 'Class Project', 'PR': 'Presentation', 'PBL': 'Problem Based Learning',
    'OA': 'Other Activities', 'M': 'Mid Term', 'F': 'Final',
    'LP': 'Lab Performance', 'LR': 'Lab Reports', 'V': 'Viva',
    'OEL': 'Open Ended Lab', 'P': 'Project',
}

BLOOM_RE = re.compile(r'\[(C[1-6]|P[1-7]|A[1-5]) – ([A-Z][A-Za-z ]+)\]$')
BLOOM_NAMES = {
    'C1': 'Remember', 'C2': 'Understand', 'C3': 'Apply', 'C4': 'Analyze',
    'C5': 'Evaluate', 'C6': 'Create',
    'P1': 'Perception', 'P2': 'Set', 'P3': 'Guided Response', 'P4': 'Mechanism',
    'P5': 'Complex Overt Response', 'P6': 'Adaptation', 'P7': 'Origination',
    'A1': 'Receive', 'A2': 'Respond', 'A3': 'Value', 'A4': 'Organize', 'A5': 'Characterize',
}
SIZES = {'S': 1.0, 'M': 1.5, 'L': 2.2}


def _lines(block):
    return [ln.strip() for ln in (block or '').strip().splitlines() if ln.strip() and not ln.strip().startswith('#')]


def _clo_pool(code, name, block, n_clos):
    out = []
    for ln in _lines(block):
        clo, _, text = ln.partition('|')
        clo, text = int(clo.strip()), text.strip()
        assert 1 <= clo <= n_clos, f'{code} {name}: CLO {clo} out of range: {ln}'
        assert text and len(text) <= 190, f'{code} {name}: bad length ({len(text)}): {text}'
        out.append((clo, text))
    return out


def _written(code, name, block, n_clos):
    out = []
    for ln in _lines(block):
        m = re.match(r'^(\d)([SML])\s+(.+)$', ln)
        assert m, f'{code} {name}: bad line: {ln}'
        clo, size, text = int(m.group(1)), m.group(2), m.group(3).strip()
        assert 1 <= clo <= n_clos, f'{code} {name}: CLO {clo} out of range: {ln}'
        assert len(text) <= 190, f'{code} {name}: too long ({len(text)}): {text}'
        out.append((clo, size, text))
    return out


def course(code, clos, weeks, bp, bank='', exam='', proj='', oel='', pres='', part='', viva='', fyp=None):
    assert code not in COURSES, f'duplicate outline {code}'
    is_lab = code.endswith('L')

    clo_rows = []
    for ln in _lines(clos):
        ga, _, text = ln.partition('|')
        ga, text = int(ga.strip()), text.strip()
        m = BLOOM_RE.search(text)
        assert m, f'{code}: CLO without a Bloom tag: {text}'
        assert BLOOM_NAMES[m.group(1)] == m.group(2).strip(), f'{code}: wrong Bloom name: {text}'
        assert 1 <= ga <= 10
        clo_rows.append({'ga': ga, 'text': text, 'bloom': m.group(1)})
    n = len(clo_rows)
    assert (2 <= n <= 3) if is_lab else (3 <= n <= 5), f'{code}: {n} CLOs'

    week_rows = []
    for ln in _lines(weeks):
        clo, _, rest = ln.partition('|')
        clo = int(clo.strip())
        assert 1 <= clo <= n, f'{code}: week CLO {clo}'
        parts = [p.strip() for p in rest.split('::')]
        week_rows.append({'clo': clo, 'topic': parts[0], 'tasks': parts[1:]})
        if is_lab:
            assert len(parts) >= 3, f'{code}: lab session needs 2+ tasks: {ln}'
            for t in parts[1:]:
                assert len(t) <= 180, f'{code}: task too long: {t}'
    assert 14 <= len(week_rows) <= 16, f'{code}: {len(week_rows)} weeks'
    # Teaching order: CLO numbers never go backwards through the weeks.
    seq = [w['clo'] for w in week_rows]
    assert seq == sorted(seq), f'{code}: weekly outline is not in CLO order: {seq}'
    assert set(seq) == set(range(1, n + 1)), f'{code}: some CLO is never taught'

    blueprint = {}
    for tok in bp.split():
        key, _, cl = tok.partition(':')
        m = re.match(r'^([A-Za-z]+)(\d)$', key)
        assert m and m.group(1) in CAT_NAMES, f'{code}: bad blueprint key {key}'
        cl_list = sorted({int(x) for x in cl.split(',')})
        assert all(1 <= c <= n for c in cl_list), f'{code}: blueprint {tok}'
        blueprint[(m.group(1), int(m.group(2)))] = cl_list

    COURSES[code] = {
        'code': code,
        'is_lab': is_lab,
        'clos': clo_rows,
        'weeks': week_rows,
        'bp': blueprint,
        'bank': _written(code, 'bank', bank, n),
        'exam': _written(code, 'exam', exam, n),
        'proj': _clo_pool(code, 'proj', proj, n),
        'oel': _clo_pool(code, 'oel', oel, n),
        'pres': _clo_pool(code, 'pres', pres, n),
        'part': _clo_pool(code, 'part', part, n),
        'viva': _clo_pool(code, 'viva', viva, n),
        'fyp': {k: _clo_pool(code, 'fyp ' + k, v, n) for k, v in (fyp or {}).items()},
    }

"""
Builds one offering's assessment papers from a course outline.

build_paper(outline, template_key, rng, previous=None) returns a list of units:
  {'key', 'no', 'cat', 'pct', 'units', 'total', 'clos', 'questions': [q, ...]}
with q = {'name', 'marks', 'clo', 'size'}.

Rules applied (see README, section "Assessment rules"):
  * every question maps to exactly one CLO taken from the unit's blueprint, and
    the unit's questions cover all of the unit's CLOs;
  * marks are integers or halves and add up exactly to the unit total;
  * the Final covers every CLO, and CLOs first taught after the mid term get
    more marks per CLO on average than CLOs taught before it;
  * every CLO is assessed by at least 3 questions in at least 2 categories;
  * no question text is used twice in one offering;
  * the Mid Term and Final differ from the previous term's offering.
"""
from content._dsl import CAT_NAMES, SIZES
from content.curriculum import TEMPLATES, QUESTION_COUNTS, FYP_COUNTS, FYP2_COUNTS

WRITTEN_KEYS = {'A', 'Q', 'M', 'F'}
SIZE_PREF = {
    'Q': {'S': 6, 'M': 2, 'L': 0.2},
    'A': {'S': 1.5, 'M': 4, 'L': 2.5},
    'M': {'S': 1, 'M': 4, 'L': 3},
    'F': {'S': 0.6, 'M': 3, 'L': 4},
}


class PaperError(Exception):
    pass


def mid_week(n_weeks):
    """Last outline week taught before the mid-term exam."""
    return int(n_weeks * 0.47)


def clo_first_weeks(outline):
    first = {}
    for i, w in enumerate(outline['weeks'], start=1):
        first.setdefault(w['clo'], i)
    return first


def pre_mid_clos(outline):
    mw = mid_week(len(outline['weeks']))
    return {c for c, w in clo_first_weeks(outline).items() if w <= mw}


def pool_for(outline, template_key, key):
    """(pool name, list of candidates). Candidates are dicts with clo/size/text."""
    if template_key in ('F1', 'F2'):
        return 'fyp:' + key, [{'clo': c, 'size': 'M', 'text': t} for c, t in outline['fyp'][key]]
    if outline['is_lab']:
        if key in ('M', 'F'):
            return 'exam', [{'clo': c, 'size': s, 'text': t} for c, s, t in outline['exam']]
        if key == 'LP':
            out = []
            for i, w in enumerate(outline['weeks']):
                for t in w['tasks']:
                    out.append({'clo': w['clo'], 'size': 'M', 'text': t, 'week': i})
            return 'tasks', out
        if key == 'LR':
            return 'reports', [{'clo': w['clo'], 'size': 'M', 'text': w['topic'], 'week': i}
                               for i, w in enumerate(outline['weeks'])]
        name = {'P': 'proj', 'OEL': 'oel', 'V': 'viva'}[key]
        return name, [{'clo': c, 'size': 'M', 'text': t} for c, t in outline[name]]
    if key in WRITTEN_KEYS:
        return 'bank', [{'clo': c, 'size': s, 'text': t} for c, s, t in outline['bank']]
    name = {'CP': 'proj', 'PBL': 'proj', 'PR': 'pres', 'CPt': 'part'}[key]
    return name, [{'clo': c, 'size': 'M', 'text': t} for c, t in outline[name]]


def count_range(template_key, key):
    if template_key == 'F1':
        return FYP_COUNTS[key]
    if template_key == 'F2':
        return FYP2_COUNTS.get(key) or FYP_COUNTS[key]
    return QUESTION_COUNTS[key]


def split_marks(weights, total, rng, allow_half=True):
    """Integers (sometimes halves) proportional to weights, summing exactly to total."""
    step = 0.5 if (allow_half and rng.random() < 0.18) else 1.0
    units = int(round(total / step))
    raw = [w / sum(weights) * units for w in weights]
    out = [max(1, int(r)) for r in raw]
    while sum(out) < units:
        i = max(range(len(out)), key=lambda k: raw[k] - out[k])
        out[i] += 1
    while sum(out) > units:
        i = max(range(len(out)), key=lambda k: (out[k] - raw[k], out[k]))
        if out[i] <= 1:
            i = max(range(len(out)), key=lambda k: out[k])
        out[i] -= 1
    return [o * step for o in out]


def _weighted_pick(rng, items, weight):
    tot = sum(weight(x) for x in items)
    r = rng.random() * tot
    for x in items:
        r -= weight(x)
        if r <= 0:
            return x
    return items[-1]


def build_paper(outline, template_key, rng, previous=None, attempts=40):
    """previous: {(key, no): set of names} of the same course+program last term."""
    last_err = None
    for _ in range(attempts):
        try:
            units = _build_once(outline, template_key, rng)
        except PaperError as e:
            last_err = e
            continue
        if previous:
            same = [u for u in units if u['key'] in ('M', 'F')
                    and {q['name'] for q in u['questions']} == previous.get((u['key'], u['no']))]
            if same:
                last_err = PaperError('identical exam to previous term')
                continue
        return units
    raise PaperError(f"{outline['code']}: {last_err}")


def _build_once(outline, template_key, rng):
    pre = pre_mid_clos(outline)
    all_clos = set(range(1, len(outline['clos']) + 1))
    post = all_clos - pre
    n_weeks = len(outline['weeks'])

    # Unit list in template order.
    units = []
    for key, pct, n_units, total in TEMPLATES[template_key]:
        for no in range(1, n_units + 1):
            clos = outline['bp'].get((key, no))
            if not clos:
                raise PaperError(f'no blueprint for {key}{no}')
            lo, hi = count_range(template_key, key)
            if len(clos) > hi and key != 'LR':
                raise PaperError(f'{key}{no}: {len(clos)} CLOs but at most {hi} questions')
            n = rng.randint(max(lo, len(clos)), hi) if key != 'LR' else rng.randint(lo, hi)
            units.append({'key': key, 'no': no, 'cat': CAT_NAMES[key], 'pct': pct, 'units': n_units,
                          'total': total, 'clos': clos, 'n': n, 'hi': hi, 'questions': []})

    # Make sure every CLO can reach 3 questions in 2+ categories.
    for c in sorted(all_clos):
        cats = {u['key'] for u in units if c in u['clos']}
        if len(cats) < 2:
            raise PaperError(f'CLO-{c} assessed in only {cats}')
        for _ in range(10):
            slots = sum(1 for u in units if c in u['clos']) + sum(
                u['n'] - len(u['clos']) for u in units if c in u['clos'] and len(u['clos']) == 1)
            if slots >= 3:
                break
            room = [u for u in units if c in u['clos'] and u['n'] < u['hi']]
            if not room:
                break
            rng.choice(room)['n'] += 1

    used = set()
    pools = {}
    # Exams first (they need the long questions), then quizzes, assignments, the rest.
    order = sorted(units, key=lambda u: {'F': 0, 'M': 1, 'Q': 2, 'A': 3}.get(u['key'], 4))
    report_weeks_used = set()
    for u in order:
        pname, cands = pool_for(outline, template_key, u['key'])
        pools[pname] = cands
        if u['key'] == 'LR':
            _pick_report(u, cands, rng, n_weeks, report_weeks_used)
            continue
        per_clo = {c: 1 for c in u['clos']}
        extra = u['n'] - len(u['clos'])
        for _ in range(extra):
            if u['key'] == 'F' and post & set(u['clos']):
                choices = [c for c in u['clos'] if c in post] if rng.random() < 0.5 else u['clos']
            else:
                choices = u['clos']
            per_clo[rng.choice(choices)] += 1
        picked = []
        for c in u['clos']:
            for _ in range(per_clo[c]):
                avail = [x for x in cands if x['clo'] == c and x['text'] not in used]
                if u['key'] == 'LP':
                    lo_w = (u['no'] - 1) * n_weeks / u['units']
                    hi_w = u['no'] * n_weeks / u['units']
                    inwin = [x for x in avail if lo_w - 1 <= x['week'] < hi_w + 1]
                    avail = inwin or avail
                if not avail:
                    others = [x for x in cands if x['clo'] in u['clos'] and x['text'] not in used]
                    if picked and others and per_clo[c] > 1:
                        avail = others
                    else:
                        raise PaperError(f"{u['key']}{u['no']}: pool exhausted for CLO-{c}")
                pref = SIZE_PREF.get(u['key'])
                x = _weighted_pick(rng, avail, (lambda q: pref[q['size']]) if pref else (lambda q: 1.0))
                used.add(x['text'])
                picked.append(x)
        # Paper order: CLO order, as questions follow the syllabus.
        picked.sort(key=lambda x: (x['clo'], rng.random()))
        _assign_marks(u, picked, rng, post)

    _check_offering(units, all_clos, post)
    return units


def _pick_report(u, cands, rng, n_weeks, weeks_used):
    lo_w = (u['no'] - 1) * n_weeks / u['units']
    hi_w = u['no'] * n_weeks / u['units']
    avail = [x for x in cands if x['clo'] in u['clos'] and x['week'] not in weeks_used]
    inwin = [x for x in avail if lo_w - 1 <= x['week'] < hi_w + 1]
    if not avail:
        raise PaperError(f"LR{u['no']}: no experiment left")
    exp = rng.choice(inwin or avail)
    weeks_used.add(exp['week'])
    title = exp['text']
    if u['n'] == 1:
        names = [f"Lab Report {u['no']}: {title} — complete write-up with results and conclusion"]
    else:
        names = [f"Lab Report {u['no']}: {title} — aim, procedure and recorded observations",
                 f"Lab Report {u['no']}: {title} — results, analysis and conclusion"]
    picked = [{'clo': exp['clo'], 'size': 'M', 'text': n} for n in names]
    weights = [1.0] * len(picked) if len(picked) == 1 else [0.45, 0.55]
    marks = split_marks(weights, u['total'], rng)
    u['questions'] = [{'name': x['text'], 'marks': m, 'clo': x['clo'], 'size': x['size']}
                      for x, m in zip(picked, marks)]


def _assign_marks(u, picked, rng, post):
    key = u['key']
    numbered = key in WRITTEN_KEYS or key == 'V'
    weights = []
    for x in picked:
        w = SIZES[x['size']] * rng.uniform(0.85, 1.15)
        if key == 'F' and x['clo'] in post:
            w *= 1.35
        weights.append(w)
    marks = split_marks(weights, u['total'], rng)
    if key == 'F':
        marks = _favour_post_mid(picked, marks, post)
    qs = []
    for i, (x, m) in enumerate(zip(picked, marks), start=1):
        if numbered:
            name = f'Q{i}: {x["text"]}'
        elif key == 'LP':
            name = f'Task {i}: {x["text"]}'
        else:
            name = x['text']
        if len(name) > 200:
            raise PaperError(f'name too long: {name}')
        qs.append({'name': name, 'marks': m, 'clo': x['clo'], 'size': x['size']})
    u['questions'] = qs


def _favour_post_mid(picked, marks, post):
    """Move marks until post-mid CLOs average more marks per CLO than pre-mid ones."""
    clos = sorted({x['clo'] for x in picked})
    pre = [c for c in clos if c not in post]
    pst = [c for c in clos if c in post]
    if not pre or not pst:
        return marks
    marks = list(marks)
    for _ in range(200):
        per = {c: sum(m for x, m in zip(picked, marks) if x['clo'] == c) for c in clos}
        if sum(per[c] for c in pst) / len(pst) > sum(per[c] for c in pre) / len(pre):
            return marks
        donors = [i for i, x in enumerate(picked) if x['clo'] in pre and marks[i] > 2]
        takers = [i for i, x in enumerate(picked) if x['clo'] in pst]
        if not donors:
            break
        d = max(donors, key=lambda i: marks[i])
        t = min(takers, key=lambda i: marks[i])
        marks[d] -= 1
        marks[t] += 1
    raise PaperError('could not weight the final towards post-mid CLOs')


def _check_offering(units, all_clos, post):
    names = [q['name'] for u in units for q in u['questions']]
    if len(names) != len(set(names)):
        raise PaperError('duplicate question name')
    for u in units:
        if abs(sum(q['marks'] for q in u['questions']) - u['total']) > 1e-9:
            raise PaperError(f"{u['key']}{u['no']}: marks do not add up")
        if {q['clo'] for q in u['questions']} != set(u['clos']):
            raise PaperError(f"{u['key']}{u['no']}: CLO coverage {sorted({q['clo'] for q in u['questions']})} != {u['clos']}")
    for c in all_clos:
        qs = [(u['key'], q) for u in units for q in u['questions'] if q['clo'] == c]
        if len(qs) < 3 or len({k for k, _ in qs}) < 2:
            raise PaperError(f'CLO-{c}: {len(qs)} questions in {len({k for k, _ in qs})} categories')
    final = [u for u in units if u['key'] == 'F']
    if final and {q['clo'] for q in final[0]['questions']} != all_clos:
        raise PaperError('final does not cover every CLO')
    mid = [u for u in units if u['key'] == 'M']
    if mid and len({q['clo'] for q in mid[0]['questions']}) < 2:
        raise PaperError('mid covers fewer than 2 CLOs')

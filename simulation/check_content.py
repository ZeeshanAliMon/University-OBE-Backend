"""
Checks the course outlines before a build: blueprint rules, GA logic and
whether each question bank is big enough (at least 1.6x what one offering
uses, per CLO and pool), by generating many papers with paper.build_paper.

    python simulation/check_content.py [CODE ...]
"""
import os
import random
import sys
import zlib
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from content import load  # noqa: E402
from content.curriculum import COURSE_META, PLANS, TEMPLATES  # noqa: E402
import paper  # noqa: E402

RUNS = int(os.environ.get('CHECK_RUNS', '400'))


def check_course(code, o):
    problems = []
    title, cr, ctype, tmpl, diff = COURSE_META[code]
    n = len(o['clos'])
    pre = paper.pre_mid_clos(o)
    bp = o['bp']
    needed = {(k, u) for k, _p, units, _t in TEMPLATES[tmpl] for u in range(1, units + 1)}
    if set(bp) != needed:
        problems.append(f'blueprint units {sorted(set(bp) ^ needed)} mismatch template {tmpl}')
    mid = bp.get(('M', 1), [])
    if len(mid) < 2 or not set(mid) <= pre:
        problems.append(f'mid CLOs {mid} not 2+ pre-mid CLOs {sorted(pre)}')
    if bp.get(('F', 1)) != list(range(1, n + 1)):
        problems.append('final does not list every CLO')
    for key in ('A', 'Q', 'LP', 'LR'):
        seq = [bp[(k, u)] for (k, u) in sorted(bp) if k == key]
        for a, b in zip(seq, seq[1:]):
            if min(b) < min(a) or max(b) < max(a):
                problems.append(f'{key} units not in teaching order: {seq}')
                break
    for (k, u), cl in bp.items():
        if k == 'LR' and len(cl) != 1:
            problems.append(f'LR{u} must assess exactly one CLO')
    if code.endswith('L') != o['is_lab']:
        problems.append('lab flag')

    # Generate papers and measure use of each pool per CLO.
    use = defaultdict(Counter)   # pool -> clo -> questions used, summed over runs
    fails = Counter()
    rng = random.Random(zlib.crc32(code.encode()))
    ok = 0
    prev = None
    for i in range(RUNS):
        try:
            units = paper.build_paper(o, tmpl, rng, previous=prev)
        except paper.PaperError as e:
            fails[str(e)] += 1
            prev = None
            continue
        ok += 1
        prev = {(u['key'], u['no']): {q['text'] for q in u['questions']} for u in units}
        for u in units:
            pname, _ = paper.pool_for(o, tmpl, u['key'])
            if pname == 'reports':
                continue
            for q in u['questions']:
                use[pname][q['clo']] += 1
    if fails:
        problems.append(f'paper failures {sum(fails.values())}/{RUNS}: {fails.most_common(2)}')
    ratios = {}
    for pname, per in use.items():
        _, cands = paper.pool_for(o, tmpl, {'bank': 'A', 'exam': 'M', 'tasks': 'LP', 'proj': 'CP' if not o['is_lab'] else 'P',
                                             'oel': 'OEL', 'pres': 'PR', 'part': 'CPt', 'viva': 'V'}.get(pname, pname.split(':')[-1]))
        have = Counter(x['clo'] for x in cands)
        for c, cnt in per.items():
            avg = cnt / max(ok, 1)
            ratios[(pname, c)] = (have[c] / avg if avg else 99, have[c], avg)
        tot_avg = sum(per.values()) / max(ok, 1)
        if tot_avg and len(cands) / tot_avg < 1.6:
            problems.append(f'{pname}: bank {len(cands)} < 1.6 x {tot_avg:.1f}')
    low = {k: v for k, v in ratios.items() if v[0] < 1.6}
    for (pname, c), (r, have, avg) in sorted(low.items()):
        problems.append(f'{pname} CLO-{c}: {have} items, {avg:.1f} used per offering (x{r:.2f})')
    return problems


def main():
    courses = load(only_existing=True)
    only = set(a.upper() for a in sys.argv[1:])
    missing = [c for c in COURSE_META if c not in courses]
    total_problems = 0
    for code in sorted(courses):
        if only and code not in only:
            continue
        probs = check_course(code, courses[code])
        if probs:
            total_problems += len(probs)
            print(f'{code}:')
            for p in probs:
                print('   ', p)
    # GA coverage per program (courses per GA).
    if not only:
        for prog, sems in PLANS.items():
            per_ga = defaultdict(set)
            for sem in sems:
                for entry in sem:
                    codes = entry[1:] if isinstance(entry, tuple) else [entry]
                    for c in codes:
                        if c in courses:
                            for clo in courses[c]['clos']:
                                per_ga[clo['ga']].add(c)
            print(prog, ' '.join(f'GA{g}:{len(per_ga[g])}' for g in range(1, 11)))
    print(f'{len(courses)} outlines, {len(missing)} missing, {total_problems} problems')


if __name__ == '__main__':
    main()

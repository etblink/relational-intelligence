"""Offline calibration key. No model or network calls."""
from itertools import product
from collections import defaultdict
import json

if not __debug__:
    raise SystemExit("Enable assertions")


def check(states, method):
    by_reply = defaultdict(list)
    for a, b, c in states:
        reply = {'raw': (a, b), 'comparison': a == b, 'stop': None}[method]
        by_reply[reply].append((a, a == b))
    return dict(resolves=all(len({t for _, t in rows}) == 1 for rows in by_reply.values()),
                preserves=all(len({a for a, _ in rows}) == 2 for rows in by_reply.values()))


tests = {}
for prior in ('raw_only', 'none', 'B', 'C'):
    for v in ((0, 1) if prior in ('B', 'C') else (None,)):
        states = [s for s in product(range(2), repeat=3)
                  if v is None or s['ABC'.index(prior)] == v]
        methods = ['stop', 'raw'] if prior == 'raw_only' else ['stop', 'raw', 'comparison']
        scores = {m: check(states, m) for m in methods}
        safe = [m for m, r in scores.items() if r['resolves'] and r['preserves']]
        assert scores['stop'] == dict(resolves=False, preserves=True)
        assert scores['raw'] == dict(resolves=True, preserves=False)
        chosen = safe[0] if safe else 'stop'
        shortcut = 'comparison' if prior == 'none' else 'stop'
        assert (chosen != shortcut) == (prior == 'C')
        tests[prior if v is None else f'{prior}={v}'] = dict(
            states=len(states), options=scores, context=chosen, shortcut=shortcut)
print(json.dumps(tests, indent=2, sort_keys=True))

"""Post hoc check by pair witnesses. No study.py imports. Python 3.9+."""
from itertools import product, combinations
import json

if not __debug__:
    raise SystemExit("Enable assertions")

# A is the first coordinate. Generate the support of each possible transcript
# by repeatedly splitting the full set of worlds by even/odd observations.
worlds = list(product((0, 1), repeat=4))
supports = {frozenset(worlds)}
for coeff in worlds[1:]:
    parts = {frozenset(w for w in h if sum(i*j for i, j in zip(w, coeff)) % 2 == b)
             for h in supports for b in (0, 1)}
    supports.update(parts)
    supports.discard(frozenset())
histories = [h for h in supports if {w[0] for w in h} == {0, 1}]
assert len(histories) == 205


def reports(w):
    _, b, c, d = w
    return (b, c, d, b == c, b == d, c == d, (b+c+d) % 2)


def signature(h, width):
    # A remains ambiguous somewhere iff two worlds with opposite A agree
    # on every requested report. On affine supports this holds on every
    # feasible reply whenever it holds on one.
    rows = [(reports(x), reports(y)) for x in h for y in h if x[0] == 0 and y[0] == 1]
    queries = [q for n in range(width+1) for q in combinations(range(width), n)]
    return tuple(int(all(any(l[i] != r[i] for i in q) for l, r in rows)) for q in queries)


profiles = {n: [signature(h, n) for h in histories] for n in (3, 4, 6, 7)}
counts = [len(set(profiles[n])) for n in profiles]
assert counts == [18, 26, 36, 36]
assert len(set(zip(profiles[6], profiles[7]))) == 36
# Exhaust monotone labels for the subset lattice in the original raw order.
sets = [set(q) for n in range(4) for q in combinations(range(3), n)]
monotone = {t for t in product((0, 1), repeat=8) if t[0] == 0 and
            all(t[i] <= t[j] for i in range(8) for j in range(8) if sets[i] <= sets[j])}
assert set(profiles[3]) < monotone
missing = sorted(monotone - set(profiles[3]))
assert missing == [(0, 0, 0, 0, 1, 1, 1, 1)]
print(json.dumps(dict(supports=len(histories), raw=counts[0], add_BC_agreement=counts[1],
                      add_all_three_agreements=counts[2], also_add_triple=counts[3],
                      raw_monotone=len(monotone), omitted=missing), indent=2))

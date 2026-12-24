"""Recomputes three published state counts of the future_memory study from their definition, using none of its code."""
from itertools import combinations
def parts(n, s=(0,)):
    if len(s) == n: yield s
    else:
        for j in range(max(s) + 2): yield from parts(n, s + (j,))
T, F, P = list(combinations(range(5), 3)), list(combinations(range(5), 4)), list(parts(5))
distinct = lambda p, t: len({p[i] for i in t}) == 3
rules = {"P": lambda a, s, t: distinct(a, t), "Q": lambda a, s, t: distinct(s, t), "R": lambda a, s, t: distinct(a, t) and distinct(s, t)}
single = lambda names: len({tuple(any(rules[r](a, s, t) for t in T if set(t) <= set(f)) for r in names for f in F) for a in P for s in P})
double = lambda names: len({tuple(rules[r](a, s, t) for r in names for t in T) for a in P for s in P})
assert (len(P) ** 2, single("PQR"), single("R"), double("PQR")) == (2704, 474, 27, 1369)
print("2,704 panels; 474 states, 27 for R alone, 1,369 for two withdrawals: agree with the published counts")

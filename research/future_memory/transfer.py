"""Predict on five and six survivors using the fitted four-report rules."""
from itertools import combinations
from functools import lru_cache
from infer import check, infer, lessons, local, panels, restrict
from memory import replies
from teacher import decisions


def run():
    table = lessons()
    probes = infer(table)
    labels = replies()
    allowed = {}
    for (j,a,b),r in zip(probes,labels,strict=True):
        if r == "1":
            allowed[a,b] = allowed.get((a,b),0) | 1 << j
    # Retain extra four-report witnesses if required by the observations.
    extras = {}
    for (a,b),y in table.items():
        hit = 0
        for t in combinations(range(4),3):
            hit |= allowed.get(local(a,b,t),0)
        check(not (hit & ~y),"contradiction")
        if hit != y:
            extras[a,b] = y & ~hit
    print("additional four-report witness patterns",len(extras))
    selected = [t for k in (5,6) for t in combinations(range(6),k)]
    rows = list(combinations(range(6),3))
    cover = [sum(1 << i for i,t in enumerate(selected) if set(r) <= set(t)) for r in rows]
    check(not extras,"unexpected extras for actual reviewer")
    # The learned rule on triples is applied to larger contexts. The held-out
    # teacher evaluates the survivor reports themselves.
    checked = passed = 0
    for a,b in panels(6):
        answer = [0]*3
        for r,bits in zip(rows,cover):
            y = allowed.get(local(a,b,r),0)
            for j in range(3):
                if y >> j & 1:
                    answer[j] |= bits
        for i,t in enumerate(selected):
            u,v = ("".join(s[k] for k in t) for s in (a,b))
            truth = decisions(u,v)
            check(tuple(x >> i & 1 for x in answer) == truth,(a,b,t))
            checked += 3
            passed += sum(truth)
    print(checked,"review decisions on five or six survivors,",passed,"approvals")
    # An admissible extension if the four-report cap is relaxed.
    check(not any(decisions("00000","00000")), "teacher")
    print("extra five-identical-report witness changes rejection to acceptance with all lessons intact")

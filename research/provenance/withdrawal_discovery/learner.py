"""Recover monotone binary outputs from anonymous retained-subset queries."""
from functools import cache


@cache
def lattice(n):
    domain = range(1 << n)
    down = [sum(1<<y for y in domain if x & y == y) for x in domain]
    up = [sum(1<<y for y in domain if x & y == x) for x in domain]
    return down, up


def learn(n, m, ask, adaptive, low_first=False):
    top = (1<<n)-1
    all_points = (1<<(top+1))-1
    down, up = lattice(n)
    unknown = [all_points]*m
    true = [0]*m
    trace = []
    def observe(x):
        answer = ask(x)
        if len(answer)!=m or any(type(v) is not bool for v in answer):
            raise ValueError('invalid reply')
        for i,bit in enumerate(answer):
            if not (unknown[i] >> x)&1 and bool((true[i]>>x)&1)!=bit:
                raise ValueError('inconsistent reply')
            if bit:
                true[i] |= up[x]
                unknown[i] &= ~up[x]
            else:
                unknown[i] &= ~down[x]
        trace.append(x)

    def score(x):
        forced = [((u & down[x]).bit_count(),(u & up[x]).bit_count())
                  for u in unknown if u & (1<<x)]
        return sum(min(p) for p in forced),sum(sum(p) for p in forced),x

    def snapshot():
        return (tuple(trace),tuple(true),tuple(unknown))

    observe(top)
    for i in range(n):
        observe(top^(1<<i))
    start = snapshot()
    budget = None
    order = sorted(range(top+1),key=lambda x:(-x.bit_count(),-x))
    if low_first:
        order.sort(key=lambda x:(x.bit_count(),-x))
    while any(unknown):
        if len(trace)==2*(n+1):
            budget = snapshot()
        remaining = [x for x in order if any(u & (1<<x) for u in unknown)]
        observe(max(remaining,key=score) if adaptive else remaining[0])
    minimal = []
    for t in true:
        minimal.append([x for x in range(top+1) if (down[x] & t)==(1<<x)])
    return start,budget or snapshot(),snapshot(),minimal

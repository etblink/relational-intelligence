"""Alternative interval and price checks. All inputs are scaled integers."""
from collections import defaultdict
from functools import cache


@cache
def project(c,f,lag):
    # Enumerate line intersections in the (reference, live) plane.
    constraints = [(-62500,62500)]
    if c is not None:
        constraints.append((c-1875,c+1875))
    if f is not None:
        constraints.append((f-625,f+625))
    walls = {t for pair in constraints for t in pair}
    vertices = [(d,x) for d in walls for x in (-62500,62500,d-lag,d+lag)]
    vertices += [(x+h,x) for x in (-62500,62500) for h in (-lag,lag)]
    values = [x for d,x in vertices if abs(x)<=62500 and abs(d-x)<=lag and
              all(l<=d<=r for l,r in constraints)]
    return (min(values),max(values)) if values else None


def savings(data,lag):
    # With only two possible queries the second choice is binary in each
    # first-reply class. Score every subset by savings against buying B.
    total = sum(data.values())
    best = [0]
    fixed = [0,0,0,0]
    for first in (0,1):
        replies = defaultdict(lambda:[0,0,0])
        for (_,c,f),n in data.items():
            row = replies[(c,f)[first]]
            row[0] += n
            only = project(c,None,lag) if first==0 else project(None,f,lag)
            both = project(c,f,lag)
            for j,interval in enumerate([only,both],1):
                if max(map(abs,interval))<=6250:
                    row[j] += n
        paid = (1+first)*total
        fixed[first+1] = sum(6*x[1] for x in replies.values())-paid
        fixed[3] = sum(6*x[2] for x in replies.values())-3*total
        best.append(sum(max(6*s,6*t-(2-first)*k)
                        for k,s,t in replies.values())-paid)
    return 8*total-max(best),8*total-max(fixed)

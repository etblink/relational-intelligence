"""Post-plan sensitivity to private errors within verified source groups."""
import csv
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from study import LIB, WORLDS, bound, check, fit, norm2


def private_fit(menu, key, g, tol, fraction):
    # Give each original source one common variable plus a private variable
    # for each probe. Enumerate the simultaneous corners and solve on the line.
    rows, _, radii = zip(*(LIB[k] for k in 'P'+key))
    labels = [g[('P'+menu).index(k)] for k in 'P'+key]
    k = len(set(labels))
    groups = [sorted(set(labels)).index(label) for label in labels]
    errors = set()
    for z in product((-1, 1), repeat=k+len(rows)):
        errors.add(tuple(r*((1-fraction)*z[j]+fraction*z[k+i])
                         for i,(j,r) in enumerate(zip(groups,radii))))
    x,y = rows[1]
    w = (-x/(y-x),1/(y-x))
    slope = (F(0), F(0))
    if len(rows)==3:
        a,b = rows[-1]
        v = (a-b)/(y-x)
        w += (F(0),)
        slope = (-a-x*v,v,F(1))

    def inner(u,v):
        return sum(i*j for i,j in zip(u,v))

    lower = upper = None
    for corner in errors:
        m, room = inner(slope,corner), tol-inner(w,corner)
        if m == 0 and room < 0:
            return None
        if m > 0:
            upper = room/m if upper is None else min(upper,room/m)
        if m < 0:
            lower = room/m if lower is None else max(lower,room/m)
    if upper is not None and lower is not None and lower > upper:
        return None
    t = -inner(w,slope)/norm2(slope) if norm2(slope) else F(0)
    if lower is not None:
        t = max(lower,t)
    if upper is not None:
        t = min(upper,t)
    best = tuple(a+t*b for a,b in zip(w,slope))
    radius = ((1-fraction)*bound(best,radii,labels)
              + fraction*sum(abs(a)*b for a,b in zip(best,radii)))
    check(max(inner(best,e) for e in errors)==radius<=tol, 'mixed radius')
    return best


def main():
    with (Path(__file__).with_name('decisions.csv')).open(newline='') as f:
        records = list(csv.DictReader(f))
    # Use each menu, tolerance and size cap once per partition.
    unique = [r for r in records if r['signs']=='000']
    check(len(unique)==450, 'grid')
    previous = {}
    report = {}
    for fraction in map(F, ('0','1/10','1/4','1/2','1')):
        saved = rescued = feasible = 0
        cache = {}
        for r in unique:
            m = r['menu']
            t,l = F(r['tolerance']),F(r['norm2_cap'])
            cost = lambda key: sum(LIB[q][1] for q in key)
            for g in WORLDS:
                choices = []
                for key in (*m,m):
                    idx = (m,key,g,t)
                    if idx not in cache:
                        cache[idx] = private_fit(m,key,g,t,fraction)
                    w = cache[idx]
                    if fraction in (0,1):
                        old = fit(m,key,(g if fraction==0 else '012',),t)
                        check(old==w, ('endpoint',idx))
                    if w is not None and norm2(w)<=l:
                        choices.append(cost(key))
                value = min(choices,default=float('inf'))
                item = (m,t,l,g)
                check(value>=previous.get(item,0), 'nested uncertainty')
                previous[item] = value
                if choices:
                    feasible += 1
                    if not r['robust']:
                        rescued += 1
                    elif value < cost(r['robust']):
                        saved += 1
        report[str(fraction)] = dict(feasible=feasible, added_feasible=rescued,
                                     cheaper_than_box=saved)
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()

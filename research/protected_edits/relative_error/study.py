"""Exact relative error study. Python standard library, no model input."""
import csv
import json
import sys
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path

import vertices
import evidence

ROOT = Path(__file__).resolve().parent.parent
BLOCKS = ('012','001','010','011','000')
H = tuple(map(F,('0','1/100','1/50','1/20','2/5')))
CAL = ((F(0),)*3,(F(0),F(1,200),F(-1,200)),(F(1,100),F(-1,100),F(-1,100)))


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def library():
    table = {}
    for line in (ROOT/'acquisition/PLAN.md').read_text().splitlines():
        if line.startswith('| '):
            label,*items = [s.strip() for s in line.strip('|').split('|')]
            if label in list('PABCDEF'):
                x,y,c,r = map(F,items)
                table[label] = ((x,y),int(c),r)
    need(list(table)==list('PABCDEF'), 'library')
    return table


LIB = library()


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def component(radii,s,h):
    # e_i belongs to the box and to [offset+s_i, offset+s_i+h].
    lo = max(-r-q-h for r,q in zip(radii,s))
    hi = min(r-q for r,q in zip(radii,s))
    if lo>hi:
        return set()
    knots = {lo,hi}
    for r,q in zip(radii,s):
        knots.update(k for k in (-r-q,r-q-h) if lo<=k<=hi)
    points = set()
    for k in knots:
        intervals = [(max(-r,k+q),min(r,k+q+h)) for r,q in zip(radii,s)]
        points.update(product(*intervals))
    return points


@cache
def extremes(radii,s,h,g):
    # A finite set attaining every linear extremum. Interior points are allowed.
    partial = {(F(0),)*3}
    for label in sorted(set(g)):
        ids = [i for i,c in enumerate(g) if c==label]
        part = component([radii[i] for i in ids],[s[i] for i in ids],h)
        joined = set()
        for old,updates in product(partial,part):
            p = list(old)
            for i,a in zip(ids,updates):
                p[i] = a
            joined.add(tuple(p))
        partial = joined
    return frozenset(partial)


@cache
def uncertainty(m,k,h,g):
    radii = tuple(LIB[i][2] for i in 'P'+m)
    s = CAL[k]
    a = extremes(radii,s,h,g)
    b = vertices.vertices(radii,s,h,g)
    need(bool(b) and b<=a, ('vertices',m,k,h,g))
    for p in a:
        need(all(abs(e)<=r for e,r in zip(p,radii)), 'box')
        for i,j in ((0,1),(0,2),(1,2)):
            if g[i]==g[j]:
                need(abs(p[i]-p[j]-s[i]+s[j])<=h, 'relative')
    shifted = tuple(q+7 for q in s)
    need(a==extremes(radii,shifted,h,g), 'common offset')
    return a,b


def project(errors,ids):
    return frozenset(tuple(e[i] for i in ids) for e in errors)


def solve(rows, errors, tol):
    if len(rows)==1:
        return None
    x,y = rows[1]
    a = (-x/(y-x),1/(y-x))
    if len(rows)==2:
        return a if all(abs(dot(a,e))<=tol for e in errors) else None
    u,v = rows[2]
    a += (F(0),)
    q = (u-v)/(y-x)
    b = (-u-x*q,q,F(1))
    t = -dot(a,b)/dot(b,b)
    hi = lo = None
    for e in errors:
        p,r = dot(a,e),dot(b,e)
        if r:
            left,right = sorted(((-tol-p)/r,(tol-p)/r))
            lo = left if lo is None else max(lo,left)
            hi = right if hi is None else min(hi,right)
            if lo>hi:
                return None
        elif abs(p)>tol:
            return None
    if lo is not None:
        t = min(hi,max(lo,t))
    return tuple(x+t*y for x,y in zip(a,b))


@cache
def fit(rows, a, b, t):
    w = solve(rows,a,t)
    need(w==vertices.response(rows,b,t), ('solver',rows,a,b,t,w))
    if w is not None:
        need(tuple(dot(w,col) for col in zip(*rows))==(0,1),'nominal')
        need(max(abs(dot(w,e)) for e in a)==max(abs(dot(w,e)) for e in b)<=t,'bound')
    return w


@cache
def choices(m,k,h,g,t):
    a,b = uncertainty(m,k,h,g)
    results = []
    for key in ('',*m,m):
        ids = tuple(('P'+m).index(i) for i in 'P'+key)
        rows,costs,_ = zip(*(LIB[i] for i in 'P'+key))
        w = fit(rows,project(a,ids),project(b,ids),t)
        if w is not None:
            results.append((sum(costs),len(key),key,w))
    return sorted(results)


def best(m,k,h,g,t,l):
    return next((r for r in choices(m,k,h,g,t) if dot(r[3],r[3])<=l),
                (float('inf'),0,'',()))


def fmt(w):
    return ' '.join(map(str,w))


def controls():
    r = (F(1,20),)*3
    s = (F(0),)*3
    for h in (*H,F(11,1000)):
        err = max(abs(x-y) for x,y,z in extremes(r,s,h,'001'))
        need(err==min(h,F(1,10)),'sharp difference')
        need((err<=F(1,100))==(h<=F(1,100)),'boundary')
    # A third channel can constrain two live readings even at zero weight.
    bd = [best('BD',0,H[1],g,F(1,50),F(1)) for g in BLOCKS]
    need([x[2] for x in bd]==['B']*4+['D'] and bd[-1][3]==(F(1,2),)*2,
         'two comparisons')
    bad = (F(0),F(1),F(0))
    need(not extremes(r,bad,H[1],'000') and not vertices.vertices(r,bad,H[1],'000'),
         'inconsistent evidence')
    free = extremes(r,s,H[-1],'000')
    need((r[0],-r[1],r[2]) in free and (r[0],r[1],r[2]) in free,'future split')
    need(component([F(1,20),F(1,100)], [F(0),F(0)], F(0))==
         {(F(-1,100),)*2,(F(1,100),)*2}, 'absolute sharing')


def main():
    controls()
    with (ROOT/'acquisition/decisions.csv').open(newline='') as f:
        records = list(csv.DictReader(f))
    need(len(records)==450,'grid')
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['menu','tolerance','norm2_cap','calibration','drift','box','P_first',
                  'P_second','options_link','full','full_weights','full_worst',
                  'min_edges_if_feasible','min_edges_if_impossible','zero_drift_pick','zero_drift_worst','unsafe'])
    totals = {str(h):Counter() for h in H}
    for r in records:
        m,t,l = r['menu'],F(r['error_cap']),F(r['norm_squared_cap'])
        for k in range(len(CAL)):
            previous = [0]*5
            frozen = best(m,k,H[0],'000',t,l)
            for h in H:
                options = [best(m,k,h,g,t,l) for g in BLOCKS]
                box,*singles,full = options
                need((box[2],fmt(box[3]))==(r['joint'],r['weights_P_then_joint']),'old decision')
                need(all(full[0]<=p[0]<=box[0] for p in singles),'retrieval order')
                need(all(p[0]>=x for p,x in zip(options,previous)),'drift order')
                previous = [p[0] for p in options]
                if h==H[-1]:
                    need(all(o==box for o in options),'box recovery')
                actual = uncertainty(m,k,h,'000')[1]
                def worst(sol):
                    if not sol[2]:
                        return ''
                    ids = tuple(('P'+m).index(i) for i in 'P'+sol[2])
                    return max(abs(dot(e,sol[3])) for e in project(actual,ids))
                risk = worst(frozen)
                unsafe = bool(frozen[2]) and risk>t
                edges = ''
                if full[2]:
                    edges = (0 if full[0]==box[0] else
                             1 if any(p[0]==full[0] for p in singles) else 2)
                rows,_,radii = zip(*(LIB[j] for j in 'P'+m))
                def count(order):
                    def perm(values):
                        return tuple(values[i] for i in order)
                    args = perm(rows),perm(radii),perm(CAL[k]),h,t,l
                    return evidence.minimum(*args)
                reject = ''
                if full[2]:
                    need(evidence.any_history(rows,radii,h,t,l),'missed completion')
                    need(all(evidence.possible(rows,radii,h,t,l,i,j,CAL[k][i]-CAL[k][j])
                             for i,j in evidence.PAIRS),'missed single-edge completion')
                else:
                    reject = count((0,1,2))
                    need(reject==count((0,2,1)),'reversed options')
                c = totals[str(h)]
                c['decisions']+=1
                c['box_feasible']+=bool(box[2])
                c['full_feasible']+=bool(full[2])
                c['new']+=bool(full[2] and not box[2])
                c['cheaper']+=bool(box[2] and full[0]<box[0])
                c['zero_drift_unsafe']+=unsafe
                c['unsafe_same_purchase']+=unsafe and frozen[2]==full[2]
                for j in range(3):
                    c['min_edges_'+str(j)]+=edges==j
                    c['impossible_edges_'+str(j)]+=reject==j
                out.writerow([m,t,l,k,h,*(o[2] for o in options),fmt(full[3]),worst(full),
                              edges,reject,frozen[2],risk,int(unsafe)])
    need(totals['1/100']['new']+totals['1/100']['cheaper']>0,'positive drift gain')
    print(json.dumps(dict(by_drift=totals,distinct_solver_checks=fit.cache_info().currsize,
                          uncertainty_checks=uncertainty.cache_info().currsize),indent=2),
          file=sys.stderr)


if __name__=='__main__':
    main()

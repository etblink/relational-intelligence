"""RWSP-03. Standard-library exact arithmetic. See PLAN.md."""
import csv
import json
import sys
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from pathlib import Path

import reference

PREV = Path(__file__).resolve().parent.parent / 'acquisition'
WORLDS = ('000', '001', '010', '011', '012')
PATTERNS = WORLDS[:-1]   # same symbol = equal historical sign
PAIRS = ((0,1), (0,2), (1,2))


def check(cond, context):
    if not cond:
        raise AssertionError(context)


def inputs():
    items = {}
    for line in (PREV/'PLAN.md').read_text().splitlines():
        if line.startswith('| '):
            label, *fields = [s.strip() for s in line.strip('|').split('|')]
            if label in list('PABCDEF'):
                x,y,c,r = map(F,fields)
                items[label] = ((x,y),c,r)
    check(list(items)==list('PABCDEF'), 'library')
    return items


LIB = inputs()


def compatible(signs):
    # Any probes assigned the same source must agree on the calibration.
    return tuple(g for g in WORLDS if all(g[i]!=g[j] or signs[i]==signs[j] for i,j in PAIRS))


def norm2(w):
    return sum(x*x for x in w)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def groups(w, radii, g):
    return tuple(sum(x*r for x,r,z in zip(w,radii,g) if z==k) for k in sorted(set(g)))


def bound(w,radii,g):
    return sum(map(abs,groups(w,radii,g)))


def solve(rows, radii, worlds, tol):
    if len(rows)==1:
        return None  # P cannot separate the two directions
    x,y = rows[1]
    scale = 1/(y-x)
    a = (-x*scale,scale)
    if len(rows)==2:
        return a if all(bound(a,radii,g)<=tol for g in worlds) else None
    u,v = rows[2]
    a += (F(0),)
    b = (x*(v-u)*scale-u, -(v-u)*scale, F(1))
    lo = hi = None
    for g in worlds:
        intercept, slope = groups(a,radii,g), groups(b,radii,g)
        for signs in product((-1,1),repeat=len(intercept)):
            room = tol - dot(signs,intercept)
            m = dot(signs,slope)
            if m==0 and room<0:
                return None
            if m>0:
                hi = room/m if hi is None else min(hi,room/m)
            if m<0:
                lo = room/m if lo is None else max(lo,room/m)
    if hi is not None and lo is not None and lo>hi:
        return None
    t = -dot(a,b)/norm2(b)
    if lo is not None:
        t = max(t,lo)
    if hi is not None:
        t = min(t,hi)
    return tuple(h+t*j for h,j in zip(a,b))


@cache
def fit(menu, key, worlds, tol):
    ids = ['P',*key]
    rows, _, radii = zip(*(LIB[k] for k in ids))
    projected = tuple(sorted({''.join(g[('P'+menu).index(k)] for k in ids) for g in worlds}))
    w = solve(rows,radii,projected,tol)
    check(w==reference.solve(rows,radii,projected,tol), (menu,key,worlds,tol,w))
    if w is not None:
        check(tuple(dot(w,col) for col in zip(*rows))==(0,1), 'nominal')
        for g in projected:
            check(bound(w,radii,g)==reference.worst(w,g,radii)<=tol, 'error')
    return w


def choose(menu, worlds, tol, cap):
    feasible = []
    for key in ('',*menu,menu):
        w = fit(menu,key,worlds,tol)
        if w is not None and norm2(w)<=cap:
            feasible.append((sum(LIB[k][1] for k in key),len(key),key,w))
    return min(feasible) if feasible else (None,0,'',())


def unsafe(menu, action, worlds, tol):
    _,_,key,w = action
    if not key:
        return ()
    radii = tuple(LIB[k][2] for k in 'P'+key)
    return tuple(g for g in worlds if reference.worst(
        w,''.join(g[('P'+menu).index(k)] for k in 'P'+key),radii)>tol)


def split(cell, pair):
    i,j = pair
    return tuple(tuple(g for g in cell if (g[i]==g[j])==answer) for answer in (True,False))


@cache
def cells(worlds):
    out = {worlds}
    for pair in PAIRS:
        left,right = split(worlds,pair)
        if left and right:
            out.update(cells(left))
            out.update(cells(right))
    return frozenset(out)


def audit(worlds, allowed):
    @cache
    def adaptive(cell):
        if cell in allowed:
            return (0,'')
        choices = []
        for pair in PAIRS:
            a,b = split(cell,pair)
            if a and b:
                choices.append((1+max(adaptive(a)[0],adaptive(b)[0]), ''.join(map(str,pair))))
        return min(choices)

    depth, first = adaptive(worlds)
    check(depth==reference.min_depth(worlds,allowed), ('tree',worlds,allowed))
    for n in range(4):
        for seq in combinations(PAIRS,n):
            partition = [worlds]
            for pair in seq:
                partition = [side for cell in partition for side in split(cell,pair) if side]
            if all(cell in allowed for cell in partition):
                check(depth<=n,'fixed comparison')
                return depth,n,first
    raise AssertionError('fixed strategy')


def controls():
    for s in PATTERNS:
        possible = tuple(g for g in WORLDS if any(
            ''.join(bits[int(k)] for k in g)==s
            for bits in product('01',repeat=len(set(g)))))
        check(possible==compatible(s) and '012' in possible, s)
        if s!='000':
            check(tuple(g for g in possible if g!='012')==(s,),s)
    # Identical passive histories for shared and separate sources.
    for g in ('000','012'):
        for tag in '01010101':
            source_values = [tag]*len(set(g))
            check(''.join(source_values[int(i)] for i in g)==tag*3, 'history')
    r = (F(1,20),)*2
    check(bound((1,-1),r,'00')==0 and bound((1,-1),r,'01')==F(1,10),'subtract')
    check(bound((1,1),r,'00')==bound((1,1),r,'01')==F(1,10),'add')
    t,l = F(1,100),F(2)
    check(choose('AB',('001',),t,l)[2]=='A','common source')
    check(choose('AB',('012',),t,l)[2]=='B','separate')
    check(unsafe('AB',choose('AB',('001',),t,l),('012',),t)==('012',),'wrong promise')
    check(choose('AB',('012',),F(1,10),l)[2]=='A','inclusive')


def fmt(w):
    return ' '.join(map(str,w))


def main():
    controls()
    with (PREV/'decisions.csv').open(newline='') as f:
        records = list(csv.DictReader(f))
    check(len(records)==450,'old grid')
    totals, depths, fixed, full = Counter(), Counter(), Counter(), Counter()
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['menu','tolerance','norm2_cap','signs','worlds','robust','robust_weights',
                  'merge_equal','merged_weights','unsafe_worlds','at_most_two','two_weights',
                  'wrong_cap_unsafe_012','oracle_prices','depth','fixed','identify','first_pair'])
    seen = set()
    for rec in records:
        m,t,l = rec['menu'],F(rec['error_cap']),F(rec['norm_squared_cap'])
        check((m,t,l) not in seen,'duplicate input')
        seen.add((m,t,l))
        options = {c: choose(m,c,t,l) for c in cells(WORLDS)}
        baseline = options[('012',)]
        check((baseline[2],fmt(baseline[3]))==(rec['joint'],rec['weights_P_then_joint']),rec)
        prices = {g:options[(g,)][0] for g in WORLDS}
        allowed = {c for c in options if all(options[c][0]==prices[g] for g in c)}
        for s in PATTERNS:
            worlds = compatible(s)
            robust = options[worlds]
            check(robust==baseline and not unsafe(m,robust,worlds,t),'passive')
            naive = options[(s,)]
            bad = unsafe(m,naive,worlds,t)
            limited = tuple(g for g in worlds if g!='012')
            two = choose(m,limited,t,l)
            check(not unsafe(m,two,limited,t),'two-source')
            violated = bool(unsafe(m,two,('012',),t))
            if s!='000':
                check(two==naive,'conditional identification')
            depth,fix,first = audit(worlds,allowed)
            identify,_,_ = audit(worlds,{(g,) for g in worlds})
            check(depth<=identify, 'identification')
            depths[depth]+=1
            fixed[fix]+=1
            full[identify]+=1
            totals['records']+=1
            totals['compatible_truths']+=len(worlds)
            totals['robust_feasible']+=bool(robust[2])
            totals['merged_feasible']+=bool(naive[2])
            totals['merged_unsafe_records']+=bool(bad)
            totals['merged_unsafe_truths']+=len(bad)
            totals['conditional_feasible']+=bool(two[2])
            totals['wrong_cap_unsafe_records']+=violated
            totals['price_gain_truths']+=sum(robust[0] is not None and prices[g]<robust[0] for g in worlds)
            totals['new_feasible_truths']+=sum(robust[0] is None and prices[g] is not None for g in worlds)
            totals['adaptive_beats_fixed']+=depth<fix
            totals['less_than_identification']+=depth<identify
            totals['stop_despite_ambiguity_and_feasible']+=depth==0 and bool(robust[2])
            totals['stop_unanimous_impossible']+=depth==0 and not robust[2]
            out.writerow([m,t,l,s,' '.join(worlds),robust[2],fmt(robust[3]),naive[2],fmt(naive[3]),
                          ' '.join(bad),two[2],fmt(two[3]),int(violated),
                          ' '.join(str(prices[g]) if prices[g] is not None else '-' for g in worlds),
                          depth,fix,identify,first])
    check(totals['records']==1800 and totals['compatible_truths']==4950,'coverage')
    check(totals['merged_unsafe_records'] and totals['price_gain_truths'],'predictions')
    print(json.dumps(dict(totals=totals,adaptive_depth=depths,fixed_count=fixed,
                          full_identification=full,solver_comparisons=fit.cache_info().currsize),
                     sort_keys=True,indent=2),file=sys.stderr)


if __name__=='__main__':
    main()

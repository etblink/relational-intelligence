"""RI-ME-06. Exact counterfactuals on a finite hypothesis family."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'hidden_incidence'))
import discover as d

UPPER = tuple(combinations_with_replacement(range(6),2))

@lru_cache(None)
def response(cols, i, mode):
    active = tuple(c for c in cols if c >> i & 1)
    assert len(active)==2
    def delta(cs):
        return tuple(sum(int(c >> j & c >> k & 1) for c in cs) for j,k in UPPER)
    if mode == 'both':
        return (delta(active),)
    return tuple(sorted({delta((c,)) for c in active}))


def done(group, full):
    if full:
        return len(group)==1
    return not any(d.guarantee(c) for c in group) or d.guarantee({s for c in group for s in c})


@lru_cache(None)
def solve(group, mode, full):
    if done(group, full):
        return 0, None
    options = []
    for i in range(6):
        answers = defaultdict(list)
        for c in group:
            for value in response(c,i,mode):
                answers[value].append(c)
        # A possible unchanged state can stall the policy indefinitely.
        if any(len(part)==len(group) for part in answers.values()):
            continue
        depths = [solve(tuple(part),mode,full)[0] for part in answers.values()]
        if all(k is not None for k in depths):
            options.append((1+max(depths),i))
    return min(options) if options else (None,None)


def incidence():
    groups = defaultdict(list)
    for cols in d.layouts():
        groups[d.observations(cols)[0]].append(cols)
    hist = Counter()
    examples = {}
    for g, group in sorted(groups.items()):
        group=tuple(group)
        depths=tuple(solve(group,m,t)[0] for m in ('both','one') for t in (False,True))
        hist[depths]+=1
        if depths not in examples:
            examples[depths] = dict(gram=g,layouts=group,questions=[
                solve(group,m,t)[1] for m in ('both','one') for t in (False,True)])
    return dict(classes=len(groups),layouts=sum(map(len,groups.values())),
        columns=['both_decision','both_reconstruction','one_decision','one_reconstruction'],
        histogram=[dict(depths=k,classes=v,witness=examples[k]) for k,v in sorted(hist.items(),key=str)])


PAY = {(0,0):(3,3),(0,1):(0,5),(1,0):(5,0),(1,1):(1,1)}

def equilibria(w):
    return [''.join('CD'[i] for i in a) for a in PAY if all(
        PAY[a][p]+w*PAY[a][1-p] >= PAY[a[:p]+(1-a[p],)+a[p+1:]][p]+w*PAY[a[:p]+(1-a[p],)+a[p+1:]][1-p]
        for p in range(2))]


def policy(q):
    c,b,r,k = q
    a = r+k-c
    o = a+b
    if not a or not o:
        return None
    return (int(a>0),int(o>0),1)


def games():
    menu = [(q,policy(q)) for q in product((1,2),range(4),range(4),range(4)) if policy(q) is not None]
    fingerprints = Counter(a for q,a in menu)
    baseline = (1,3,2,0)
    assert policy(baseline)==(1,1,1)
    def distinguishes(qs):
        return len(set(zip(*(policy(q) for q in qs))))==3
    assert not any(distinguishes([q]) for q,a in menu)
    pairs = [(a,b) for (a,_),(b,_) in combinations(menu,2) if distinguishes([a,b])]
    probes = [(1,3,0,0),(1,0,0,0)]
    assert distinguishes(probes)
    return dict(pure_equilibria={str(w):equilibria(w) for w in map(Fraction,('0','1/4','1/3','2/3','1'))},
        repeated_grim=[dict(delta=str(w),sustainable=3/(1-w)>=5+w/(1-w)) for w in map(Fraction,('0','1/4','1/2','3/4','9/10'))],
        non_tie_questions=len(menu),fingerprints=[dict(answers=k,count=v) for k,v in sorted(fingerprints.items())],
        baseline=baseline,minimum=2,pairs=len(pairs),
        selected=[dict(question=q,answers=policy(q)) for q in probes],
        bonus_control=dict(question=(1,3,0,2),answers=policy((1,3,0,2))),
        proxy_identical=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(dict(incidence=incidence(),games=games()),indent=2))

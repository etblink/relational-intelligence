"""Finite binary target-relative memory, with context-specific side information."""
from random import Random
from collections import Counter
import json

N=5
SIZE=1<<N
SEED=20261215
CASES=120
ZERO=frozenset([0])

def span(rows):
    s=ZERO
    for r in rows:
        if r not in s: s=s|frozenset(x^r for x in s)
    return s

def dim(s): return len(s).bit_length()-1

def key(s): return dim(s),tuple(sorted(s))

def basis(s):
    b=[];w=ZERO
    for r in sorted(s):
        if r not in w: b.append(r);w=span(b)
    assert w==s
    return b

def subspaces():
    seen={ZERO};todo=[ZERO]
    for s in todo:
        for v in range(1,SIZE):
            if v in s: continue
            t=s|frozenset(x^v for x in s)
            if t not in seen:seen.add(t);todo.append(t)
    return sorted(seen,key=key)

SPACES=subspaces()
assert Counter(map(dim,SPACES))=={0:1,1:31,2:155,3:155,4:31,5:1}

def sufficient(w,context):
    s,t=context
    return all(v in span(list(w)+list(s)) for v in t)

def optimal(contexts,retain=ZERO):
    return next(w for w in SPACES if retain<=w and all(sufficient(w,c) for c in contexts))

def response(rows,x):return tuple((r&x).bit_count()%2 for r in rows)

def oracle(w,context):
    s,t=context;rows=basis(w)+list(s);seen={}
    for x in range(SIZE):
        y=response(rows,x);z=response(t,x)
        if y in seen and seen[y][0]!=z:
            other=seen[y][1];v=x^other
            assert not any(response(rows,v)) and any(response(t,v))
            return False
        seen[y]=(z,x)
    return True

def validate(w,contexts):
    flags=[]
    for c in contexts:
        ok=sufficient(w,c);assert ok==oracle(w,c);flags.append(ok)
    return all(flags)

# Explicit controls, including a choice that was optimal before the new context.
A=((2,),(1,)); B=((1,),(2,))
w=span([1]);assert validate(w,[A]) and not validate(w,[B])
assert dim(optimal([A,B]))==1 and dim(optimal([A,B],w))==2
assert validate(span([3]),[A,B])
cycle=[((2,),(1,)),((4,),(2,)),((1,),(4,))]
assert dim(optimal(cycle))==2 and validate(span([3,6]),cycle)
assert dim(optimal([((),(1,2,4,8,16))]))==N
assert dim(optimal([((),(0,))]))==0
assert dim(optimal([((1,),(1,))]))==0

rng=Random(SEED); totals=Counter();hist=Counter();examples=[]
for i in range(CASES):
    def context():return (tuple(rng.sample(range(1,SIZE),rng.randrange(3))),tuple(rng.sample(range(1,SIZE),rng.randint(1,2))))
    old=[context() for _ in range(rng.randint(2,4))]; new=context(); both=old+[new]
    w=optimal(old);glob=optimal(both);extend=optimal(both,w)
    naive=span([r for _,t in both for r in t])
    assert validate(w,old) and validate(glob,both) and validate(extend,both) and validate(naive,both)
    old_ok=validate(w,[new]);assert old_ok==(extend==w)
    assert dim(glob)<=dim(extend)<=N
    totals.update(cases=1,initial_bits=dim(w),global_bits=dim(glob),extension_bits=dim(extend),naive_bits=dim(naive),new_context_failures=int(not old_ok),extension_penalty_cases=int(dim(extend)>dim(glob)),same_budget_recode_cases=int(not old_ok and dim(glob)==dim(w)))
    hist[(dim(w),dim(glob),dim(extend))]+=1
    if dim(extend)>dim(glob) and len(examples)<3:examples.append(dict(old=old,new=new,initial=basis(w),recode=basis(glob),extension=basis(extend)))
print(json.dumps(dict(n=N,subspaces=len(SPACES),controls=5,totals=dict(totals),hist=[dict(initial=a,global_min=b,extension=c,count=k) for (a,b,c),k in sorted(hist.items())],examples=examples),indent=2))

"""Exact witness withdrawal: cached versus fresh rational certificates."""
from fractions import Fraction as F
from random import Random
from time import perf_counter
import json


def dot(a,b): return sum((x*y for x,y in zip(a,b)), F(0))
def lin(a,M,n): return [dot(a,[r[j] for r in M]) for j in range(n)]

class Basis:
    def __init__(self,M,n):
        self.n,self.m,self.rows,self.L,self.steps=n,len(M),[],[],0
        for i,t in enumerate(M):
            r,a=self.reduce(t); c=[-x for x in a]; c[i]+=1
            p=next((j for j,x in enumerate(r) if x),None)
            if p is None: self.L.append(c); continue
            f=r[p]; self.rows.append((p,[x/f for x in r],[x/f for x in c]))
            self.rows.sort(key=lambda q:q[0])
    def reduce(self,t):
        r=list(map(F,t)); a=[F(0)]*self.m
        for p,v,c in self.rows:
            f=r[p]
            if f:
                r=[x-f*y for x,y in zip(r,v)]; a=[x+f*y for x,y in zip(a,c)]; self.steps+=1
        return r,a
    def solve(self,y):
        v=[F(0)]*self.n
        for p,r,c in reversed(self.rows): v[p]=dot(c,y)-dot(r,v)
        return v
    def certificate(self,t):
        r,a=self.reduce(t)
        if not any(r): return True,a
        j=next(i for i,x in enumerate(r) if x); v=[F(0)]*self.n; v[j]=1
        for p,row,c in reversed(self.rows): v[p]=-dot(row,v)
        return False,v

def verify(M,t,ok,c):
    if ok: assert len(c)==len(M) and lin(c,M,len(t))==t
    else: assert len(c)==len(t) and all(dot(r,c)==0 for r in M) and dot(t,c)!=0

def withdraw(old,cache,D):
    D=sorted(D); K=[i for i in range(old.m) if i not in D]
    LD=[[l[i] for i in D] for l in old.L]; corr=Basis(LD,len(D))
    out=[]
    for ok,c in cache:
        if not ok: out.append(('old_defect',False,c)); continue
        aD=[c[i] for i in D]
        if not any(aD): out.append(('retained',True,[c[i] for i in K]));continue
        solv,b=corr.certificate(aD)
        if solv:
            delta=lin(b,old.L,old.m); repaired=[x-y for x,y in zip(c,delta)]
            assert not any(repaired[i] for i in D)
            out.append(('repaired',True,[repaired[i] for i in K]))
        else:
            y=[F(0)]*old.m
            for i,x in zip(D,b): y[i]=x
            out.append(('invalidated',False,old.solve(y)))
    return out,corr.steps,len(D)-len(corr.rows)

def run(M,T,D,n):
    M=[list(map(F,r)) for r in M];T=[list(map(F,t)) for t in T]
    start=perf_counter(); old=Basis(M,n); cache=[old.certificate(t) for t in T]; prep=perf_counter()-start
    start=perf_counter(); inc,steps,loss=withdraw(old,cache,D); update=perf_counter()-start
    S=[r for i,r in enumerate(M) if i not in D]
    start=perf_counter(); fresh=Basis(S,n); ref=[fresh.certificate(t) for t in T]; rebuild=perf_counter()-start
    assert len(old.rows)-len(fresh.rows)==loss
    assert len(old.L)==len(M)-len(old.rows) and all(not any(lin(l,M,n)) for l in old.L)
    counts={k:0 for k in ('retained','repaired','invalidated','old_defect')}
    for t,(kind,ok,c),(q,d) in zip(T,inc,ref):
        verify(S,t,ok,c);verify(S,t,q,d);assert ok==q;counts[kind]+=1
    return counts,loss,(prep,update,rebuild),(old.steps,steps,fresh.steps)

# Four outcomes under one simultaneous withdrawal.
M=[[1,0,0,0],[0,1,0,0],[0,1,0,0],[0,0,1,0]]
T=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
counts,loss,*_=run(M,T,{1,2+1},4)
assert counts==dict(retained=1,repaired=1,invalidated=1,old_defect=1) and loss==1
# Both copies individually dispensable, jointly indispensable.
M=[[1,0],[1,0]];T=[[1,0],[0,1],[0,0]]
for D,loss_expected in [(set(),0),({0},0),({1},0),({0,1},1)]:
    assert run(M,T,D,2)[1]==loss_expected
# A zero row, full withdrawal and empty original rows.
assert run([[0,0]],T,{0},2)[1]==0
assert run([],T,set(),2)[1]==0
rng=Random(20261215); totals=dict.fromkeys(counts,0); times=[0.0]*3; work=[0]*3; rank_losses={}
for i in range(120):
    n=12; r=8; m=18
    core=[[int(j==h) if h<r else rng.randint(-2,2) for h in range(n)] for j in range(r)]
    # First four core rows have no redundant support. Last four may have it.
    M=core+[lin([0]*4+[rng.randint(-2,2) for _ in range(4)],core,n) for _ in range(m-r)]
    T=[]
    for j in range(12):
        if j<8: T.append(core[j])
        elif j<10: T.append(lin([rng.randint(-2,2) for _ in core],core,n))
        else: T.append([0]*j+[1]+[0]*(n-j-1))
    D=set(rng.sample(range(m),i%7))
    c,l,ts,ws=run(M,T,D,n)
    for k in totals: totals[k]+=c[k]
    rank_losses[l]=rank_losses.get(l,0)+1
    for j in range(3): times[j]+=ts[j];work[j]+=ws[j]
assert sum(totals.values())==1440 and all(totals.values())
print(json.dumps(dict(controls=7,cases=120,targets=1440,decisions=totals,rank_loss_cases=rank_losses,seconds=dict(zip(('prepare','incremental','fresh'),times)),vector_eliminations=dict(zip(('prepare','incremental','fresh'),work))),sort_keys=True,indent=2))

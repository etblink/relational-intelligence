from fractions import Fraction as F
from random import Random
import json

# Counts vector eliminations, not wall time or scalar FLOPs.
class Basis:
    def __init__(self, n, m):
        self.n, self.m, self.rows, self.relations, self.steps = n, m, [], [], 0
    def reduce(self, v):
        v=list(map(F,v)); a=[F(0)]*self.m
        for p,r,c in self.rows:
            f=v[p]
            if f:
                v=[x-f*y for x,y in zip(v,r)]
                a=[x+f*y for x,y in zip(a,c)]
                self.steps+=1
        return v,a
    def add(self, v, i):
        r,a=self.reduce(v); c=[-x for x in a]; c[i]+=1
        p=next((j for j,x in enumerate(r) if x),None)
        if p is None:
            self.relations.append(c); return
        f=r[p]; self.rows.append((p,[x/f for x in r],[x/f for x in c]))
        self.rows.sort(key=lambda x:x[0])
    @classmethod
    def build(cls,M,n):
        b=cls(n,len(M))
        for i,v in enumerate(M):b.add(v,i)
        return b

def lin(a,M,n):return [sum((c*r[j] for c,r in zip(a,M)),F(0)) for j in range(n)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def zero(v):return not any(v)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))

def defect(b,r):
    # For a nonzero reduced target choose a nonpivot coordinate with nonzero residual.
    j=next(i for i,x in enumerate(r) if x); v=[F(0)]*b.n;v[j]=1
    for p,row,_ in reversed(b.rows):v[p]=-dot(row,v)
    return v

def verify(M,t,ok,cert):
    if ok: assert lin(cert,M,len(t))==list(t)
    else: assert all(dot(row,cert)==0 for row in M) and dot(t,cert)!=0

def full(b,t):
    r,a=b.reduce(t)
    return (True,a) if zero(r) else (False,defect(b,r))

def incremental(M,C,targets,n,k):
    old=Basis.build(M,n)
    cache=[old.reduce(t) for t,z in targets]
    # The old left-null relations are a basis, not just a sample of dependencies.
    L=old.relations
    assert len(L)==len(M)-len(old.rows)
    assert all(zero(lin(l,M,n)) for l in L)
    D=[lin(l,C,k) for l in L]
    correction=Basis.build(D,k)
    results=[]
    for (t,z),(r,a) in zip(targets,cache):
        if not zero(r):
            results.append(('old_defect',False,defect(old,r)+[F(0)]*k));continue
        delta=sub(z,lin(a,C,k))
        if zero(delta):
            results.append(('retained',True,a));continue
        rem,b=correction.reduce(delta)
        if zero(rem):
            results.append(('repaired',True,[x+y for x,y in zip(a,lin(b,L,len(M)))]));continue
        # w kills every L C. Hence Cw lies in col(M); use old pivot-row
        # equations to solve M u=-Cw, producing an explicit new kernel vector.
        w=defect(correction,rem); u=[F(0)]*n
        for p,row,c in reversed(old.rows):u[p]=-dot(lin(c,C,k),w)-dot(row,u)
        results.append(('invalidated',False,u+w))
    return old.steps,correction.steps,results

def run_case(M,C,targets,n,k):
    old_steps,inc_steps,results=incremental(M,C,targets,n,k)
    ext=[list(a)+list(b) for a,b in zip(M,C)]; ref=Basis.build(ext,n+k)
    counts={x:0 for x in ('old_defect','retained','repaired','invalidated')}
    for (t,z),(kind,ok,cert) in zip(targets,results):
        target=list(t)+list(z); expected,ref_cert=full(ref,target)
        verify(ext,target,expected,ref_cert);verify(ext,target,ok,cert)
        assert ok==expected;counts[kind]+=1
    return counts,old_steps,inc_steps,ref.steps

# Explicit four-way controls. Same old target can be retained, repaired, or invalidated.
M=[[1,0],[1,0]];C=[[0,0],[1,0]]
T=[([0,1],[0,0]),([1,0],[0,0]),([1,0],[1,0]),([1,0],[0,1])]
counts,*_=run_case(M,C,T,2,2)
assert counts==dict(old_defect=1,retained=1,repaired=1,invalidated=1)

rng=Random(20261215); totals={x:0 for x in counts}; old_cost=inc_cost=full_cost=0
for case in range(120):
    n=12;k=3;m=18;rank=8
    # Generate a rank-8 old matrix with redundant rows; keep raw rows for audit.
    core=[[int(i==j) if j<rank else rng.randint(-2,2) for j in range(n)] for i in range(rank)]
    M=core+[lin([rng.randint(-2,2) for _ in core],core,n) for _ in range(m-rank)]
    # A redundant-row correction can access 0,1,2, or 3 new directions.
    q=case%4
    C=[[rng.randint(-2,2) if j<q else 0 for j in range(k)] for _ in range(m)]
    old=Basis.build(M,n); targets=[]
    for j in range(12):
        a=[rng.randint(-2,2) for _ in M];t=lin(a,M,n);z=lin(a,C,k)
        if j%4==0: t=list(t);t[rank]+=1
        elif j%4==1: _,a0=old.reduce(t);z=lin(a0,C,k)
        elif j%4==3: z=list(z);z[(q if q<k else 0)]+=1
        targets.append((t,z))
    c,o,i,f=run_case(M,C,targets,n,k)
    for key in totals:totals[key]+=c[key]
    old_cost+=o;inc_cost+=i;full_cost+=f
assert sum(totals.values())==1440 and all(totals.values())
print(json.dumps(dict(explicit_controls=counts,synthetic_cases=120,targets=1440,decisions=totals,initial_old_eliminations=old_cost,incremental_new_eliminations=inc_cost,full_rebuild_and_target_eliminations=full_cost),sort_keys=True))

"""Exact dynamic row-basis maintenance; local synthetic L1 comparison."""
from fractions import Fraction as F
from random import Random
from time import perf_counter
import json, tracemalloc, statistics
from sympy import Matrix

SEEDS=(20261215,20261216,20261217)
STEPS=60
MAX_N,MAX_M=16,20
ZERO=F(0)
def dot(a,b): return sum((x*y for x,y in zip(a,b) if x and y),ZERO)
def unit(n,i): return [F(j==i) for j in range(n)]
def pivot(v): return next((i for i,x in enumerate(v) if x),len(v))
def sub(a,b,k): return [x-k*y for x,y in zip(a,b)]

class Basis:
    def __init__(self,n): self.n=n;self.R=[];self.U=[];self.ops=0
    def rank(self): return sum(pivot(r)<self.n for r in self.R)
    def insert(self,r,u):
        for s,v in zip(self.R,self.U):
            p=pivot(s)
            if p<self.n and r[p]:
                k=r[p];r=sub(r,s,k);u=sub(u,v,k);self.ops+=1
        p=pivot(r)
        if p<self.n:
            k=r[p];r=[x/k for x in r];u=[x/k for x in u]
        i=next((i for i,s in enumerate(self.R) if pivot(s)>p),len(self.R))
        self.R.insert(i,r);self.U.insert(i,u)
    def add(self,row):
        m=len(self.R)
        self.U=[u+[ZERO] for u in self.U]
        self.insert(list(map(F,row)),unit(m+1,m))
    def drop(self,j):
        # Last nonzero transform coefficient: later rows unaffected; earlier pivots survive.
        k=max(i for i,u in enumerate(self.U) if u[j]); r=self.R[k];u=self.U[k]
        for i in range(k):
            if self.U[i][j]:
                f=self.U[i][j]/u[j];self.R[i]=sub(self.R[i],r,f);self.U[i]=sub(self.U[i],u,f);self.ops+=1
        del self.R[k];del self.U[k]
        self.U=[v[:j]+v[j+1:] for v in self.U]
    def expand(self,col):
        old_rank=self.rank(); updated=[r+[dot(u,col)] for r,u in zip(self.R,self.U)]
        old_u=self.U;self.n+=1
        self.R=updated[:old_rank];self.U=old_u[:old_rank]
        for r,u in zip(updated[old_rank:],old_u[old_rank:]):self.insert(r,u)
    def cert(self,t):
        r=list(map(F,t));a=[ZERO]*len(self.R)
        for s,u in zip(self.R,self.U):
            p=pivot(s)
            if p<self.n and r[p]:
                f=r[p];r=sub(r,s,f);a=[x+f*y for x,y in zip(a,u)];self.ops+=1
        if not any(r):return True,a
        j=pivot(r);v=unit(self.n,j)
        for s in reversed(self.R):
            p=pivot(s)
            if p<self.n:v[p]=-dot(s,v)
        return False,v
    def size(self):return sum(map(len,self.R))+sum(map(len,self.U))
    def bits(self):return max((max(x.numerator.bit_length(),x.denominator.bit_length()) for rows in (self.R,self.U) for row in rows for x in row),default=0)

def stream(seed):
    # External deterministic stream, independent of either algorithm's answers.
    rng=Random(seed);n=8;M=[unit(n,i) for i in range(4)]
    M += [M[0][:], [ZERO]*n, [F(1),F(1)]+[ZERO]*(n-2)]
    initial=[r[:] for r in M];events=[]
    def record(op,arg):
        nonlocal n,M
        if op=='add':M.append(arg[:])
        elif op=='drop':del M[arg]
        elif op=='replace':j,row=arg;del M[j];M.append(row[:])
        elif op=='expand':M=[r+[x] for r,x in zip(M,arg)];n+=1
        targets=[] if op=='empty_targets' else [unit(n,j) for j in rng.sample(range(n),min(4,n))]+[[F(rng.randint(-2,2)) for _ in range(n)]]
        events.append((op,arg,n,[r[:] for r in M],targets))
    record('drop',0) # duplicate remains
    record('drop',3) # remaining duplicate (may still have other linear support)
    record('add',unit(n,7));record('add',[ZERO]*n);record('empty_targets',None)
    while M:record('drop',len(M)-1) # total withdrawal
    record('add',unit(n,0));record('expand',[F(1)]);record('replace',(0,unit(n,1)))
    record('precision_outside_scope',None) # flagged; exact contract unchanged
    while len(events)<STEPS:
        choices=['targets','empty_targets','precision_outside_scope']
        if len(M)<MAX_M:choices+=['add']*4
        if M:choices+=['drop']*2+['replace']*2
        if n<MAX_N:choices+=['expand']*2
        op=rng.choice(choices)
        row=lambda:[F(rng.randint(-2,2)) for _ in range(n)]
        arg=None
        if op=='add':arg=rng.choice(M)[:] if M and rng.randrange(3)==0 else row()
        elif op=='drop':arg=rng.randrange(len(M))
        elif op=='replace':arg=(rng.randrange(len(M)),row())
        elif op=='expand':arg=[F(rng.randint(-2,2)) for _ in M]
        record(op,arg)
    return initial,events

def build(M,n):
    b=Basis(n)
    for r in M:b.add(r)
    return b

def verify(b,M,n,targets,certs):
    m=len(M);assert len(b.R)==len(b.U)==m
    ps=[pivot(r) for r in b.R];assert ps==sorted(ps)
    assert len(set(p for p in ps if p<n))==b.rank()
    for p,r,u in zip(ps,b.R,b.U):
        assert len(u)==m and len(r)==n and (p==n or r[p]==1)
        assert r==[dot(u,[s[j] for s in M]) for j in range(n)]
    # Separate exact SymPy rank check; U invertible certifies complete dependency basis.
    assert (Matrix(b.U).rank() if m else 0)==m
    assert (Matrix(M).rank() if m else 0)==b.rank()
    for t,(ok,v) in zip(targets,certs):
        if ok:assert len(v)==m and [dot(v,[r[j] for r in M]) for j in range(n)]==t
        else:assert len(v)==n and all(dot(r,v)==0 for r in M) and dot(t,v)!=0

def run(data,dynamic,check=False):
    initial,events=data; b=build(initial,8);ops=0;peak_slots=b.size();bits=b.bits();out=[];losses=0
    for op,arg,n,M,T in events:
        if dynamic:
            if op=='add':b.add(arg)
            elif op=='drop':b.drop(arg)
            elif op=='replace':b.drop(arg[0]);b.add(arg[1])
            elif op=='expand':b.expand(arg)
        else:
            ops+=b.ops;b=build(M,n)
        certs=[b.cert(t) for t in T]
        if check:verify(b,M,n,T,certs)
        out.append([ok for ok,_ in certs]);peak_slots=max(peak_slots,b.size());bits=max(bits,b.bits())
    return dict(out=out,ops=ops+b.ops,slots=peak_slots,bits=bits)

def main():
    results=[]
    for seed in SEEDS:
        data=stream(seed); a=run(data,False,True);b=run(data,True,True);assert a['out']==b['out']
        times={False:[],True:[]};mem={}
        for rep in range(3):
            for mode in (False,True) if rep%2==0 else (True,False):
                start=perf_counter();run(data,mode);times[mode].append(perf_counter()-start)
        for mode in (False,True):
            tracemalloc.start();run(data,mode);mem[mode]=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
        decisions=sum(map(len,a['out']));positive=sum(sum(x) for x in a['out'])
        results.append(dict(seed=seed,events=len(data[1]),decisions=decisions,positive=positive,negative=decisions-positive,operations={op:sum(e[0]==op for e in data[1]) for op in sorted(set(e[0] for e in data[1]))},fresh={k:v for k,v in a.items() if k!='out'}|{'median_s':statistics.median(times[False]),'peak_bytes':mem[False]},dynamic={k:v for k,v in b.items() if k!='out'}|{'median_s':statistics.median(times[True]),'peak_bytes':mem[True]}))
    print(json.dumps(results,indent=2))
if __name__=='__main__':main()

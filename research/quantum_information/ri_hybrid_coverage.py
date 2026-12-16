"""Bounded retained serialized cache, not a process memory bound."""
from fractions import Fraction as F
from random import Random
from time import perf_counter
import json, statistics, tracemalloc
from ri_repeated_coverage import build, verify, unit

SEEDS=(20261221,20261222,20261223,20261224)
BUDGET=2200
STEPS=64
STRUCT={'add','drop','replace','expand'}

def encoded(b):
    return json.dumps([b.n, [[str(x) for x in r] for r in b.R],
                       [[str(x) for x in r] for r in b.U]],separators=(',',':')).encode('ascii')

def stream(seed):
    rng=Random(seed); n=8; dense=seed%2==0
    def row(): return [F(rng.randint(-7 if dense else -2,7 if dense else 2)) for _ in range(n)]
    M=[unit(n,j) for j in range(4)]; M += [r[:] for r in M]; initial=[r[:] for r in M]; events=[]
    for i in range(STEPS):
        choices=['targets']*3+['add']*3+['drop']*2+['replace']*2+['expand']
        if i<12: op='add'
        else: op=rng.choice(choices)
        if op=='add' and len(M)>=20:op='replace'
        if op in ('drop','replace') and not M:op='add'
        if op=='expand' and n>=12:op='targets'
        arg=None
        if op=='add':
            if dense and M and i%3!=0:
                a=[rng.randint(-13,13) for _ in M];arg=[sum((c*r[j] for c,r in zip(a,M)),F(0)) for j in range(n)]
            else:arg=row()
            M.append(arg[:])
        elif op=='drop':arg=rng.randrange(len(M));del M[arg]
        elif op=='replace':arg=(rng.randrange(len(M)),row());del M[arg[0]];M.append(arg[1][:])
        elif op=='expand':arg=[F(rng.randint(-3,3)) for _ in M];M=[r+[x] for r,x in zip(M,arg)];n+=1
        T=[unit(n,j) for j in rng.sample(range(n),3)]+[row()]
        events.append((op,arg,n,[r[:] for r in M],T))
    return initial,events

def advance(b,op,arg):
    if op=='add':b.add(arg)
    elif op=='drop':b.drop(arg)
    elif op=='replace':b.drop(arg[0]);b.add(arg[1])
    elif op=='expand':b.expand(arg)

def run(data,mode,check=False):
    initial,events=data; b=build(initial,8); ops=0; builds=1; evictions=0; attempts=0; out=[]; peak=0; workpeak=0; maxbits=0
    bounded=mode in ('budget_rebuild','hybrid')
    def keep(b):
        return not bounded or len(encoded(b))<=BUDGET
    if keep(b):peak=len(encoded(b))
    else:ops+=b.ops;b=None;evictions+=1
    for op,arg,n,M,T in events:
        rebuilt_last=b is None or (mode in ('event_rebuild','budget_rebuild') and op in STRUCT)
        if b is None or (mode in ('event_rebuild','budget_rebuild') and op in STRUCT):
            if b is not None:ops+=b.ops
            b=build(M,n);builds+=1
        else:advance(b,op,arg)
        size=len(encoded(b));workpeak=max(workpeak,size)
        if mode=='hybrid' and size>BUDGET and op in STRUCT:
            # Try one canonical rebuild only if the basis was incrementally updated.
            # On a cache miss the just-built basis is already canonical.
            if not rebuilt_last:
                attempts+=1;ops+=b.ops;b=build(M,n);builds+=1;size=len(encoded(b));workpeak=max(workpeak,size)
        certs=[b.cert(t) for t in T]
        if check:verify(b,M,n,T,certs)
        out.extend(ok for ok,_ in certs);maxbits=max(maxbits,b.bits())
        if keep(b):peak=max(peak,len(encoded(b)))
        else:ops+=b.ops;b=None;evictions+=1
        if bounded:assert b is None or len(encoded(b))<=BUDGET
    return dict(out=out,ops=ops+(b.ops if b else 0),builds=builds,evictions=evictions,attempts=attempts,retained_peak=peak,working_encoded_peak=workpeak,maxbits=maxbits)

def main():
    modes=('event_rebuild','dynamic','budget_rebuild','hybrid');results=[]
    for seed in SEEDS:
        data=stream(seed); records={m:run(data,m,True) for m in modes}
        assert all(v['out']==records[modes[0]]['out'] for v in records.values())
        times={m:[] for m in modes}
        for rep in range(3):
            for mode in (modes if rep%2==0 else modes[::-1]):
                s=perf_counter();run(data,mode);times[mode].append(perf_counter()-s)
        result={'seed':seed,'events':len(data[1]),'targets':len(records[modes[0]]['out']),'positive':sum(records[modes[0]]['out'])}
        for mode in modes:
            tracemalloc.start();run(data,mode);mem=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
            result[mode]={k:v for k,v in records[mode].items() if k!='out'}|{'median_ms':1000*statistics.median(times[mode]),'peak_bytes':mem}
        results.append(result)
    print(json.dumps(results,indent=2))
if __name__=='__main__':main()

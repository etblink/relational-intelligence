from itertools import combinations

# Gaussian integer coefficients represented exactly for these small integers.
def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items(): out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}
def scale(p,s): return {k:s*v for k,v in p.items() if s*v}
def mul(p,q):
    out={}
    for a,x in p.items():
        for b,y in q.items():
            n=0; t=a
            while t:
                low=t&-t; n+=(b&(low-1)).bit_count(); t^=low
            k=a^b;out[k]=out.get(k,0)+(-1)**n*x*y
    return {k:v for k,v in out.items() if v}
def adj(p):return {k:v.conjugate()*(-1)**(k.bit_count()*(k.bit_count()-1)//2) for k,v in p.items()}
def pair(a,b,j):return {(1<<(3*a+j)) | (1<<(3*b+j)):1j}
def qpair(a,b):
    h=[pair(a,b,j) for j in range(3)];A=add(*h);Q=mul(mul(h[0],h[1]),h[2]);
    assert scale(Q,6)==add(mul(mul(A,A),A),scale(A,-7))
    assert adj(Q)==Q and mul(Q,Q)==I
    return Q
I={0:1}; X=add(*(pair(0,1,j) for j in range(3))); X2=mul(X,X)
Qpair={(a,b):qpair(a,b) for a,b in combinations([0,*range(2,16)],2)}
seen=set(); counts={}; degree6={}; pair_checks=0
for r in range(1,8):
    count=0
    for B in combinations(range(2,16),2*r-1):
        blocks=(0,*B);Q=I
        for a,b in zip(blocks[::2],blocks[1::2]):Q=mul(Q,Qpair[(a,b)])
        assert adj(Q)==Q and mul(Q,Q)==I and not add(mul(Q,X),mul(X,Q))
        y=scale(mul(Q,X),1j)
        assert adj(y)==y and mul(y,y)==X2 and len(y)==3 and all(k.bit_count()==6*r for k in y)
        assert mul(y,y).get(0)==3 and not mul(X,y).get(0,0)
        assert mul(mul(add(I,scale(Q,1j)),X),add(I,scale(Q,-1j)))==scale(y,2)
        assert not (seen & y.keys());seen.update(y)
        if r==1:degree6[B[0]]=y
        count+=1
    counts[6*r]=count
for b,d in combinations(degree6,2):
    assert not add(mul(degree6[b],degree6[d]),mul(degree6[d],degree6[b]));pair_checks+=1
paths=[]
for hidden in [None,*degree6]:
    candidates=[None,*degree6];sizes=[]
    while len(candidates)>1:
        pool=[b for b in candidates if b is not None][:len(candidates)//2];sizes.append(len(pool))
        candidates=pool if hidden in pool else [b for b in candidates if b not in pool]
    assert candidates==[hidden];paths.append(sizes)
assert sum(counts.values())==8192 and len(seen)==24576
print(dict(pair_polynomials=len(Qpair),degree_counts=counts,total_candidates=sum(counts.values()),distinct_words=len(seen),degree6_pair_checks=pair_checks,tree_paths=len(paths),max_queries=max(map(len,paths)),largest_pool=max(max(p) for p in paths),max_memberships=max(map(sum,paths))))

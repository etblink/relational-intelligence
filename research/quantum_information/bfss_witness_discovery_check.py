from itertools import combinations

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
            n=sum((b&((1<<j)-1)).bit_count() for j in range(48) if a>>j&1)
            k=a^b;out[k]=out.get(k,0)+(-1)**n*x*y
    return {k:v for k,v in out.items() if v}
def adj(p):return {k:v.conjugate()*(-1)**(k.bit_count()*(k.bit_count()-1)//2) for k,v in p.items()}
def pair(a,b,j):return { (1<<(3*a+j)) | (1<<(3*b+j)):1j }
I={0:1}; X=add(*(pair(0,1,j) for j in range(3))); X2=mul(X,X)
Y={}
for b in range(2,16):
    h=[pair(0,b,j) for j in range(3)];Q=mul(mul(h[0],h[1]),h[2]);A=add(*h)
    assert scale(Q,6)==add(mul(mul(A,A),A),scale(A,-7))
    assert adj(Q)==Q and mul(Q,Q)==I and not add(mul(Q,X),mul(X,Q))
    y=scale(mul(Q,X),1j);Y[b]=y
    assert adj(y)==y and mul(y,y)==X2 and all(k.bit_count()==6 for k in y)
    assert mul(y,y).get(0)==3 and not mul(X,y).get(0,0)
    assert mul(mul(add(I,scale(Q,1j)),X),add(I,scale(Q,-1j)))==scale(y,2)
for b,d in combinations(Y,2):
    assert not (Y[b].keys() & Y[d].keys())
    assert not add(mul(Y[b],Y[d]),mul(Y[d],Y[b]))
    assert not mul(Y[b],Y[d]).get(0,0)
def search(hidden):
    candidates=[None,*Y]; sizes=[]
    while len(candidates)>1:
        pool=[b for b in candidates if b is not None][:len(candidates)//2]
        sizes.append(len(pool))
        candidates=pool if hidden in pool else [b for b in candidates if b not in pool]
    assert candidates==[hidden]
    return sizes
paths=[search(b) for b in [None,*Y]]
print(dict(candidates=len(Y),pair_checks=len(list(combinations(Y,2))),distinct_degree_six_words=len(set().union(*(y.keys() for y in Y.values()))),hypotheses=len(paths),worst_binary_queries=max(map(len,paths)),largest_pool=max(max(p) for p in paths),worst_total_pool_memberships=max(map(sum,paths))))

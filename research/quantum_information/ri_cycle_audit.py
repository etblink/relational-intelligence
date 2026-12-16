"""Exact bounded additive relative-coordinate constraints; RI L1."""
from itertools import combinations, product
from random import Random
from collections import Counter
import json

N=4; EDGES=list(combinations(range(N),2)); SEEDS=(20270115,20270116)

def closure(edges,n=N):
    d=[[0 if i==j else None for j in range(n)] for i in range(n)]
    for i,j,l,u in edges:
        for a,b,w in [(i,j,u),(j,i,-l)]:
            d[a][b]=w if d[a][b] is None else min(w,d[a][b])
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] is not None and d[k][j] is not None:
                    w=d[i][k]+d[k][j]
                    if d[i][j] is None or w<d[i][j]:d[i][j]=w
    return None if any(d[i][i]<0 for i in range(n)) else d

def bounds(d,i,j):
    if d is None:return None
    return (None if d[j][i] is None else -d[j][i],d[i][j])

def cycle_oracle(edges,n=N):
    # Independently enumerate every simple directed cycle (including length two).
    from itertools import permutations
    arcs={}
    for i,j,l,u in edges:
        for a,b,w in ((i,j,u),(j,i,-l)):
            arcs[a,b]=min(arcs.get((a,b),w),w)
    for k in range(2,n+1):
        for p in permutations(range(n),k):
            if p[0]!=min(p):continue
            pairs=list(zip(p,p[1:]+p[:1]))
            if all(e in arcs for e in pairs) and sum(arcs[e] for e in pairs)<0:return False
    return True

def tree_plus(edges):
    # Individual fundamental-cycle consistency using a fixed spanning tree.
    # Necessary but not sufficient for simultaneous interval consistency.
    parent=list(range(N))
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    tree=[]; extra=[]
    for e in edges:
        a,b,*_=e;x,y=root(a),root(b)
        if x!=y:parent[x]=y;tree.append(e)
        else:extra.append(e)
    return all(closure(tree+[e]) is not None for e in extra)

def exhaustive(edges):
    # All edges integer; on connected n=4 graph the anchored values lie
    # within +/- (n-1)*max endpoint magnitude. Enumerate all integer points.
    cap=(N-1)*max([abs(x) for _,_,l,u in edges for x in (l,u)]+[0])
    candidates=[]
    for rest in product(range(-cap,cap+1),repeat=N-1):
        p=(0,)+rest
        if all(l<=p[j]-p[i]<=u for i,j,l,u in edges):candidates.append(p)
    return candidates

def controls():
    # exact tree, disconnected graph, exact contradictory cycle
    assert bounds(closure([(0,1,2,2),(1,2,-1,-1)]),0,2)==(1,1)
    assert bounds(closure([(0,1,2,2)]),0,3)==(None,None)
    assert closure([(0,1,0,0),(1,2,0,0),(0,2,1,1)]) is None
    # Two individually feasible fundamental cycles require opposite values
    # of the same uncertain tree edge. Joint closure detects the conflict.
    e=[(0,1,0,1),(0,2,0,0),(0,3,0,0),(1,2,0,0),(1,3,-1,-1)]
    assert tree_plus(e) and closure(e) is None and not cycle_oracle(e)
    # Jointly feasible chord tightens a previously uncertain prediction.
    t=[(0,1,-1,1),(1,2,-1,1),(2,3,0,0)]
    assert bounds(closure(t),0,2)==(-2,2)
    assert bounds(closure(t+[(0,2,1,1)]),0,2)==(1,1)
    # Reflected directed interval and duplicate observation.
    assert bounds(closure([(1,0,-2,-1),(0,1,0,2)]),0,1)==(1,2)

def main():
    controls();streams=[]
    for seed in SEEDS:
        rng=Random(seed);counts=Counter()
        for k in range(40):
            # A connected random tree, plus 1-3 chords. All endpoints within [-4,4].
            order=list(range(N));rng.shuffle(order);tree=[]
            for j in range(1,N):tree.append(tuple(sorted((order[j],rng.choice(order[:j])))))
            more=[e for e in EDGES if e not in tree];rng.shuffle(more)
            chosen=tree+more[:1+k%3];v=[rng.randint(-1,1) for _ in range(N)]
            edges=[]
            for i,j in chosen:
                center=v[j]-v[i]+rng.randint(-1,1);err=rng.randrange(2)
                edges.append((i,j,center-err,center+err))
            d=closure(edges);oracle=exhaustive(edges)
            assert (d is not None)==bool(oracle)==cycle_oracle(edges)
            counts['cases']+=1;counts['feasible']+=bool(oracle)
            counts['individually_pass_joint_fail']+=d is None and tree_plus(edges)
            if d is None:continue
            base=closure(edges[:3]);assert base is not None
            counts['integer_witnesses']+=len(oracle)
            for i,j in EDGES:
                exact=(min(p[j]-p[i] for p in oracle),max(p[j]-p[i] for p in oracle))
                assert bounds(d,i,j)==exact
                lo,hi=bounds(base,i,j);a,b=exact
                assert lo<=a<=b<=hi
                counts['target_checks']+=1;counts['strict_tightening']+=(lo,hi)!=exact
                counts['point_targets']+=a==b
                counts['tree_width']+=hi-lo;counts['full_width']+=b-a
        streams.append(dict(seed=seed,counts=dict(counts)))
    print(json.dumps(dict(controls=6,streams=streams),indent=2))
if __name__=='__main__':main()

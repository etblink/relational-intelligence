"""Exact finite calibration study on the existing continued-inquiry root."""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import product
import json

MASK, PASSED = 0x46fe, 0x0298
STAGES = ((), (0,3), (0,3,1), (0,3,1,2))

def member(x):
    a = len({(x>>i)&15 for i in (0,4,8,12)})
    b = len({(x>>i)&0x1111 for i in range(4)})
    return min(a,b)<=2 and max(a,b)<=3

def pair(x): return 2*((x>>8)&1)+((x>>11)&1)
def report(f,p): return (f>>p)&1
def unequal(p): return p in (1,2)
TABLES = tuple(x for x in range(65536) if x&MASK==PASSED)
P = tuple(x for x in TABLES if member(x))
assert len(TABLES)==64 and len(P)==4 and all(not unequal(pair(x)) for x in P)
assert Counter(map(pair,TABLES))=={0:16,1:16,2:16,3:16}
# Keep actual full table as the third coordinate, not only its pair.
WORLDS=tuple((f,g,x) for f,g in product(range(16),repeat=2) for x in TABLES)

def response(w,j): return report(w[j],pair(w[2]))
def split(S,j): return tuple(tuple(w for w in S if response(w,j)==v) for v in (0,1))
def certified(S): return bool(S) and all(unequal(pair(w[2])) for w in S)
def cost(j): return int(j==0)

def solve(S,available,cap,b,greedy=False):
    if not S: return (0,0,(-1,))
    if certified(S): return (b*len(S),0,(-1,))
    best=(0,0,(-1,)); immediate_best=0
    for j in available:
        if cost(j)>cap: continue
        children=split(S,j)
        immediate=b*sum(len(t) for t in children if certified(t))-len(S)
        if greedy and immediate<=immediate_best: continue
        left,right=(solve(t,tuple(k for k in available if k!=j),cap-cost(j),b,greedy) for t in children)
        cand=(left[0]+right[0]-len(S),left[1]+right[1]+len(S),(j,left[2],right[2]))
        if greedy or (cand[0],-cand[1])>(best[0],-best[1]):
            best=cand; immediate_best=immediate
    return best

def evaluate(S,tree,cap,b):
    # Replay each actual world, updating the compatible-world set for its replies.
    paths={}
    def walk(T,node,seen,burden):
        if not T: return
        j=node[0]
        if j==-1:
            hit=certified(T)
            for w in T:
                assert w not in paths and (not hit or unequal(pair(w[2])))
                paths[w]=(int(hit),len(seen),burden)
            return
        assert j not in seen and burden+cost(j)<=cap
        for child,sub in zip(split(T,j),node[1:]): walk(child,sub,seen+(j,),burden+cost(j))
    walk(S,tree,(),0)
    assert len(paths)==len(S)
    h,q,d=map(sum,zip(*paths.values()))
    return h,q,d,b*h-q

def reference(S,cap,b):
    # Enumerate every depth-two tree, independently compute each leaf's
    # certificate by membership of equal-pair worlds, not solve().
    trees=[(-1,)]
    for j in (0,1):
        if cost(j)>cap: continue
        k=1-j
        arms=[(-1,)]
        if cost(j)+cost(k)<=cap: arms.append((k,(-1,),(-1,)))
        trees.extend((j,l,r) for l,r in product(arms,repeat=2))
    best=None
    for t in trees:
        leaves=defaultdict(list); charges=0
        for w in S:
            node=t; trace=()
            while node[0]!=-1:
                j=node[0]; v=response(w,j); trace+=(j,v); node=node[1+v]
                charges+=1
            leaves[trace].append(w)
        hits=sum(len(L) for L in leaves.values() if not any(pair(w[2]) in (0,3) for w in L))
        score=(b*hits-charges,-charges)
        if best is None or score>best: best=score
    return best[0],-best[1]

def run():
    rows=[]; checks=0
    for stage in STAGES:
        groups=defaultdict(list)
        for w in WORLDS:
            groups[tuple(report(w[j],p) for p in stage for j in (0,1))].append(w)
        for cap,b in product((0,1),(4,8)):
            total={name:Counter() for name in ('optimal','greedy')}
            for L in groups.values():
                S=tuple(L)
                for name in total:
                    net,q,tree=solve(S,(0,1),cap,b,name=='greedy')
                    hits,queries,burden,actual_net=evaluate(S,tree,cap,b)
                    assert (net,q)==(actual_net,queries)
                    if name=='optimal':
                        assert (net,q)==reference(S,cap,b)
                        opt=net; checks+=1
                    else: assert net<=opt
                    total[name].update(hits=hits,queries=queries,burden=burden,net=net)
                    total[name][f'first_{tree[0]}']+=len(S)
                    if net>0: total[name]['positive_groups']+=1
            rows.append(dict(stage=list(stage),groups=len(groups),cap=cap,reward=b,**{k:dict(v) for k,v in total.items()}))
    # Both equal calibrations leave parity and constant zero indistinguishable.
    assert [report(6,p) for p in (0,3)]==[report(0,p) for p in (0,3)]
    assert report(6,1)==1 and report(0,1)==0
    # A drift at equal pair 00 creates a false mismatch certificate if one
    # wrongly continues to rely on the calibrated constant-zero channel.
    assert report(1,0)==1
    print(json.dumps(dict(worlds=len(WORLDS),unequal_worlds=sum(unequal(pair(w[2])) for w in WORLDS),source_tables=[f'{x:04x}' for x in P],checks=checks,rows=rows),indent=2))

if __name__=='__main__': run()

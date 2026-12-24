# Standalone finite reconstruction of Aster inquiry policy.
from itertools import combinations
from functools import lru_cache
import json
PAIRS=list(combinations(range(5),2))
def partitions(p=(0,)):
    if len(p)==5:
        yield p
    else:
        for j in range(max(p)+2):
            yield from partitions(p+(j,))
PARTS=list(partitions())
def worlds(reports,xyz):
    return tuple((p,l,q) for p in PARTS
        if all(p[i]!=p[j] or reports[i]==reports[j] for i,j in PAIRS)
        for l in (0,1)
        if len({p[i] for i in range(5) if int(reports[i])!=l})<=1
        and (not l or xyz=="000")
        for q in ((0,) if l else (0,1)))
def compare(reports,xyz,stage,truth,access=True,costs=None):
    costs=costs or {p:1 for p in PAIRS}
    def values(w):
        return frozenset("S" if stage!="withdraw_count" and q==0 else "G" for p,l,q in w)
    def terminal(w):
        return all(values(tuple(z for z in w if z[0]==p))==values(w) for p in {z[0] for z in w})
    def split(w,p):
        i,j=p
        return tuple(tuple(z for z in w if (z[0][i]==z[0][j])==b) for b in (False,True))
    def choices(w):
        return [(p,a,b) for p in PAIRS for a,b in [split(w,p)] if a and b]
    def greedy(w):
        if terminal(w): return None
        return min(choices(w),key=lambda t:(-sum(len(a) for a in t[1:] if len(values(a))==1),t[0]))[0]
    @lru_cache(None)
    def opt(w):
        if terminal(w): return 0,None
        return min((costs[p]+max(opt(a)[0],opt(b)[0]),p) for p,a,b in choices(w))
    @lru_cache(None)
    def worst(w):
        p=greedy(w)
        return 0 if p is None else costs[p]+max(map(worst,split(w,p)))
    initial=worlds(reports,xyz)
    def run(policy):
        w=initial; cost=0; n=0
        while access:
            p=policy(w)
            if p is None: break
            i,j=p
            w=split(w,p)[truth[i]==truth[j]]
            cost+=costs[p]; n+=1
        return [n,cost,sorted(values(w))]
    return dict(greedy=run(greedy),optimal=run(lambda w:opt(w)[1]),worst_greedy=worst(initial) if access else None,worst_optimal=opt(initial)[0] if access else None)
CASES=[
("verified_old","11111","000","now",(0,1,2,3,4),True),
("false_majority","11100","000","now",(0,0,0,1,2),True),
("shared_origin","11111","000","now",(0,0,0,0,0),True),
("companion_excludes_old","00000","001","now",(0,1,2,3,4),True),
("count_withdrawn","11111","000","withdraw_count",(0,1,2,3,4),True),
("scan_replaced","11111","000","replace_scan",(0,1,2,3,4),True),
("access_unavailable","11111","000","now",(0,1,2,3,4),False)]
if __name__=="__main__":
    assert len(PARTS)==52
    print(json.dumps({name:compare(*args) for name,*args in CASES},indent=2))
    print(json.dumps(compare(*CASES[0][1:],costs={p:10 if p==(0,1) else 1 for p in PAIRS}),indent=2))

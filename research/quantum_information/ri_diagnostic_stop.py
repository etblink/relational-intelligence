"""Costed decision and model audit, exact finite synthetic GF(2) replay."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random
import json

N=5; ALL=range(1<<N); FULL=(1<<(1<<N))-1
SEEDS=(20270113,20270114); CASES=40
MODES=('stop','family','audit','fixed','myopic','adaptive')

def dot(a,b):return (a&b).bit_count()%2

def span(rows):
    s={0}
    for r in rows:
        if r not in s:s|={x^r for x in s}
    return s

def dim(s):return len(s).bit_length()-1

def bits(mask):return (t for t in ALL if mask>>t&1)

class Problem:
    def __init__(self,t0,K,lib,B,z):
        self.H={t0^k for k in K}; self.lib=lib; self.B=B; self.z=z
        self.ones=[sum(1<<t for t in ALL if dot(t,q)) for q,c in lib]
        self.w=[3*(32-len(self.H)) if t in self.H else len(self.H) for t in ALL]
        self.shift=[(32-len(self.H)) if t in self.H else 3*len(self.H) for t in ALL]
        self.D=sum(self.w);assert self.D==sum(self.shift)
        self.orth={q for q in ALL if all(not dot(q,k) for k in K)}
        self.ids=[ids for j in range(len(lib)+1) for ids in combinations(range(len(lib)),j) if self.cost(ids)<=B]
    def cost(self,ids):return sum(self.lib[i][1] for i in ids)
    def losses(self,t,a,b):
        # a: defer/use/withhold; b: abstain/predict zero/predict one.
        return (4 if a==0 else 12*(t not in self.H) if a==1 else 8*(t in self.H))+(3 if b==0 else 8*(dot(t,self.z)!=b-1))
    def solve(self):
        @lru_cache(None)
        def mass(mask):return sum(self.w[t] for t in bits(mask))
        @lru_cache(None)
        def terminal(mask):
            return min((sum(self.w[t]*self.losses(t,a,b) for t in bits(mask)),a,b) for a in range(3) for b in range(3))
        def split(mask,i):return mask&~self.ones[i],mask&self.ones[i]
        @lru_cache(None)
        def bell(mask,remaining,budget):
            best=(terminal(mask)[0],-1)
            for i,(_,c) in enumerate(self.lib):
                if not (remaining>>i&1) or c>budget:continue
                a,b=split(mask,i)
                if not a or not b:continue
                rem=remaining^(1<<i)
                v=c*mass(mask)+bell(a,rem,budget-c)[0]+bell(b,rem,budget-c)[0]
                best=min(best,(v,i))
            return best
        def greedy(mask,remaining,budget):
            best=(terminal(mask)[0],-1)
            for i,(_,c) in enumerate(self.lib):
                if not (remaining>>i&1) or c>budget:continue
                a,b=split(mask,i)
                if a and b:best=min(best,(c*mass(mask)+terminal(a)[0]+terminal(b)[0],i))
            return best[1]
        def fixed_score(ids):
            groups=[FULL]
            for i in ids:groups=[g for m in groups for g in split(m,i) if g]
            return self.cost(ids)*self.D+sum(terminal(g)[0] for g in groups)
        def ranks(ids):
            s=span(self.lib[i][0] for i in ids);d=dim(s&self.orth);return dim(s)-d,d,dim(s)
        family=min(self.ids,key=lambda ids:(-ranks(ids)[0],self.cost(ids),-ranks(ids)[1],ids))
        audit=min(self.ids,key=lambda ids:(-ranks(ids)[1],-ranks(ids)[2],self.cost(ids),ids))
        fixed=min(self.ids,key=lambda ids:(fixed_score(ids),self.cost(ids),ids))
        remaining=(1<<len(self.lib))-1
        optimal=bell(FULL,remaining,self.B)[0]
        results={}
        for mode in MODES:
            counts=Counter();fixed_ids={'stop':(),'family':family,'audit':audit,'fixed':fixed}.get(mode)
            for t in ALL:
                mask=FULL;rem=remaining;budget=self.B;cost=0;queries=0
                if fixed_ids is not None:
                    for i in fixed_ids:
                        mask=split(mask,i)[dot(t,self.lib[i][0])];cost+=self.lib[i][1];queries+=1
                else:
                    while True:
                        i=greedy(mask,rem,budget) if mode=='myopic' else bell(mask,rem,budget)[1]
                        if i<0:break
                        c=self.lib[i][1];mask=split(mask,i)[dot(t,self.lib[i][0])];rem^=1<<i;budget-=c;cost+=c;queries+=1
                assert cost<=self.B and mask>>t&1
                _,a,b=terminal(mask)
                # Independent direct enumeration of response-compatible hypotheses.
                chosen=fixed_ids if fixed_ids is not None else tuple(i for i in range(len(self.lib)) if not (rem>>i&1))
                compatible=[u for u in ALL if all(dot(u,self.lib[i][0])==dot(t,self.lib[i][0]) for i in chosen)]
                assert mask==sum(1<<u for u in compatible)
                assert terminal(mask)[0]==min(sum(self.w[u]*self.losses(u,x,y) for u in compatible) for x in range(3) for y in range(3))
                l=self.losses(t,a,b)
                for env,weights in [('prior',self.w),('shift',self.shift)]:
                    w=weights[t];counts[env+'_loss']+=w*(l+cost);counts[env+'_acq']+=w*cost
                    counts[env+'_terminal']+=w*l;counts[env+'_queries']+=w*queries
                    counts[env+'_false_use']+=w*(a==1 and t not in self.H)
                    counts[env+'_family_defer']+=w*(a==0)
                    counts[env+'_target_abstain']+=w*(b==0)
                    counts[env+'_wrong_target']+=w*(b!=0 and dot(t,self.z)!=b-1)
                    counts[env+'_reject_certificate']+=w*not_in_family(mask,self.H)
            assert counts['prior_loss']>=optimal
            if mode=='adaptive':assert counts['prior_loss']==optimal
            if fixed_ids is not None:assert counts['prior_loss']==fixed_score(fixed_ids)
            results[mode]=counts
        assert results['fixed']['prior_loss']<=min(results[m]['prior_loss'] for m in ('stop','family','audit'))
        assert results['myopic']['prior_loss']<=results['stop']['prior_loss']
        return results,self.D,bell.cache_info().currsize

def not_in_family(mask,H):return not any(mask>>t&1 for t in H)

def controls():
    # Empty library: all policies equal, no cost.
    r,D,_=Problem(0,span([1]),[],0,1).solve();assert len({v['prior_loss'] for v in r.values()})==1
    # Complementary probes: each individually compatible, together can refute H.
    r,D,_=Problem(0,span([3]),[(1,1),(2,1)],2,3).solve()
    assert r['audit']['prior_reject_certificate']>0 and r['family']['prior_reject_certificate']==0
    # Free-standing target probe available, enough to resolve the target exactly.
    r,D,_=Problem(0,span([1]),[(1,1)],1,1).solve();assert r['fixed']['prior_loss']<r['stop']['prior_loss']
    # Too expensive: all policies stop.
    r,D,_=Problem(0,span([1]),[(2,3)],2,2).solve();assert len({v['prior_loss'] for v in r.values()})==1

def main():
    controls();out=[]
    from fractions import Fraction
    for seed in SEEDS:
        rng=Random(seed);tot={m:Counter() for m in MODES};cmp=Counter();states=0
        for i in range(CASES):
            K={0}
            while dim(K)<2+i%2:K=span((*K,rng.randrange(1,32)))
            t0=rng.randrange(32);lib=[(q,rng.randint(1,3)) for q in rng.sample(range(1,32),7)];z=rng.randrange(1,32)
            r,D,n=Problem(t0,K,lib,3+i%4,z).solve();states+=n
            for m,v in r.items():tot[m].update({k:Fraction(x,D) for k,x in v.items()})
            for m in MODES[:-1]:cmp['adaptive_strict_vs_'+m]+=r['adaptive']['prior_loss']<r[m]['prior_loss']
            cmp['adaptive_shift_worse_than_fixed']+=r['adaptive']['shift_loss']>r['fixed']['shift_loss']
        out.append(dict(seed=seed,cases=CASES,dp_states=states,totals={m:{k:str(v) for k,v in c.items()} for m,c in tot.items()},comparisons=cmp))
    print(json.dumps(dict(controls=4,streams=out),indent=2))
if __name__=='__main__':main()

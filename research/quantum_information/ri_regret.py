"""Fixed-family robust memory choice; exact rational risk numerators."""
from ri_revision_learning import profile, risk, choose, learned, evaluate, key, dim, stream
from random import Random
from collections import Counter
import json

SEEDS=(20270109,20270110)
HISTORY=(20270209,20270210)
ENDPOINTS=((6,1,1),(1,6,1))
OUTSIDE=(1,1,6)
MID=(7,7,2)  # denominator 16


def robust(records, history):
    empirical=tuple(1+history.count(j) for j in range(3))
    best=[min(risk(r,p) for r in records.values()) for p in ENDPOINTS]
    worst=lambda w:max(risk(records[w],p)-v for p,v in zip(ENDPOINTS,best))
    minimax=lambda w:max(risk(records[w],p) for p in ENDPOINTS)
    regret=min(records,key=lambda w:(worst(w),risk(records[w],empirical),key(w)))
    mm=min(records,key=lambda w:(minimax(w),risk(records[w],empirical),key(w)))
    assert worst(regret)<=min(worst(w) for w in records)
    assert minimax(mm)<=min(minimax(w) for w in records)
    # Convex-hull bound: exact integer mixture weights with denominator 64.
    for t in range(9):
        p=tuple(t*a+(8-t)*b for a,b in zip(*ENDPOINTS))
        opt=min(risk(r,p) for r in records.values())
        assert risk(records[regret],p)-opt<=8*worst(regret)
    return regret,mm,worst


def control():
    # Abstract loss profiles, not claimed realizable by the GF(2) generator.
    a,b,c=frozenset((0,1)),frozenset((0,2)),frozenset((0,3))
    records={a:(0,None,0),b:(None,0,0),c:(3,3,None)}
    r,m,worst=robust(records,[0]*16)
    assert r==m==c and worst(c)==21
    assert risk(records[c],OUTSIDE)>risk(records[a],OUTSIDE)


def main():
    control();out=[]
    for si,(seed,hs) in enumerate(zip(SEEDS,HISTORY)):
        rng=Random(hs);stable=ENDPOINTS[si];shift=ENDPOINTS[1-si]
        envs={'stable':stable,'reverse':shift,'mid':MID,'outside':OUTSIDE}
        totals={e:{m:Counter() for m in ('present','uniform','empirical','regret','minimax','oracle')} for e in envs}
        worsts=Counter();comparisons=Counter();n=0
        for args in stream(seed):
            records=profile(*args);n+=1
            hist=rng.choices(range(3),weights=stable,k=16)
            reg,mm,worst=robust(records,hist)
            methods={'present':min(records,key=key),'uniform':choose(records,(1,1,1)),'empirical':learned(records,hist),'regret':reg,'minimax':mm}
            for m,w in methods.items():worsts[m]+=worst(w)
            comparisons['regret_strictly_reduces_worst_vs_empirical']+=worst(reg)<worst(methods['empirical'])
            comparisons['regret_strictly_reduces_worst_vs_uniform']+=worst(reg)<worst(methods['uniform'])
            for e,p in envs.items():
                tests=rng.choices(range(3),weights=p,k=16)
                all_methods=methods|{'oracle':choose(records,p)}
                opt=risk(records[all_methods['oracle']],p)
                for m,w in all_methods.items():
                    v=evaluate(records[w],p,tests);v['bits']=dim(w);v['regret_numerator']=v['risk_numerator']-opt
                    assert v['regret_numerator']>=0
                    totals[e][m].update(v)
        out.append(dict(seed=seed,history_seed=hs,cases=n,totals=totals,worst_regret_numerator=worsts,comparisons=comparisons))
    print(json.dumps(dict(controls=1,streams=out),indent=2))

if __name__=='__main__':main()

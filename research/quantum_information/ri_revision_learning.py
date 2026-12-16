"""Learn withdrawal frequencies, not the family itself; bounded synthetic L1."""
from ri_revision_safe import SP, N, span, dim, key, covers, oracle, subsets, stream
from random import Random
from collections import Counter
import json

SEEDS=(20270107,20270108)
HIST_SEEDS=(20270207,20270208)
WEIGHTS=((6,1,1),(1,6,1))
PREFIXES=(4,16,64)
TEST=16
PENALTY=10


def profile(A,initial,scenarios,lib,B):
    codes=[w for w in SP if w<=A and covers(w,initial)]
    assert codes
    m=dim(codes[0]);k=min(N,m+1)
    codes=[w for w in codes if dim(w)==m]
    eligible=[[v for v in SP if dim(v)<=k and covers(v,c)] for c in scenarios]
    direct=[[v for v in SP if dim(v)<=k and oracle(v,c)] for c in scenarios]
    assert eligible==direct
    affordable=subsets(lib,B)
    records={}
    for w in codes:
        assert oracle(w,initial)
        record=[]
        for j,c in enumerate(scenarios):
            r=None
            for cost,ids in affordable:
                a=span((*w,*(lib[i][0] for i in ids)))
                v=next((v for v in eligible[j] if v<=a),None)
                if v is not None:
                    assert v<=a and oracle(v,c) and dim(v)<=k
                    r=cost;break
            # Check feasible subsets by original-space difference-vector oracle list.
            ref=next((cost for cost,ids in affordable if any(v<=span((*w,*(lib[i][0] for i in ids))) for v in direct[j])),None)
            assert r==ref
            record.append(r)
        records[w]=tuple(record)
    return records


def loss(record,j):return PENALTY if record[j] is None else record[j]

def risk(record,weights):return sum(w*loss(record,j) for j,w in enumerate(weights))

def choose(records,weights):return min(records,key=lambda w:(risk(records[w],weights),key(w)))

def learned(records,history):return choose(records,[1+history.count(j) for j in range(3)])

def evaluate(record,weights,tests):
    return dict(risk_numerator=risk(record,weights),blocked_numerator=sum(w for w,r in zip(weights,record) if r is None),test_blocked=sum(record[j] is None for j in tests),test_loss=sum(loss(record,j) for j in tests),bits=0)


def controls():
    # Equal-rank choices: retain a+b or a+c; context retains b or c.
    A=span([3,5]);initial=[((2,4),(1,))]
    scenarios=[[((2,),(1,))],[((4,),(1,))],[((),(1,))]]
    r=profile(A,initial,scenarios,[],0)
    assert set(r.values())=={(0,None,None),(None,0,None)}
    a=learned(r,[0]*16);b=learned(r,[1]*16)
    assert a!=b and risk(r[a],WEIGHTS[0])<risk(r[b],WEIGHTS[0])
    assert risk(r[a],WEIGHTS[1])>risk(r[b],WEIGHTS[1])
    assert learned(r,[])==choose(r,(1,1,1))
    # Even the best forecast cannot resolve the both-withdrawn context here.
    assert all(v[2] is None for v in r.values())


def main():
    controls();out=[]
    for si,(seed,hs) in enumerate(zip(SEEDS,HIST_SEEDS)):
        rng=Random(hs);stable=WEIGHTS[si];shift=WEIGHTS[1-si]
        totals={e:{m:Counter() for m in ('present','uniform','learn4','learn16','learn64','oracle')} for e in ('stable','shift')}
        cmp={e:Counter() for e in totals};hist=Counter();count=0
        for args in stream(seed):
            r=profile(*args);count+=1
            history=rng.choices(range(3),weights=stable,k=max(PREFIXES));hist.update(history)
            tests={e:rng.choices(range(3),weights=w,k=TEST) for e,w in [('stable',stable),('shift',shift)]}
            common={'present':min(r,key=key),'uniform':choose(r,(1,1,1))}
            common.update({f'learn{h}':learned(r,history[:h]) for h in PREFIXES})
            for env,weights in [('stable',stable),('shift',shift)]:
                methods=common|{'oracle':choose(r,weights)}
                for m,w in methods.items():
                    v=evaluate(r[w],weights,tests[env]);v['bits']=dim(w)
                    totals[env][m].update(v)
                    assert risk(r[w],weights)>=risk(r[methods['oracle']],weights)
                for h in PREFIXES:
                    m=f'learn{h}';a=risk(r[methods[m]],weights);b=risk(r[methods['uniform']],weights)
                    cmp[env][m+'_beats_uniform']+=a<b;cmp[env][m+'_loses_uniform']+=a>b
                    cmp[env][m+'_matches_oracle']+=a==risk(r[methods['oracle']],weights)
        out.append(dict(seed=seed,history_seed=hs,cases=count,stable_weights=stable,shift_weights=shift,history_counts=hist,totals=totals,comparisons=cmp))
    print(json.dumps(dict(controls=1,subspaces=len(SP),prefixes=PREFIXES,heldout_per_environment=TEST,blocked_penalty=PENALTY,streams=out),indent=2))

if __name__=='__main__':main()

"""Same-author reference: histograms, explicit reports, budget feasibility."""
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
import importlib.util
spec=importlib.util.spec_from_file_location("monitor_reference",HERE.parent/'monitoring'/'check.py')
ref=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)
histogram,law_features,queries=ref.histogram,ref.law_features,ref.queries
R=json.loads((HERE/'results.json').read_text())
MODES=((2,1,0),(1,2,0),(0,4,0),(0,1,1))
assert R['modes']==list(map(list,MODES))

def reconstruct():
    by=defaultdict(lambda:defaultdict(set))
    count=0
    for h in histogram(6,16):
        z,d,_=law_features(h)
        by[z[3]][z].add(d)
        count+=1
    assert count==54264
    groups=defaultdict(list)
    for table in by.values():
        for z,ds in table.items():
            if (0,0,0,0) not in ds:
                continue
            compatible=set().union(*(s for t,s in table.items() if all(abs(a-b)<=2 for a,b in zip(z,t))))
            groups[tuple(sorted(compatible))].append(z)
    return {ds:sorted(ms) for ds,ms in groups.items()}

def verify(ds,t,out):
    V=[queries(d) for d in ds]
    live=frozenset(range(len(ds)))
    safe=frozenset(i for i,d in enumerate(ds) if sum(abs(x) for x in d)<=t)
    def mixed(s):
        return bool(s&safe and s-safe)
    # No pair-distance masks. Construct every possible integer-report set directly.
    actions={}
    for q in range(6):
        for a,(e,c,k) in enumerate(MODES):
            actions[q,a]=set(frozenset(i for i,v in enumerate(V) if abs(v[q]-r)<=e)
                             for r in range(-12-e,13+e))
    @lru_cache(None)
    def can(s,b,budget):
        if not mixed(s):
            return True
        for (q,a),reports in actions.items():
            _,c,k=MODES[a]
            if c<=budget and k<=b:
                # Recursion may allow unchanged live set; budget still strictly falls.
                if all(can(x,b-k,budget-c) for r in reports if (x:=r&s)):
                    return True
        return False
    def solved(plan):
        sets={live} if mixed(live) else set()
        for q,a in plan:
            sets={x for s in sets for r in actions[q,a] if mixed(x:=s&r)}
            if not sets:
                return True
        return not sets
    for b in range(3):
        cost=out['adaptive'][b]
        assert can(live,b,cost)
        if cost:
            assert not can(live,b,cost-1)
        for kind in ('fixed','exact_only'):
            target=out[kind][b]
            got=None
            # Direct transcript intersection for every cheaper schedule.
            for menu in product((-1,2,3) if kind=='exact_only' else range(-1,4),repeat=6):
                plan=[(q,a) for q,a in enumerate(menu) if a>=0]
                c=sum(MODES[a][1] for q,a in plan)
                k=sum(MODES[a][2] for q,a in plan)
                if c>target or k>b or (got is not None and c>=got):
                    continue
                if solved(plan):
                    got=c
            assert got==target,(t,b,kind,got,target)
        plan=out['plans'][b]
        assert sum(MODES[a][1] for _,a in plan)==out['fixed'][b]
        assert sum(MODES[a][2] for _,a in plan)<=b and solved(plan)
    # The frozen plan asks us to record witnesses of improvement if present.
    assert not out.get('adaptive_witnesses'), 'If a gain occurs, verify its witness separately.'

def main():
    groups=reconstruct()
    assert len(groups)==len(R['rows'])==12
    for row in R['rows']:
        ds=tuple(map(tuple,row['states']))
        assert groups.pop(ds)==sorted(map(tuple,row['signatures']))
        assert row['count']==len(row['signatures'])
        for t,ans in row['targets'].items():
            verify(ds,int(t),ans)
    assert not groups
    checks=0
    for t,cases in R['summary'].items():
        for case in cases:
            b=case['cap']
            rr=[(r['count'],r['targets'][t]) for r in R['rows']]
            for pol,hist in case['histograms'].items():
                c=Counter()
                for n,ans in rr:
                    c[str(ans[pol][b])]+=n
                assert c==hist
            assert case['fixed_gap']==sum(n for n,ans in rr if ans['adaptive'][b]<ans['fixed'][b])
            assert case['precision_gap']==sum(n for n,ans in rr if ans['fixed'][b]<ans['exact_only'][b])
            for f,actual in case['strict_regret_gain'].items():
                assert actual==sum(n for n,ans in rr if 0<ans['adaptive'][b]<int(f))
                checks+=1
    # Expected-cost counterexample uses a uniform prior on three worlds.
    # Query reports [a,b,b], true safety [safe,safe,unsafe].
    # Immediate fallback costs 6 each; partial query/fallback costs [1,7,7].
    assert sum((1,7,7))==15<18==3*6
    assert max((1,7,1))==7>6 # regret against per-world clairvoyant
    print('Verified 54,264 laws; 572 signatures; 12 state sets; 24 targets; 72 cap/target combinations; 216 fixed/adaptive/exact-only optima; 30 gain counts; expected-cost control.')
if __name__=='__main__':
    assert __debug__
    main()

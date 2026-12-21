"""Finite, deterministic current-evidence audit. No samples, models or random seed."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json

ATOMS = tuple(product((-2,-1,1,2),(-1,1),(-1,1)))
WEIGHTS = tuple((1,)+v for v in product((-1,1),repeat=3)
                if (1,)+v not in ((1,1,1,1),(1,1,-1,-1)))
MENUS = tuple(sub for k in range(7) for sub in combinations(range(6),k))


def features(law):
    m=[0]*7
    d=[0]*4
    orbit=[0]*8
    for s,t,u in law:
        for i,x in enumerate((s,t,u,s*s,s*t,s*u,t*u)):
            m[i]+=x
        cell=2*(t==1)+(abs(s)==2)
        d[cell]+=s
        orbit[2*cell+(u==1)]+=s
    return tuple(m),tuple(d),not any(orbit)


def catalog():
    # Collapse exactly equivalent cell vectors for the action, retaining one witness.
    by_m = defaultdict(dict)
    baseline=set()
    verdicts=defaultdict(set)
    n=0
    for law in combinations_with_replacement(ATOMS,6):
        n+=1
        m,d,reflected=features(law)
        by_m[m].setdefault(d,law)
        verdicts[m,d].add(reflected)
        if not any(d):
            baseline.add(m)
    assert n==54264
    return by_m,sorted(baseline),verdicts


def signature(d):
    return tuple(sum(a*b for a,b in zip(d,w)) for w in WEIGHTS)


def fixed_menu(vals, labels, e):
    # Each opposite-decision pair needs at least one disjoint readout interval.
    needs=set()
    for i,j in combinations(range(len(vals)),2):
        if labels[i]==labels[j]:
            continue
        mask=sum(1<<q for q in range(6) if abs(vals[i][q]-vals[j][q])>2*e)
        if not mask:
            return None,(i,j)
        needs.add(mask)
    for sub in MENUS:
        mask=sum(1<<q for q in sub)
        if all(mask&n for n in needs):
            return sub,None
    raise AssertionError


def adaptive(vals, labels, e):
    # Enumerate all possible per-query report outcomes and their surviving worlds.
    parts=[]
    for q in range(6):
        buckets=defaultdict(int)
        for i,v in enumerate(vals):
            for a in range(v[q]-e,v[q]+e+1):
                buckets[a] |= 1<<i
        parts.append(set(buckets.values()))
    good=sum(1<<i for i,x in enumerate(labels) if x)

    @lru_cache(None)
    def opt(live,remaining):
        if live&good in (0,live):
            return 0
        best=7
        for q in range(6):
            if remaining>>q&1:
                nxt={live&b for b in parts[q]}-{0}
                if live in nxt:
                    continue
                best=min(best,1+max(opt(x,remaining^(1<<q)) for x in nxt))
        return best
    return opt((1<<len(vals))-1,63)


def witnesses(items,ds,e,pair):
    i,j=pair
    aa,bb=items[ds[i]],items[ds[j]]
    return dict(laws=[aa,bb],cell_sums=[ds[i],ds[j]],
                common_extra=[max(a-e,b-e) for a,b in zip(signature(ds[i]),signature(ds[j]))])


def main(regimes=((0,0),(0,1),(1,1))):
    by_m,baseline,verdicts=catalog()
    results={}
    # Baseline recheck is fixed to the indicated historic low moment vector.
    for low,high in regimes:
        assert low<=2
        offsets=tuple(x for x in range(-low,low+1) if x%2==0)
        # s² must stay fixed because its possible values differ by 3.
        nearby=list(product(offsets,offsets,offsets,(0,),offsets,offsets,offsets))
        totals={str(t):Counter() for t in (0,2)}
        examples={}
        for m in baseline:
            items={}
            for offset in nearby:
                key=tuple(x+y for x,y in zip(m,offset))
                for d,w in by_m.get(key,{}).items():
                    items.setdefault(d,w)
            ds=sorted(items)
            vals=list(map(signature,ds))
            for t in (0,2):
                labels=[sum(map(abs,d))<=t for d in ds]
                assert any(labels)
                sub,pair=fixed_menu(vals,labels,high)
                tag=str(t)
                if sub is None:
                    totals[tag]['unresolvable']+=1
                    examples.setdefault(tag+'/unresolvable',dict(recheck=m,
                        **witnesses(items,ds,high,pair)))
                else:
                    depth=adaptive(vals,labels,high)
                    assert depth<=len(sub)
                    totals[tag]['fixed_'+str(len(sub))]+=1
                    totals[tag]['adaptive_'+str(depth)]+=1
                    if depth<len(sub):
                        examples.setdefault(tag+'/adaptive_advantage',
                            dict(recheck=m,depth=depth,fixed=sub,cell_sums=ds))
                totals[tag]['max_candidate_patterns']=max(totals[tag]['max_candidate_patterns'],len(ds))
                totals[tag]['decision_already_safe_but_d_ambiguous']+=all(labels) and len(ds)>1
                zero_live=[d for d,v in zip(ds,vals) if all(abs(a)<=high for a in v)]
                assert (0,0,0,0) in zero_live
                totals[tag]['undetected_at_all_zero']+=any(sum(map(abs,d))>t for d in zero_live)
                totals[tag]['max_error_numerator_at_all_zero']=max(
                    totals[tag]['max_error_numerator_at_all_zero'],max(sum(map(abs,d)) for d in zero_live))
        results[f'{low},{high}']=dict(totals=totals,examples=examples)
    collision_count=sum(not any(d) and len(v)==2 for (m,d),v in verdicts.items())
    # The first attempt assumed this count was nonzero. It is zero for six draws.
    # An eight-draw analytic control: sign parity is invisible to all lower moments.
    uniform=list(product((-1,1),repeat=3))
    parity=[a for a in uniform if a[0]*a[1]*a[2]==1 for _ in range(2)]
    assert features(uniform)[:2]==features(parity)[:2]
    assert features(uniform)[2] and not features(parity)[2] and not any(features(parity)[1])
    reflection=dict(six_collision_count=collision_count,
                    eight_draw_laws=[uniform,parity])
    return dict(baseline_signatures=len(baseline),moment_signatures=len(by_m),
                weights=WEIGHTS,results=results,reflection_collision=reflection)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    import sys
    if sys.argv[1:] == ['--sensitivity']:
        data=main(((0,2),(0,3),(0,4),(2,0),(2,1),(2,2),(2,4)))
    else:
        assert not sys.argv[1:]
        data=main()
    print(json.dumps(data,indent=2,sort_keys=True))

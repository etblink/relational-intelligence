"""Separate finite verification by cell counts and direct noisy report intersections."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
R=json.loads((HERE/'results.json').read_text())
S=json.loads((HERE/'sensitivity.json').read_text())
A=json.loads((HERE/'audit.json').read_text())
W=R['weights']
ATOMS=list(product((-1,1),(1,2),(-1,1),(-1,1))) # sign, magnitude, t, u


def histogram(n,k,prefix=()):
    if k==1:
        yield prefix+(n,)
    else:
        for i in range(n+1):
            yield from histogram(n-i,k-1,prefix+(i,))


def law_features(counts):
    z=[0]*7
    c=[0]*4
    f=[0]*8
    for n,(eps,r,t,u) in zip(counts,ATOMS):
        s=eps*r
        terms=(s,t,u,r*r,s*t,s*u,t*u)
        z=[a+n*b for a,b in zip(z,terms)]
        i=2*((t+1)//2)+r-1
        c[i]+=n*s
        f[2*i+(u+1)//2]+=n*s
    return tuple(z),tuple(c),not any(f)


def queries(d):
    # Calculate the same weighted sums via explicit positive/negative subsets.
    return [sum(d[i] for i in range(4) if w[i]==1)-sum(d[i] for i in range(4) if w[i]==-1)
            for w in W]


def decision(rows,epsilon,tol):
    yes={i for i,d in enumerate(rows) if sum(abs(x) for x in d)<=tol}
    if len(yes)==len(rows) or not yes:
        return 0
    vals=list(map(queries,rows))
    buckets=[]
    for q in range(6):
        sets=[]
        for r in range(-12-epsilon,13+epsilon):
            ids=frozenset(i for i,v in enumerate(vals) if abs(v[q]-r)<=epsilon)
            if ids & yes and ids-yes:
                sets.append(ids)
        buckets.append(set(sets))

    def mixed(qs):
        live={frozenset(range(len(rows)))}
        for q in qs:
            new=set()
            for a in live:
                for b in buckets[q]:
                    x=a&b
                    if x&yes and x-yes:
                        new.add(x)
            live=new
            if not live:
                break
        return bool(live)
    if mixed(range(6)):
        return None
    for k in range(1,3):
        if any(not mixed(qs) for qs in combinations(range(6),k)):
            # k=1 or 2 gives an independent lower bound on adaptive depth too.
            return k
    raise AssertionError('depth beyond independently checked bound')


def monitor_check():
    by_size=defaultdict(lambda:defaultdict(set))
    full=defaultdict(set)
    n=0
    for counts in histogram(6,16):
        n+=1
        z,c,f=law_features(counts)
        by_size[z[3]][z].add(c)
        full[z,c].add(f)
    assert n==54264
    assert sum(map(len,by_size.values()))==R['moment_signatures']==S['moment_signatures']
    baseline=[z for zs in by_size.values() for z,cs in zs.items() if (0,0,0,0) in cs]
    assert len(baseline)==572==R['baseline_signatures']==S['baseline_signatures']
    assert sum(not any(c) and len(v)==2 for (z,c),v in full.items())==0
    # Independent membership by actual absolute comparisons, not parity pruning.
    for low in (0,1,2):
        tests=[(k,v) for data in (R,S) for k,v in data['results'].items() if int(k[0])==low]
        accum={k:{str(t):Counter() for t in (0,2)} for k,_ in tests}
        for z in baseline:
            if low==0:
                cs=by_size[z[3]][z]
            else:
                cs=set()
                for t,poss in by_size[z[3]].items():
                    if all(abs(a-b)<=low for a,b in zip(z,t)):
                        cs |= poss
                if low==1:
                    assert cs==by_size[z[3]][z]
            rows=sorted(cs)
            for key,_ in tests:
                high=int(key[-1])
                zero=[d for d in rows if max(map(abs,queries(d)))<=high]
                top=max(sum(map(abs,d)) for d in zero)
                for t in (0,2):
                    c=accum[key][str(t)]
                    depth=decision(rows,high,t)
                    if depth is None:
                        c['unresolvable']+=1
                    else:
                        c['fixed_'+str(depth)]+=1
                        c['adaptive_'+str(depth)]+=1
                    c['decision_already_safe_but_d_ambiguous']+=len(rows)>1 and all(sum(map(abs,d))<=t for d in rows)
                    c['max_candidate_patterns']=max(c['max_candidate_patterns'],len(rows))
                    c['undetected_at_all_zero']+=top>t
                    c['max_error_numerator_at_all_zero']=max(c['max_error_numerator_at_all_zero'],top)
        for key,actual in tests:
            assert all(dict(accum[key][t])==actual['totals'][t] for t in ('0','2')),(key,accum[key],actual['totals'])
            print('Verified regime',key,flush=True)
    # Check preserved overlapping transcript witnesses directly from their atoms.
    for info in (R,S):
        for key,data in info['results'].items():
            lo,hi=map(int,key.split(','))
            for label,w in data['examples'].items():
                assert label.endswith('/unresolvable')
                matches=[]
                for law,d in zip(w['laws'],w['cell_sums']):
                    counts=[law.count([sg*r,t,u]) for sg,r,t,u in ATOMS]
                    z,c,_=law_features(counts)
                    assert sum(counts)==6 and tuple(d)==c
                    assert all(abs(a-b)<=lo for a,b in zip(z,w['recheck']))
                    assert all(abs(a-b)<=hi for a,b in zip(queries(c),w['common_extra']))
                    matches.append(sum(map(abs,c))<=int(label.split('/')[0]))
                assert matches[0]!=matches[1]
    laws=R['reflection_collision']['eight_draw_laws']
    features=[law_features([law.count([sg*r,t,u]) for sg,r,t,u in ATOMS]) for law in laws]
    assert features[0][:2]==features[1][:2] and features[0][2] and not features[1][2]
    # The eight-atom control is deliberately separate from the six-draw family.
    # A late replacement: a pair -2,+2 is replaced by +2,+2.
    l=[[-2,-1,-1],[2,-1,-1]]+[[-1,-1,-1],[1,-1,-1]]*2
    def d_for(l):
        return law_features([l.count([sg*r,t,u]) for sg,r,t,u in ATOMS])[1]
    assert not any(d_for(l))
    l[0]=[2,-1,-1]
    assert sum(map(abs,d_for(l)))==4


def seed_check():
    # Use the independently checked local row bases and adjacent-sector theorem
    # from the original study. Verify every cut and every reported audit result.
    donor=json.loads((HERE.parent/'seed.json').read_text())
    groups=(2,6,10,14,18,22)
    sector=[k for k,n in enumerate((1,1,4,4,4,1,1)) for _ in range(n)]
    p=2147483497
    cert=amb=0
    for mix,d in A['matrices'].items():
        data=donor[mix]
        v=data['direction']
        assert all(v) and v[0]==1
        assert len(d['patterns'])==64 and len({tuple(r['audited']) for r in d['patterns']})==64
        for i,g in enumerate(groups):
            w=d['cut_witnesses'][str(g)]['delta']
            assert w[0]==0
            assert all(w[j]==(v[j] if k>i else 0) for j,k in enumerate(sector))
            for h,rows in data['bases'].items():
                changed=[sum(a*b for a,b in zip(row,w))%p for _,row in rows]
                if int(h)==g:
                    assert changed==d['cut_witnesses'][str(g)]['changed_readings'] and any(changed)
                else:
                    assert not any(changed)
        ranks=[len(data['bases'][str(g)]) for g in groups]
        assert ranks==[1,4,7,7,4,1]
        for pattern in d['patterns']:
            keep=set(pattern['audited'])
            # Intersect the fixed coordinates over all possible silent group faults,
            # using the previously verified exact withdrawal results.
            live=[set(r['fixed']) for r in data['subsets']
                  if len(r['keep'])==6 or (len(r['keep'])==5 and set(groups)-set(r['keep'])<=set(groups)-keep)]
            fixed=set.intersection(*live)
            assert fixed==set(pattern['certified'])
            cert+=len(fixed)
            amb+=16-len(fixed)
        assert d['min_audits']==sector
    assert (cert,amb)==(A['certified'],A['ambiguous'])
    print('Verified',cert,'certified and',amb,'ambiguous audit targets.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    monitor_check()
    seed_check()

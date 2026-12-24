"""Classify an actual finite transcript and recommend a sufficient extra query set."""
from fractions import Fraction
from pathlib import Path
import argparse
import json
from monitor import catalog, signature, fixed_menu, WEIGHTS


def compare(low,extra,lo,hi,tol,by_m):
    candidates={}
    for m,patterns in by_m.items():
        if all(abs(a-b)<=lo for a,b in zip(m,low,strict=True)):
            for d,law in patterns.items():
                values=signature(d)
                if all(abs(values[q]-r)<=hi for q,r in extra.items()):
                    candidates.setdefault(d,law)
    if not candidates:
        return dict(status='conflict',patterns=0)
    ds=sorted(candidates)
    errors=[sum(map(abs,d)) for d in ds]
    labels=[e<=tol for e in errors]
    result=dict(patterns=len(ds),minimum_error=str(Fraction(min(errors),6)),
                maximum_error=str(Fraction(max(errors),6)))
    if all(labels) or not any(labels):
        return dict(status='safe' if all(labels) else 'unsafe',
                    minimum_additional_queries=[],**result)
    vals=list(map(signature,ds))
    sub,pair=fixed_menu(vals,labels,hi)
    if sub is None:
        i,j=pair
        return dict(status='undetermined',minimum_additional_queries=None,
                    opposite_compatible_laws=[candidates[ds[i]],candidates[ds[j]]],
                    common_future_readings=[max(a-hi,b-hi) for a,b in zip(vals[i],vals[j])],
                    **result)
    # Repeating any query in the actual transcript cannot separate an opposite
    # pair in the worst case, as both already admit its given response.
    assert set(sub).isdisjoint(extra)
    return dict(status='undetermined',minimum_additional_queries=list(sub),**result)


def test(by_m):
    low=(0,-6,-6,12,0,0,6)
    assert compare(low,{},0,0,0,by_m)['minimum_additional_queries']
    a=compare(low,{},0,4,0,by_m)
    assert a['status']=='undetermined' and a['minimum_additional_queries'] is None
    assert compare(low,{i:0 for i in range(6)},2,2,2,by_m)['status']=='safe'
    assert compare(low,{i:0 for i in range(6)},2,2,0,by_m)['status']=='undetermined'
    assert compare((999,)*7,{},0,0,0,by_m)['status']=='conflict'
    # Independently check that each recorded full-menu collision is compatible
    # with both opposite statuses and actually yields an undecided verdict.
    for name in ('results.json','sensitivity.json'):
        data=json.loads(Path(__file__).with_name(name).read_text())
        for k,r in data['results'].items():
            lo,hi=map(int,k.split(','))
            for label,w in r['examples'].items():
                tol=int(label.split('/')[0])
                a=compare(w['recheck'],dict(enumerate(w['common_extra'])),lo,hi,tol,by_m)
                assert a['status']=='undetermined' and a['minimum_additional_queries'] is None
    print('Verified transcript decisions, explicit conflict, and saved ambiguous cases.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--low',type=int,nargs=7,default=(0,-6,-6,12,0,0,6),
                   help='reported raw sums in order s,t,u,s²,st,su,tu')
    p.add_argument('--extra',nargs=2,type=int,action='append',default=[],
                   metavar=('QUERY','REPORT'))
    p.add_argument('--low-radius',type=int,default=2)
    p.add_argument('--extra-radius',type=int,default=1)
    p.add_argument('--tolerance',type=int,default=2,help='allowed error numerator, divided by six')
    p.add_argument('--test',action='store_true')
    a=p.parse_args()
    if min(a.low_radius,a.extra_radius,a.tolerance)<0 or any(q not in range(6) for q,_ in a.extra):
        p.error('nonnegative bounds and query indices 0 through 5 required')
    if len(dict(a.extra))!=len(a.extra):
        p.error('at most one report per additional query')
    by_m,_,_=catalog()
    if a.test:
        test(by_m)
    else:
        print(json.dumps(dict(query_weights=WEIGHTS,**compare(a.low,dict(a.extra),a.low_radius,
                             a.extra_radius,a.tolerance,by_m)),indent=2))

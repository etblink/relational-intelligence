"""Smallest set of available occupation groups for one coordinate, with evidence."""
import argparse
from itertools import combinations
import json
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("seed.json").read_text())
P = 2147483497
ANCHOR = [1]+[0]*15
GROUPS = (2,6,10,14,18,22)


def unit(j):
    return [int(i==j) for i in range(16)]


def add(a, b, c):
    return [(x+c*y)%P for x,y in zip(a,b,strict=True)]


def certificate(rows, j):
    # Record how the reduced equations depend on the supplied equations.
    # Only the anchor has a nonzero right hand side.
    pivots = {}
    for key,row in rows.items():
        x,coeff=row,{key:1}
        for i,(u,how) in pivots.items():
            if x[i]:
                a=-x[i]
                x=add(x,u,a)
                for m,v in how.items():
                    coeff[m]=(coeff.get(m,0)+a*v)%P
        if any(x):
            i=next(i for i,v in enumerate(x) if v)
            z=pow(x[i],-1,P)
            pivots[i]=([v*z%P for v in x],{m:v*z%P for m,v in coeff.items() if v})
    target=unit(j)
    weights={}
    for i,(u,how) in pivots.items():
        a=target[i]
        target=add(target,u,-a)
        for m,v in how.items():
            weights[m]=(weights.get(m,0)+a*v)%P
    if not any(target):
        proof={k:v for k,v in weights.items() if v}
        check=[0]*16
        for m,a in proof.items():
            check=add(check,rows[m],a)
        assert check==unit(j)
        return dict(value=proof.get('anchor',0),coefficients=proof)
    # A nonpivot coordinate with nonzero residual defines a kernel direction.
    delta=unit(next(i for i,v in enumerate(target) if v))
    for i,(u,_) in reversed(list(pivots.items())):
        delta[i]=-sum(x*y for x,y in zip(u,delta))%P
    assert delta[j] and all(sum(x*y for x,y in zip(row,delta))%P==0 for row in rows.values())
    return dict(difference=delta)


def ask(mix, available, j):
    data=DATA[mix]
    basis=data['bases']
    for k in range(len(available)+1):
        for subset in combinations(sorted(available),k):
            rows={'anchor':ANCHOR}
            rows.update({str(m):row for g in subset for m,row in basis[str(g)]})
            result=certificate(rows,j)
            if 'value' in result:
                return dict(used=list(subset),**result)
    return dict(available=sorted(available),**result)


def test():
    totals=[0,0]
    for mix in ('0,3','2,8'):
        data=DATA[mix]
        for trial in data['subsets']:
            for j in range(16):
                result=ask(mix,trial['keep'],j)
                if j in trial['fixed']:
                    assert result['value']==data['direction'][j]
                    assert len(result['used'])==min(len(t['keep']) for t in data['subsets']
                        if j in t['fixed'] and set(t['keep'])<=set(trial['keep']))
                    totals[0]+=1
                else:
                    assert result['difference'][j]!=0
                    totals[1]+=1
    print('Verified',totals[0],'minimal group certificates and',totals[1],'ambiguity witnesses.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('coordinate',type=int,choices=range(16),nargs='?')
    p.add_argument('--mix',choices=('0,3','2,8'),default='0,3')
    p.add_argument('--keep',nargs='*',type=int,choices=GROUPS,default=GROUPS)
    p.add_argument('--test',action='store_true')
    a=p.parse_args()
    if a.test:
        test()
    elif a.coordinate is None:
        p.error('give a coordinate or --test')
    else:
        print(json.dumps(ask(a.mix,set(a.keep),a.coordinate),indent=2))

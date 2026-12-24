"""Audit a reported zero when at most one occupation group can be wrong."""
from itertools import combinations
from pathlib import Path
import json

BASE=Path(__file__).resolve().parents[1]
DATA=json.loads((BASE/'seed.json').read_text())
P=2147483497
GROUPS=(2,6,10,14,18,22)
SECTORS=(0,1,2,2,2,2,3,3,3,3,4,4,4,4,5,6)
ANCHOR=[1]+[0]*15


def nullspace(rows):
    # Independent of the original 24-row basis construction.
    matrix=[list(r) for r in rows]
    order=[]
    for j in range(16):
        n=len(order)
        hit=next((k for k in range(n,len(matrix)) if matrix[k][j]),None)
        if hit is None:
            continue
        matrix[n],matrix[hit]=matrix[hit],matrix[n]
        matrix[n]=[(a*pow(matrix[n][j],-1,P))%P for a in matrix[n]]
        for k in range(len(matrix)):
            if k!=n:
                f=matrix[k][j]
                matrix[k]=[(a-f*b)%P for a,b in zip(matrix[k],matrix[n])]
        order.append(j)
    out=[]
    for j in range(16):
        if j not in order:
            v=[0]*16
            v[j]=1
            for i,k in enumerate(order):
                v[k]=-matrix[i][j]%P
            assert all(sum(a*b for a,b in zip(r,v))%P==0 for r in rows)
            out.append(v)
    return out


def read(rows,v):
    return [sum(a*b for a,b in zip(r,v))%P for r in rows]


def main():
    n_cert=n_amb=0
    reports={}
    for mix in ('0,3','2,8'):
        data=DATA[mix]
        basis={int(g):[r for _,r in rows] for g,rows in data['bases'].items()}
        v=data['direction']
        assert v[0]==1 and all(v)
        assert all(not any(read(rows,v)) for rows in basis.values())
        possible={None:nullspace([ANCHOR]+sum(list(basis.values()),[]))}
        assert not possible[None]
        cut_witness={}
        for i,g in enumerate(GROUPS):
            rows=[ANCHOR]+[r for h,rs in basis.items() if h!=g for r in rs]
            possible[g]=nullspace(rows)
            delta=[x if k>i else 0 for k,x in zip(SECTORS,v)]
            assert delta[0]==0 and not any(read(rows,delta))
            assert any(read(basis[g],delta))
            cut_witness[g]=dict(delta=delta,changed_readings=read(basis[g],delta))
        patterns=[]
        for n in range(7):
            for audited in combinations(GROUPS,n):
                # Hypotheses with a missing/untrusted group, or no fault at all.
                live=[w for g in (*GROUPS,None) if g not in audited for w in possible[g]]
                certified=[j for j in range(16) if all(not w[j] for w in live)]
                expected=[j for j,s in enumerate(SECTORS) if set(GROUPS[:s])<=set(audited)]
                assert certified==expected
                for j,s in enumerate(SECTORS):
                    if j in certified:
                        n_cert+=1
                    else:
                        n_amb+=1
                        missing=next(g for g in GROUPS[:s] if g not in audited)
                        assert cut_witness[missing]['delta'][j]
                patterns.append(dict(audited=audited,certified=certified))
        minima=[min(len(p['audited']) for p in patterns if j in p['certified']) for j in range(16)]
        assert minima==list(SECTORS)
        reports[mix]=dict(min_audits=minima,cut_witnesses=cut_witness,patterns=patterns)
    return dict(certified=n_cert,ambiguous=n_amb,matrices=reports)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(main(),indent=2,sort_keys=True))

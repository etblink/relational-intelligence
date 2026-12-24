"""Separate arithmetic for the compact data. Python standard library only."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import isqrt
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
SEED = json.loads((BASE/'seed.json').read_text())
REF = json.loads((BASE/'reflection.json').read_text())
P = 2147483497
DIMS = (1,1,4,4,4,1,1)
SECTOR = [i for i,n in enumerate(DIMS) for _ in range(n)]
BLOCKS = tuple(range(2,23,4))
UNIT = [1]+[0]*15


def eliminate(rows):
    # Gauss-Jordan with column search from right to left, tracking the determinant.
    mat=[list(row) for row in rows]
    order=[]
    det=1
    for j in reversed(range(16)):
        i=len(order)
        k=next((k for k in range(i,len(mat)) if mat[k][j]),None)
        if k is None:
            continue
        if i!=k:
            mat[k],mat[i]=mat[i],mat[k]
            det=-det
        det=det*mat[i][j]%P
        u=pow(mat[i][j],P-2,P)
        mat[i]=[x*u%P for x in mat[i]]
        for k,row in enumerate(mat):
            if k!=i and row[j]:
                mat[k]=[(a-row[j]*b)%P for a,b in zip(row,mat[i])]
        order.append(j)
    # Reversing 16 columns is an even permutation.
    kernel=[]
    for j in range(16):
        if j not in order:
            v=[0]*16
            v[j]=1
            for i,k in enumerate(order):
                v[k]=-mat[i][j]%P
            kernel.append(v)
    return kernel,det%P if len(mat)==len(order)==16 else None


def fixed(ker):
    return [j for j in range(16) if all(v[j]==0 for v in ker)]


def components(kept):
    # Every connected component with an edge gets one common scale.
    # An isolated sector retains all its coordinates, except the fixed anchor.
    groups=[[0]]
    for k,b in enumerate(BLOCKS,1):
        if b in kept:
            groups[-1].append(k)
        else:
            groups.append([k])
    return (sum(1 if len(g)>1 else DIMS[g[0]] for g in groups[1:]),
            [j for j,k in enumerate(SECTOR) if k in groups[0]])


def seed_check():
    assert all(P%i for i in range(2,isqrt(P)+1))
    assert SEED['0,1']['rank']==SEED['0,1']['nonzero_rows']==0
    v=SEED['0,3']['direction']
    assert v==SEED['2,8']['direction'] and v[0]==1 and all(v)
    bases=[]
    dets={}
    losses={}
    for name in ('0,3','2,8'):
        data=SEED[name]
        assert data['sector_dims']==list(DIMS)
        table={int(n):pairs for n,pairs in data['bases'].items()}
        by_id={m:r for pairs in table.values() for m,r in pairs}
        basis={}
        for k,b in enumerate(BLOCKS):
            basis[b]=[r for m,r in table[b]]
            for m,row in table[b]:
                assert m.bit_count()==b and len(row)==16
                assert {SECTOR[i] for i,x in enumerate(row) if x} <= {k,k+1}
                assert sum(x*y for x,y in zip(row,v))%P==0
            ker,_=eliminate(basis[b])
            assert 16-len(ker)==len(basis[b])==DIMS[k]+DIMS[k+1]-1
        bases.append(basis)
        selected=data['independent_rows']
        rows=[by_id[m] for m in selected]
        dets[name]=eliminate([UNIT]+rows)[1]
        assert dets[name] and len(rows)==15
        assert all(len(eliminate([UNIT]+rows[:i]+rows[i+1:])[0])==1 for i in range(15))
        assert len(data['subsets'])==64
        assert len({tuple(q['keep']) for q in data['subsets']})==64
        for r in data['subsets']:
            assert components(r['keep'])==(r['dimension'],r['fixed'])
        losses[name]=[]
        for drop in BLOCKS:
            restricted=[a for m,a in zip(selected,rows) if m.bit_count()!=drop]
            ker,_=eliminate([UNIT]+restricted)
            losses[name].append(len(ker))
    # A concrete target after withdrawal: find a surviving original equation
    # that is no longer derivable from the compressed global basis.
    donor=SEED['0,3']
    by_id={m:r for pairs in donor['bases'].values() for m,r in pairs}
    retained=[by_id[m] for m in donor['independent_rows'] if m.bit_count()!=6]
    ker,_=eliminate([UNIT]+retained)
    counter=next(dict(mask=m,difference=x,violation=sum(a*b for a,b in zip(r,x))%P)
                 for m,r in by_id.items() if m.bit_count()!=6 for x in ker
                 if sum(a*b for a,b in zip(r,x))%P)
    assert all(sum(a*b for a,b in zip(r,counter['difference']))%P==0
               for r in [UNIT]+retained)
    counts=Counter()
    for choices in product((0,1,2),repeat=6):
        kept=[b for b,i in zip(BLOCKS,choices) if i]
        mat=[row for b,i in zip(BLOCKS,choices) if i for row in bases[i-1][b]]
        ker,_=eliminate([UNIT]+mat)
        assert components(kept)==(len(ker),fixed(ker))
        counts[len(fixed(ker))]+=1
    return dict(withdrawal_counterexample=counter,determinants_with_anchor=dets,fixed_count_histogram=dict(counts),
                global_basis_dimensions_after_one_deletion=losses)


def laws(n):
    # Index atoms by radius and magnitude classes. A signed table in each
    # context tests all weights without enumerating every possible multiplier.
    atoms=list(product((1,2),(-1,1),(-1,1),(-1,1)))
    def encode(a):
        r,t,u,eps=a
        s=r*eps
        return (s,t,u,s*s,s*t,s*u,t*u)
    raw=list(map(encode,atoms))
    hist=Counter()
    examples={}
    collisions={}
    seen={}
    for ids in combinations_with_replacement(range(16),n):
        data=[raw[i] for i in ids]
        key=tuple(map(sum,zip(*data)))
        layers=[[0]*j for j in (1,2,4,8)]
        for i in ids:
            r,t,u,eps=atoms[i]
            k=4*(t>0)+2*(r-1)+(u>0)
            for j,row in enumerate(layers):
                row[k>>(3-j)]+=eps*r
        scores=tuple(sum(map(abs,row)) for row in layers)
        depth=scores.count(0)
        hist[depth]+=1
        examples.setdefault(depth,([x[:3] for x in data],scores))
        if key in seen:
            old,prior=seen[key]
            for h in range(4):
                if bool(prior[h])!=bool(scores[h]):
                    collisions.setdefault(h,([x[:3] for x in old],prior,[x[:3] for x in data],scores))
        else:
            seen[key]=(data,scores)
    return dict(histogram=dict(hist),moments=len(seen),examples=examples,collisions=collisions)


def gaussian():
    stats=Counter()
    for a,b,d in product((-1,0,1),repeat=3):
        c=((3,a,b),(a,3,d),(b,d,3))
        for m in product((-1,0,1),repeat=3):
            @cache
            def moment(indices):
                if not indices:
                    return 1
                i,*rest=indices
                return m[i]*moment(tuple(rest))+sum(c[i][j]*moment(tuple(rest[:k]+rest[k+1:]))
                                                   for k,j in enumerate(rest))
            def test(k,extra):
                return sum(moment((0,)+extra+tuple(x for j in js for x in (j,j)))
                           for js in product(range(3),repeat=k))
            failure=next((k for k in range(3) if test(k,()) or test(k,(1,))),None)
            if failure is not None:
                stats['failure_at_'+str(failure)]+=1
            elif moment((0,2)):
                stats['coarse_only']+=1
            else:
                stats['full']+=1
    assert stats==REF['gaussian']
    return dict(stats)


def main():
    four=laws(4)
    ref=REF['finite']
    assert four['moments']==ref['distinct_moment_vectors']
    assert not four['collisions'] and not ref['matched_moment_collisions']
    assert four['histogram']=={int(k):v for k,v in ref['cancellation_levels'].items()}
    assert all([q,c,g,a]==[1+take,take*send,2*take*send*link,take*(2*send*link-cost)]
               for take,send,link,cost,q,c,g,a in REF['returns'])
    print(json.dumps(dict(seed=seed_check(),gaussian=gaussian(),six=laws(6)),sort_keys=True,indent=1))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()

"""Exact source-label words and conjugation. Independent of study.py."""
from collections import Counter, deque
from itertools import combinations
import json

if not __debug__:
    raise SystemExit('Enable assertions')

# (mask, exponent of i) denotes a signed ordered Majorana word.
N = 48
BLOCK = tuple(7 << (3*i) for i in range(16))
I = {0:1}
X = {((1<<j)|(1<<(45+j))):1j for j in range(3)}
U = (1<<15)-1
FOUR = (0,1,2,3)


def signmask(mask):
    # For each position k, parity of left factors above k.
    res = 0
    while mask:
        low = mask & -mask
        res ^= low-1
        mask ^= low
    return res


def multiply(a,b):
    out = {}
    for m,x in a.items():
        sm = signmask(m)
        for n,y in b.items():
            k = m ^ n
            out[k] = out.get(k,0)+x*y*(-1 if (sm & n).bit_count()%2 else 1)
    return {m:x for m,x in out.items() if x}


def add(a,b):
    out = dict(a)
    for m,x in b.items():
        out[m] = out.get(m,0)+x
    return {m:x for m,x in out.items() if x}


def scale(a,x):
    return {k:x*v for k,v in a.items() if x*v}


def adj(a):
    def factor(n):
        return (-1)**(n*(n-1)//2)
    return {m:v.conjugate()*factor(m.bit_count()) for m,v in a.items()}


def q(blocks):
    # Use disjoint adjacent pair products, each an ordered six-word times i.
    assert len(blocks)%2==0
    m=sum(BLOCK[i] for i in blocks)
    return m,(1j)**(len(blocks)//2)


def terms(s):
    t=s^1
    m,z=q([i for i in range(15) if t & (1<<i)])
    if t & 1:
        z*=1j
    return multiply({m:z},X)


def polynomial_checks():
    rows = list(combinations(range(15),2))
    for u,v in rows:
        h=[{(1<<(3*u+j))|(1<<(3*v+j)):1j} for j in range(3)]
        a=add(add(h[0],h[1]),h[2])
        m,z=q((u,v))
        assert multiply(multiply(h[0],h[1]),h[2])=={m:z}
        assert add(multiply(multiply(a,a),a),scale(a,-7))=={m:6*z}
        assert multiply({m:z},{m:z})==I==multiply(adj({m:z}),{m:z})
    return len(rows)


def gate(qword, row):
    m,z,sm=qword
    out={}
    for n,w in row.items():
        if (m & n).bit_count()%2:
            # iQ times the word, independently per Majorana support.
            sign=(-1 if (sm & n).bit_count()%2 else 1)
            out[m^n]=1j*z*w*sign
        else:
            out[n]=w
    return out


def closure(gates, dictionary, source, rows):
    dist={source:0}
    work=deque([source])
    transitions=0
    negative=0
    while work:
        k=work.popleft()
        row=rows[k]
        for g in gates:
            out=gate(g,row)
            support=tuple(sorted(out))
            dest=dictionary[support]
            expected=rows[dest]
            first=support[0]
            phase=out[first]/expected[first]
            assert phase in (-1,1) and out==scale(expected,phase)
            negative+=phase==-1
            # The same gate twice may change the sign; the support is restored.
            back=gate(g,out)
            assert back==row or back==scale(row,-1)
            transitions+=1
            if dest not in dist:
                work.append(dest)
                dist[dest]=dist[k]+1
    return dict(dist=dist, transitions=transitions, negative_signs=negative)


def main():
    poly=polynomial_checks()
    basis={s:terms(s) for s in range(1<<15) if s.bit_count()%2}
    assert basis[1]==X
    every=set()
    square=multiply(X,X)
    for s,row in basis.items():
        assert len(row)==3 and 0 not in row and not every.intersection(row)
        every.update(row)
        assert adj(row)==row
        assert multiply(row,row)==square and square[0]==3
        assert all(m.bit_length()<=N for m in row)
    dictionary={tuple(sorted(row)):s for s,row in basis.items()}
    assert len(dictionary)==len(basis)
    gens=[]
    for t in [*combinations(range(15),2),FOUR]:
        m,z=q(t)
        gens.append((m,z,signmask(m)))
    p=closure(gens[:-1],dictionary,1,basis)
    r=closure(gens,dictionary,1,basis)
    central=basis[U]
    for g in gens:
        m,z,sm=g
        assert gate(g,central)==central
        assert multiply({m:z},central)==multiply(central,{m:z})
    # Direct numerator of U O U*: (I+iQ) O (I-iQ).
    # Full coefficient multiplication, independent of commutation shortcut.
    q4={gens[-1][0]:gens[-1][1]}
    l=add(I,scale(q4,1j))
    assert multiply(l,adj(l))==scale(I,2)
    y=scale(multiply(multiply(l,X),adj(l)),0.5)
    assert y==gate(gens[-1],X)
    assert multiply(y,y)==square and not set(y).intersection(X)
    assert square[0]==3 and multiply(y,X).get(0,0)==0
    z=scale(multiply(multiply(adj(l),y),l),0.5)
    assert z==X
    # Every old reachable witness is blind to this concrete density gap.
    assert all(not set(y).intersection(basis[k]) for k in p['dist'])
    assert multiply(y,y)[0]==3
    def hist(d):
        c=Counter(d.values())
        return [c[i] for i in range(max(c)+1)]
    assert len(r['dist'])==16383 and U not in r['dist']
    assert len(p['dist'])==15
    return dict(pair_polynomials=poly, basis_including_invariant=len(basis),
                distinct_words=len(every), pairs_transitions=p['transitions'],
                pairs_plus_one_transitions=r['transitions'],
                pairs_negative_signs=p['negative_signs'],
                pairs_plus_one_negative_signs=r['negative_signs'],
                pairs_by_step=hist(p['dist']), fixed_four_by_step=hist(r['dist']),
                central_invariant=True, hidden_pair_old_witnesses=len(p['dist']),
                hidden_pair_gap_before=0, hidden_pair_gap_after=2)


if __name__=='__main__':
    print(json.dumps(main(),indent=2))

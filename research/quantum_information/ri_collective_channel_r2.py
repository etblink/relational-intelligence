"""Exact two-qubit correlated phase noise; synthetic RI L1, no physical model."""
import sympy as s
from itertools import product
import json
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-s.I],[s.I,0]]); Z=s.diag(1,-1)
P=dict(zip('IXYZ',(I,X,Y,Z)))
M={a+b:s.kronecker_product(P[a],P[b]) for a,b in product(P,repeat=2)}
K=M['II']; U=[M[k] for k in ('II','IZ','ZI','ZZ')]
Q=s.Matrix([[0,0],[1,0],[0,1],[0,0]])
plus=Q*s.Matrix([1,1]);minus=Q*s.Matrix([1,-1]);rp=plus*plus.T/2;rm=minus*minus.T/2

def channel(A,c):
    c=s.Rational(c)
    weights=((1+c)/4,(1-c)/4,(1-c)/4,(1+c)/4)
    assert sum(weights)==1 and min(weights)>=0
    return sum((w*u*A*u for w,u in zip(weights,U)),s.zeros(4))

def marginal(A,which):
    return s.Matrix(2,2,lambda i,j:sum(A[2*i+k,2*j+k] if which==0 else A[2*k+i,2*k+j] for k in range(2)))

def pt(A):return s.Matrix(4,4,lambda i,j:A[2*(i//2)+j%2,2*(j//2)+i%2])
def expect(A,B):return s.trace(A*B)

def density(A):
    assert A==A.H and s.trace(A)==1 and all(v>=0 for v in A.eigenvals())

out=[]; eig_checks=defects=logical_checks=0
for c in map(s.Rational,['0','1/4','1/2','3/4','1']):
    gains={}
    for name,A in M.items():
        g=1 if all(k in 'IZ' for k in name) else c if all(k in 'XY' for k in name) else 0
        assert channel(A,c)==g*A; eig_checks+=1;gains[name]=g
        if g==0:
            a=(K+A)/4;b=(K-A)/4;density(a);density(b)
            assert channel(a,c)==channel(b,c) and expect(a,A)-expect(b,A)==2
            defects+=1
    # Independent exact linear rank of the entire superoperator on Pauli basis.
    rank=s.Matrix.hstack(*(channel(A,c).reshape(16,1) for A in M.values())).rank()
    assert rank==sum(v!=0 for v in gains.values())
    a=channel(rp,c);b=channel(rm,c);density(a);density(b)
    assert all(marginal(r,idx)==I/2 for r in (a,b) for idx in (0,1))
    assert expect(a,M['XX'])==c and expect(b,M['XX'])==-c
    assert expect(a,M['YY'])==c and expect(a,M['ZZ'])==-1
    eig=pt(a).eigenvals(); expected=sorted([s.Rational(1,2),s.Rational(1,2),c/2,-c/2])
    assert sorted(v for v,n in eig.items() for _ in range(n))==expected
    # All four logical matrix units, not just Bell signs.
    for i,j in product(range(2),repeat=2):
        e=s.zeros(2);e[i,j]=1; A=Q*e*Q.T
        assert channel(A,c)==(1 if i==j else c)*A;logical_checks+=1
    out.append(dict(correlation=str(c),rank=int(rank),blind=16-int(rank),XX_gap=str(2*c),negativity=str(c/2),inversion_gain=None if not c else str(1/c)))
# Classical common fair bit flip: hides both bits individually while preserving parity.
for a,b in product(range(2),repeat=2):
    common=[(a^f,b^f) for f in range(2)];ind=[(a^f,b^g) for f,g in product(range(2),repeat=2)]
    assert all({x[i] for x in common}=={0,1} for i in (0,1))
    assert {x^y for x,y in common}=={a^b} and {x^y for x,y in ind}=={0,1}
# Unknown correlation: distinct input expectations, identical complete output state.
r_half=(3*rp+rm)/4
assert expect(r_half,M['XX'])==s.Rational(1,2) and expect(rp,M['XX'])==1
assert channel(r_half,s.Rational(1))==channel(rp,s.Rational(1,2))
# Local channel identical for all tested correlations on a spanning set of inputs.
local_checks=0
for c in map(s.Rational,['0','1/4','1/2','3/4','1']):
    for A in M.values():
        for idx in (0,1):
            assert marginal(channel(A,c),idx)==marginal(channel(A,0),idx);local_checks+=1
print(json.dumps(dict(rows=out,pauli_eigen_checks=eig_checks,positive_state_defects=defects,logical_matrix_units=logical_checks,local_channel_checks=local_checks,classical_parity_inputs=4,unknown_channel_collision=True),indent=2))

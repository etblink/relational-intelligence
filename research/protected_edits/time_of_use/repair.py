"""Exact revalidation of RWSP-01 when one protected column changes."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys

from sympy import Matrix, Rational, eye, zeros

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check import direct_fit, prepare, require


def correction(d,h,b,projection):
    y = d*b
    z = projection*b
    if y.is_zero_matrix:
        return 'keep',zeros(*d.shape)
    if z.is_zero_matrix:
        a = h.pinv()*b
        require(h*a==b and not (d*h*a).is_zero_matrix,'dependency witness')
        return 'impossible',None
    return 'repair',-y*z.T/(z.T*z)[0]


def controls():
    e,f,g = eye(3).columnspace()
    h = e.row_join(f)
    proj = eye(3)-h*h.pinv()
    old = Matrix([[1,0,0]])
    require((old*f).is_zero_matrix and (old*g).is_zero_matrix,'old protections')
    require(correction(old,h,e,proj)[0]=='impossible','collapse')
    require(correction(old,h,f+g,proj)[0]=='keep','nonzero stable edit')
    norms = {}
    for n in (1,10,100,1000):
        b = e+Rational(1,n)*g
        kind,step = correction(old,h,b,proj)
        require(kind=='repair' and (old+step)*h==old*h and
                ((old+step)*b).is_zero_matrix and step.norm()==n,'retained')
        norms[str(n)] = str(step.norm())
    # Same old constraints and same repaired row, different old null components.
    e,f,g,t = eye(4).columnspace()
    h = e.row_join(f)
    proj = eye(4)-h*h.pinv()
    old = Matrix([[1,0,0,0]])
    other = Matrix([[1,0,7,0]])
    for d in (old,other):
        require(d*h==old*h,'same obligations')
        require((d*t).is_zero_matrix,'old fourth direction')
        _,delta = correction(d,h,e+g,proj)
        require(d+delta==Matrix([[1,0,-1,0]]),'history lost')
    return norms


def main():
    columns = dict(axis1=Matrix([1,0]),axis2=Matrix([0,1]),
                   plus=Matrix([1,1]),minus=Matrix([1,-1]))
    totals = {'same':Counter(),'changed':Counter()}
    counts = {}
    initial = 0
    for data in product((0,1),repeat=4):
        x = Matrix(2,2,data)
        projection = eye(2)-x*x.pinv()
        pinvs = {name:x.row_join(b).pinv() for name,b in columns.items()}
        for before,prior in columns.items():
            decoder = prepare(x,prior)[2]
            for request in product((-1,0,1),repeat=4):
                r = Matrix(2,2,request)
                d = r*decoder
                valid = d*x==r and (d*prior).is_zero_matrix
                require(valid==direct_fit(x,r,prior),'old fit')
                if not valid:
                    continue
                initial += 1
                for name,b in columns.items():
                    kind,step = correction(d,x,b,projection)
                    valid_new = direct_fit(x,r,b)
                    require(valid_new==(kind!='impossible'),'new fit')
                    if valid_new:
                        rhs = zeros(2,2).row_join(-d*b)
                        require(step==rhs*pinvs[name],'minimum norm')
                        require((d+step)*x==r and ((d+step)*b).is_zero_matrix,'replay')
                        require((kind=='keep')==bool(step.is_zero_matrix),'minimality')
                    if before==name:
                        require(kind=='keep','identity')
                    if before!=name:
                        require((kind=='keep')==bool(d.is_zero_matrix),'zero-only retention')
                    totals['same' if before==name else 'changed'][kind] += 1
                    counts.setdefault(before+' to '+name,Counter())[kind] += 1
    require(sum(totals['same'].values())==initial and
            sum(totals['changed'].values())==3*initial,'grid')
    print(json.dumps(dict(initial=initial,totals=totals,by_pair=counts,
                          norm_by_inverse_gap=controls()),indent=2))


if __name__=='__main__':
    main()

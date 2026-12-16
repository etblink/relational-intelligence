"""Exact scalar calibration intervals and logical-qubit affine-row audit."""
from fractions import Fraction as F
from itertools import product
import json


def interval(z, y, eta, eps):
    a, b = max(F(0), z-eta), min(F(1), z+eta)
    l, u = max(F(-1), y-eps), min(F(1), y+eps)
    if a > b or l > u or l > b or u < -b:
        return None
    if a == 0 and l <= 0 <= u:
        return F(-1), F(1)
    if b == 0:
        return None
    lo = max(F(-1), l/(a if l < 0 else b)) if a or l >= 0 else F(-1)
    hi = min(F(1), u/(a if u > 0 else b)) if a or u <= 0 else F(1)
    return lo, hi


def feasible(z, y, eta, eps, x):
    # For fixed x, the possible products c*x form an interval; no division.
    a, b = max(F(0), z-eta), min(F(1), z+eta)
    if a > b or abs(x) > 1:
        return False
    return max(min(a*x, b*x), y-eps) <= min(max(a*x, b*x), y+eps)


def scalar_replay():
    grid = [F(i, 4) for i in range(-4, 5)]
    zs = [F(i, 4) for i in range(-1, 6)]
    ys = [F(i, 4) for i in range(-5, 6)]
    errors = [F(0), F(1, 8), F(1, 4)]
    n = rejected = full = sign = membership = endpoints = 0
    for z, y, eta, eps in product(zs, ys, errors, errors):
        r = interval(z, y, eta, eps); n += 1
        if r is None:
            rejected += 1
        else:
            lo, hi = r
            assert -1 <= lo <= hi <= 1
            assert feasible(z, y, eta, eps, lo) and feasible(z, y, eta, eps, hi)
            endpoints += 2
            full += r == (-1, 1)
            sign += lo > 0 or hi < 0
        for x in grid + [F(i, 16) for i in range(-16,17)]:
            assert feasible(z, y, eta, eps, x) == (r is not None and r[0] <= x <= r[1])
            membership += 1
    truths = 0
    for c, x, eta, eps in product([F(i,4) for i in range(5)], grid, errors, errors):
        for e1,e2 in product((-eta,F(0),eta),(-eps,F(0),eps)):
            r = interval(c+e1,c*x+e2,eta,eps)
            assert r is not None and r[0] <= x <= r[1]
            truths += 1
    return dict(cases=n,rejected=rejected,full_interval=full,strict_sign=sign,grid_membership_checks=membership,endpoint_checks=endpoints,truth_checks=truths)


def read(row, v):
    return row[0]+sum(a*x for a,x in zip(row[1:],v))


def audit():
    xp=(1,0,0); xm=(-1,0,0); yp=(0,1,0); zp=(0,0,1)
    refs=(xp,xm,yp,zp)
    def recover(y):
        b=(y[0]+y[1])/2
        return (b,(y[0]-y[1])/2,y[2]-b,y[3]-b)
    rows=[(F(0),F(3,5),F(0),F(0)), (F(0),F(3,5),F(-4,5),F(0)), (F(1,4),F(1,2),F(0),F(0))]
    for row in rows:
        vals=[read(row,v) for v in refs]
        assert recover(vals)==row
    assert [read(rows[0],v) for v in refs[:2]]==[read(rows[1],v) for v in refs[:2]]
    v=(0,F(1,2),0)
    obs=read(rows[1],v)
    assert obs==F(-2,5) and obs/rows[0][1]==F(-2,3)
    assert read(rows[0],yp)==0 and read(rows[1],yp)==F(-4,5)
    # Exact error bounds for minimal four-preparation affine readout audit.
    eta=F(1,16); count=0
    for row in rows:
        exact=[read(row,v) for v in refs]
        for errors in product((-eta,F(0),eta),repeat=4):
            est=recover([a+b for a,b in zip(exact,errors)])
            assert all(abs(a-b)<=m*eta for a,b,m in zip(est,row,(1,1,2,2)))
            count+=1
    return dict(affine_rows=len(rows),error_patterns=count,hidden_rotation_output=str(obs),incorrect_inferred_x=str(obs/rows[0][1]))


if __name__=='__main__':
    print(json.dumps(dict(scalar=scalar_replay(),audit=audit()),indent=2))

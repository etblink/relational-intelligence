"""Minimum comparisons needed to rule out every consistent successful completion."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations
import vertices

PAIRS = tuple(combinations(range(3),2))


@cache
def possible(rows,radii,h,tol,cap,i,j,d):
    # Fix s_i - s_j = d. The missing coordinate s_k = z varies continuously.
    k = 3-i-j
    s = [F(0)]*3
    s[i] = d
    lo = max(-radii[p]-s[p]-h for p in (i,j))
    hi = min(radii[p]-s[p] for p in (i,j))
    left,right = -radii[k]-h-hi,radii[k]-lo
    if not (lo<=hi and left<=right):
        raise AssertionError('incompatible contrast')
    (x,y) = rows[1]
    a = (-x/(y-x),1/(y-x),F(0))
    b = vertices.cross(*zip(*rows))
    center = -vertices.dot(a,b)/vertices.dot(b,b)

    def bounds(z):
        s[k] = z
        points = vertices.vertices(radii,tuple(s),h,'000',200*z.denominator)
        if not points:
            raise AssertionError('empty')
        lines = [(vertices.dot(a,e),vertices.dot(b,e)) for e in points]
        def half(sign):
            low, high = -float('inf'),float('inf')
            for u,v in lines:
                p,q = sign*u,sign*v
                if q>0:
                    high = min(high,(tol-p)/q)
                elif q<0:
                    low = max(low,(tol-p)/q)
                elif p>tol:
                    return (1,0)
            return low,high
        return half(1),half(-1)

    def fits(upper,lower):
        l,r = max(upper[0],lower[0]),min(upper[1],lower[1])
        if l>r:
            return False
        t = min(max(center,l),r)
        return sum((x+t*y)**2 for x,y in zip(a,b))<=cap

    def search(l,r,L,R,depth):
        # For fixed weights either signed support is concave in z.
        if not (fits(L[0],R[1]) or fits(R[0],L[1])):
            return False
        if depth==0:
            raise AssertionError(('undecided',rows,radii,h,tol,cap,i,j,d,l,r))
        m = (l+r)/2
        if r-l>F(1,200):
            m = F(round(200*m),200)
        M = bounds(m)
        return (fits(*M) or search(l,m,L,M,depth-1) or search(m,r,M,R,depth-1))

    L,R = bounds(left),bounds(right)
    return fits(*L) or fits(*R) or search(left,right,L,R,24)


@cache
def any_history(rows,radii,h,tol,cap):
    w = vertices.response(rows,[(F(0),)*3],F(0))
    if vertices.dot(w,w)>cap:
        return False
    # In two free contrast dimensions some feasible completion is on the
    # boundary if any is feasible. Central symmetry removes opposite signs.
    return any(possible(rows,radii,h,tol,cap,i,j,radii[i]+radii[j]+h)
               for i,j in PAIRS)


def minimum(rows,radii,s,h,tol,cap):
    if not any_history(rows,radii,h,tol,cap):
        return 0
    if not all(possible(rows,radii,h,tol,cap,i,j,s[i]-s[j]) for i,j in PAIRS):
        return 1
    return 2

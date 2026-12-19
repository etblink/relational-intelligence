"""Independent calculation path, same authorship. Use stationarity equations."""
from functools import cache
from pathlib import Path
from fractions import Fraction
import sys

from sympy import Matrix, eye, zeros
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'time_of_use'))
from repair import correction


@cache
def inverse(directions):
    a = Matrix(directions)
    n = len(directions)
    return eye(3).row_join(a.T).col_join(a.row_join(zeros(n,n))).inv()


def nearest(w, directions, values):
    # [I A.T; A 0] [x; multiplier] = [w; values].
    return tuple((inverse(directions)*Matrix(w+values))[:3])


@cache
def archived(previous,r,s,b):
    # Translate the new right-hand side to zero. Keep the old response fixed.
    u,v = Matrix(r),Matrix(s)
    source = Matrix([previous])-b*v.T/v.dot(v)
    kind,step = correction(source,u,v,eye(3)-u*u.T/u.dot(u))
    if kind=='impossible':
        raise AssertionError('independent constraints must be consistent')
    return tuple(Matrix([previous])+step)


def replay(w,r,s,b):
    first = nearest(w,(r,),(0,))
    joint = nearest(w,(r,s),(0,b))
    survivor = nearest(w,(s,),(b,))
    if archived(first,r,s,b)!=joint:
        raise AssertionError('RWSP-07 translation')
    # Normalize exact scalar types before using rows as dictionary keys.
    return tuple(tuple(Fraction(x) for x in row) for row in (first,joint,survivor))

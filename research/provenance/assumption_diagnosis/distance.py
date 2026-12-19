"""Post-primary finite checks for the quadratic distance argument."""
from collections import Counter
from itertools import product
import json

from audit import planted, points, checked


def support(name):
    return {z for z in points if planted(z)[name]!=0}


def verify():
    zero = (0,0,0)
    plane = {z[:3] for z in points if z[3:]==zero}
    assert plane=={z[3:] for z in points if z[:3]==zero}
    directions = {u for u in plane if sum(map(abs,u))==2}
    pure = {u+zero for u in plane} | {zero+u for u in plane}
    joint = {u+v for u,v in product(directions,repeat=2)}
    assert set(points)==pure|joint and pure.isdisjoint(joint)
    assert (len(plane),len(directions),len(pure),len(joint))==(19,6,37,36)
    rows = Counter(u[0] for u in plane)
    sizes = sorted(rows.values(),reverse=True)
    # k full row lines leave degree 2-k on the other lines.
    bounds = {k:sum(sizes[:k])+(len(rows)-k)*(2-k) for k in range(3)}
    pure_lower = len(plane)-max(bounds.values())
    assert pure_lower==9
    # Every two nonopposite transfer directions span the plane.
    for u,v in product(directions,repeat=2):
        det = u[0]*v[1]-u[1]*v[0]
        assert (det==0)==(u==v or all(x==-y for x,y in zip(u,v)))
    mixed_lower = (len(directions)-2)**2
    target = support('cubic')
    assert target<=joint and len(target)==8
    lower = min(pure_lower,len(target),mixed_lower-len(target))
    # Minimum-size nonzero bilinear supports must omit one line on
    # each side, hence are exactly these rank-one rectangles.
    rectangles = {(i,j):{z for z in joint if z[i]*z[j+3]!=0}
                  for i,j in product(range(3),repeat=2)}
    assert len({frozenset(v) for v in rectangles.values()})==9
    assert all(len(v)==mixed_lower for v in rectangles.values())
    ties = [ij for ij,v in rectangles.items() if len(v^target)==lower]
    assert ties==[(1,1)] and rectangles[1,1]==support("mixed")
    nearest = {}
    for name in ("clean","mixed"):
        table = support(name)
        assert checked(tuple(z not in table for z in points))
        delta = sorted(target^table)
        assert len(delta)==lower==8
        nearest[name]=delta
    # An observation halfway to the all-pass record admits both causes.
    halfway = set(sorted(target)[:4])
    assert len(halfway)==len(halfway^target)==4
    return dict(parallel_row_sizes=dict(rows),zero_upper_bounds=bounds,
                minimum_if_nonzero_on_one_plane=pure_lower,
                mixed_support_lower_bound=mixed_lower,
                rectangle_distance_histogram=dict(Counter(len(v^target) for v in rectangles.values())),
                target_rejections=len(target),distance=lower,
                nearest_tables_by_flipped_points=nearest,
                halfway_rejections=sorted(halfway))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(),indent=2,sort_keys=True))

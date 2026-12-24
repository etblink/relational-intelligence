"""RI-LEAN-07. Bounded checks against the existing polynomial evaluator."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "provenance" / "fixed52_column_transfer"))
from check import powers
from polynomial import poly, value


def inputs(d):
    for m in combinations(range(d + 5), 5):
        yield tuple(y-x-1 for x, y in zip((-1,) + m, m + (d+5,)))


def check(target, terms):
    row = [0] * (sum(target) + 1)
    for multiplicity, source in terms:
        if multiplicity:
            assert min(source) >= 0 and sum(source) + 1 == sum(target)
            for index, coefficient in enumerate(poly(source)):
                row[index] += multiplicity * coefficient
    assert tuple(row) == poly(target), target


def main():
    counts = Counter()
    for d in range(11):
        for p, q, r, i, j, k in inputs(d):
            check((p,q,r,i+1,j,k), (
                (2*p, (p-1,q,r,i+1,j,k)),
                (i, (p,q+1,r,i-1,j,k)),
                (j, (p,q,r,i,j-1,k+1))))
            check((p,q,r,i,j+1,k), (
                (2*p, (p-1,q,r,i,j+1,k)),
                (i, (p,q,r,i-1,j,k+1)),
                (j, (p,q,r+1,i,j-1,k))))
            counts["instances_per_pivot"] += 1
    for degree in range(2,12):
        for p,q,r,i,y,z in inputs(degree-2):
            if i:
                continue
            lhs = (p,q,r+1,1,y,z)
            rhs = (p,q,r,0,y+1,z+1)
            assert powers(lhs) == powers(rhs)
            assert sum(lhs) == sum(rhs) == degree
            assert poly(lhs) == poly(rhs)
            counts["rewrite"] += 1
            counts["nonzero_rewrite"] += int(any(poly(lhs)))
    a, b, c = (0,0,0,1,1,1), (0,0,1,1,1,1), (0,0,0,0,2,2)
    assert poly(a) == (0,1,0,0)
    assert poly(b) == poly(c) == (0,2,1,0,0)
    assert value(a,9) == 9 and value(b,9) == value(c,9) == 99
    print(json.dumps(dict(through_degree=11, counts=counts, n9_triangle_without_diagonal=value(a,9),
                          n9_triangle_with_diagonal=value(b,9), n9_replacement=value(c,9)),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()

"""Post hoc checks on the two ways to distinguish angular candidates."""
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement
from math import prod

from test_rule import angular, radial


@cache
def numerator(x, y, z):
    """D_a D_b F in ascending coefficient order."""
    if x <= 1:
        return (prod(range(1, y+x, 2)) * prod(range(1, z+x, 2)),)
    left = numerator(x-2, y, z)
    right = numerator(x-1, y-1, z+1)
    result = [0] * (len(left) + 1)
    for i, v in enumerate(left):
        result[i] += (x-1) * (x+z-2) * v
        result[i+1] += (x-1) * v
    for i, v in enumerate(right):
        result[i] += y * v
    return tuple(result)


def evaluate(t, n):
    return sum(v * n**i for i, v in enumerate(numerator(*t)))


def main():
    tested = 0
    for m in range(5):
        for h in range(6):
            x, y = 2*m, 2*m + 2*h
            for z in range(y, y+8, 2):
                if h == 0:
                    continue  # odd neighbor would be unsorted
                a = (x, y, z)
                b = (x+1, y-1, z-1)
                r = 2-x-z
                assert Fraction(numerator(*b)[-1], numerator(*a)[-1]) == x+1
                assert Fraction(evaluate(b, r), evaluate(a, r)) == Fraction(y-x, y)
                tested += 1
    print("pairs", tested, "witness", numerator(2,4,6), numerator(3,3,5))
    for k in (7, 8):
        triples = [(x,y,z) for x,y,z in combinations_with_replacement(range(k+1), 3)
                   if x % 2 == y % 2 == z % 2]
        nodes = 0
        for x, y, z in triples:
            t = (x,y,z)
            a, b = (x+y)//2, (x+z)//2
            assert len(numerator(*t)) == x//2 + 1
            for j in range(b):
                assert evaluate(t, -2*j) > 0
                nodes += 1
            for n in range(1, x//2 + 2):
                assert evaluate(t, n) == radial(n,a)*radial(n,b)*angular(n,t)
        images = {(0,y+1,z+1) if x == 1 else (x,y,z) for x,y,z in triples}
        print("max, inputs, images, nodes, outside", k, len(triples), len(images),
              nodes, sorted(t for t in images if max(t) > k))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()

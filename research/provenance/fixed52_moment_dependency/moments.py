"""Integer moments of the Gram matrix of nine independent N(0,I) rows."""
from functools import cache
from itertools import permutations
from math import factorial, prod
from fractions import Fraction

EDGES = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))


def edge(a, b):
    return EDGES.index(tuple(sorted((a, b))))


ACTIONS = tuple(tuple(edge(pi[i], pi[j]) for i, j in EDGES)
                for pi in permutations(range(3)))


def canonical(p):
    return min(tuple(p[i] for i in action) for action in ACTIONS)


def even(p):
    return p[3] % 2 == p[4] % 2 == p[5] % 2


def indices(degree, length=6):
    if length == 1:
        yield (degree,)
    else:
        for i in range(degree + 1):
            for tail in indices(degree - i, length - 1):
                yield (i, *tail)


def step(p, a, b, lookup):
    q = list(p)
    q[edge(a, b)] -= 1
    result = 9 * lookup(tuple(q)) if a == b else 0
    for t, (i, j) in enumerate(EDGES):
        multiplicity = q[t]
        if multiplicity and a in (i, j):
            k = edge(b, i + j - a)
            q[t] -= 1
            q[k] += 1
            result += (1 + (i == j)) * multiplicity * lookup(tuple(q))
            q[k] -= 1
            q[t] += 1
    return result


def evaluator(visited):
    def lookup(p):
        return rec(canonical(p)) if even(p) else 0

    @cache
    def rec(p):
        visited.add(p)
        if not any(p):
            return 1
        return step(p, *EDGES[next(i for i, x in enumerate(p) if x)], lookup)

    return lookup


def coefficient(p, integer):
    return Fraction(integer << sum(p[3:]), (1 << sum(p)) * prod(map(factorial, p)))


def exhaustive(cap):
    """Enumerate without using parity or permutation reduction as a shortcut."""
    table = {}
    pivots = 0
    for degree in range(cap + 1):
        for p in indices(degree):
            values = {1} if degree == 0 else set()
            for n, (i, j) in zip(p, EDGES):
                if n:
                    for a, b in {(i, j), (j, i)}:
                        values.add(step(p, a, b, table.__getitem__))
                        pivots += 1
            assert len(values) == 1, (p, values)
            table[p] = values.pop()
            assert (table[p] > 0) == even(p)
    assert all(table[p] == table[canonical(p)] for p in table)
    return table, pivots

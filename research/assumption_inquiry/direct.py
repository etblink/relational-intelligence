"""Query selection from comparison facts alone. Four active reports."""
from functools import lru_cache
from itertools import combinations, product

PAIRS = ("12", "13", "14", "23", "24", "34")
TRIANGLES = tuple(sum(1 << j for j, e in enumerate(PAIRS) if set(e) <= set(t))
                  for t in combinations("1234", 3))


def triples(mask):
    return sum(1 << j for j, t in enumerate(TRIANGLES) if mask & t == t)


@lru_cache(None)
def relation(facts):
    # Contract equalities, then project inequality edges to active pairs.
    ids = {i: i for i in "12345"}
    for x, y, same in facts:
        if same:
            u, v = ids[x], ids[y]
            ids = {k: u if z == v else z for k, z in ids.items()}
    different = {frozenset((ids[x], ids[y])) for x, y, same in facts if not same}
    if any(len(t) == 1 for t in different):
        return None
    free = required = 0
    for j, (x, y) in enumerate(PAIRS):
        if ids[x] != ids[y]:
            free |= 1 << j
        if frozenset((ids[x], ids[y])) in different:
            required |= 1 << j
    return triples(free), triples(required), 63 ^ required


@lru_cache(None)
def combine(a, s):
    if a is None or s is None:
        return None
    possible = a[0] & s[0]
    # In PAIRS the edge disjoint from j is at position 5-j.
    disjoint = any((a[2] >> j & 1) and (s[2] >> (5-j) & 1) for j in range(6))
    can_fail = not a[1] or not s[1] or disjoint
    if not possible and not can_fail:
        raise ValueError("no feasible state")
    answer = 0 if not possible else "?" if can_fail else 1
    return answer, a[1] & s[1]


def after(facts, questions=(), replies=()):
    views = []
    for prefix, given in zip("AS", facts):
        more = tuple((q[1], q[2], v) for q, v in zip(questions, replies) if q[0] == prefix)
        views.append(relation(given+more))
    return combine(*views)


def choose(facts, menu):
    for k in range(3):
        for tests in combinations(menu, k):
            outcomes = [after(facts, tests, bits) for bits in product(range(2), repeat=k)]
            if all(v is None or v[0] != "?" for v in outcomes):
                return tests
    return None

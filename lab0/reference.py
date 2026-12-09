"""Provisional reference A: closed-superset intersection, not independent authorship."""
from itertools import combinations
from .wire import read_case, membership, guard

def intersection(graph, seed):
    carrier = tuple(range(len(graph.facts)))
    required = frozenset(seed)
    result = set(carrier)
    count = 0
    # No forward chaining, worklist or candidate execution.
    for size in range(len(required), len(carrier) + 1):
        for group in combinations(carrier, size):
            q = frozenset(group)
            if not required <= q:
                continue
            if all(not set(rule.premises) <= q or rule.target in q
                   for rule in graph.rules):
                result.intersection_update(q)
                count += 1
    if count == 0:
        raise RuntimeError("invariant: full fact carrier must be closed")
    return tuple(sorted(result))

def infer(raw_case):
    def run():
        g, seed = read_case(raw_case)
        return membership(g, intersection(g, seed))
    return guard(run)

"""Fit a finite representation from positive links in one view."""

from collections import Counter
from fractions import Fraction
from panels import groups, require


def component_codes(vertices, positives):
    # The averaging operator on each component has one eigenvalue of one.
    # A component index preserves its spectral coordinates exactly.
    parent = list(range(vertices))

    def find(vertex):
        while vertex != parent[vertex]:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    for first, second in positives:
        left, right = find(first), find(second)
        parent[max(left, right)] = min(left, right)
    roots = [find(vertex) for vertex in range(vertices)]
    index = {root: code for code, root in enumerate(sorted(set(roots)))}
    return tuple(index[root] for root in roots)


def fit(local, pairs):
    codes = component_codes(len(local), ((local[a], local[b]) for a, b in pairs))
    require(len(set(codes)) == 2048, "state budget")
    return tuple(codes[local[i]] for i in range(len(local)))


def alignment(first, second):
    """Centered linear CKA from the centered component projectors."""
    left_sizes = Counter(first)
    right_sizes = Counter(second)
    intersections = Counter(zip(first, second, strict=True))
    overlap = sum(Fraction(count ** 2, left_sizes[a] * right_sizes[b])
                  for (a, b), count in intersections.items())
    require(len(left_sizes) == len(right_sizes), "expected matched ranks")
    rank = len(left_sizes) - 1
    cka = (overlap - 1) / rank
    permutation_mean = Fraction(rank, len(first) - 1)
    left_pairs = {tuple(vertices) for vertices in groups(first).values()
                  if len(vertices) == 2}
    right_pairs = {tuple(vertices) for vertices in groups(second).values()
                   if len(vertices) == 2}
    shared = len(left_pairs & right_pairs)
    return shared, cka, permutation_mean

"""RI-WD-13. Exact four-switch check. Use Python 3.9+ without -O."""
from collections import Counter
from itertools import combinations, permutations
import json

if not __debug__:
    raise SystemExit("Enable assertions")

A, B, C, D = 1, 2, 4, 8
WORLD = tuple(range(16))
ALL = tuple(range(1, 16))
OTHER = tuple(range(2, 16, 2))
RAW = (B, C, D)


def bit(q, x):
    return bin(q & x).count("1") % 2


def subsets(xs):
    for n in range(len(xs) + 1):
        yield from combinations(xs, n)


def extend(space, q):
    return space | frozenset(u ^ q for u in space)


def span(qs):
    out = frozenset([0])
    for q in qs:
        if q not in out:
            out = extend(out, q)
    return out


def by_equations():
    # Intersect with both level sets of each linear functional.
    supports = {frozenset(WORLD)}
    for q in ALL:
        ones = frozenset(x for x in WORLD if bit(q, x))
        for h in tuple(supports):
            supports.update((h & ones, h - ones))
    supports.discard(frozenset())
    return supports


def by_closure():
    # Inspect all nonempty subsets, testing the translated set for XOR closure.
    for h in subsets(WORLD):
        if h and all(x ^ y ^ h[0] in h for x in h for y in h):
            yield frozenset(h)


def directly(h, qs):
    buckets = {}
    for x in h:
        answer = tuple(bit(q, x) for q in qs)
        buckets.setdefault(answer, set()).add(x & 1)
    return {len(s) == 1 for s in buckets.values()}


def known(h):
    return frozenset(q for q in WORLD if len({bit(q, x) for x in h}) == 1)


def table(qs, spaces):
    # Each subset receives the shortest basis found in the full menu.
    return tuple(spaces[span(s)] for s in qs)


def profile_counts(profiles):
    counts = Counter(profiles.values())
    return dict(classes=len(counts), fixed_bits=(len(counts)-1).bit_length(),
                class_size_histogram=dict(sorted(Counter(counts.values()).items())))


def main():
    supports = by_equations()
    assert supports == set(by_closure())
    open_h = sorted((h for h in supports if {x & 1 for x in h} == {0, 1}),
                    key=lambda h: tuple(sorted(h)))
    bases = {}
    for s in subsets(ALL):
        bases.setdefault(span(s), s)
    # Equal spans also give identical partitions, checked on all differences.
    nullsets = {v: {x for x in WORLD if all(not bit(q, x) for q in qs)}
                for v, qs in bases.items()}
    for s in subsets(ALL):
        assert {x for x in WORLD if all(not bit(q, x) for q in s)} == nullsets[span(s)]
    menus = dict(now=[()], single=[()] + [(q,) for q in RAW],
                 raw=list(subsets(RAW)), parity_BCD=list(subsets(OTHER)),
                 parity_ABCD=list(subsets(ALL)))
    coords = {name: table(qs, bases) for name, qs in menus.items()}
    labels = {name: {} for name in menus}
    hazards = set()
    updates = renamings = 0
    raw_sets = menus['raw']
    for h in open_h:
        u = known(h)
        risk = frozenset(A ^ row for row in u)
        assert 0 not in risk and A in risk
        hazards.add(risk)
        pred = {}
        for v, s in bases.items():
            pred[s] = bool(risk & v)
            assert directly(h, s) == {pred[s]}
        assert frozenset(q for q in ALL if pred[(q,)]) == risk
        for name, cs in coords.items():
            labels[name][h] = bytes(pred[c] for c in cs)
        # Every raw branch is the old profile with the observed row adjoined.
        for q in RAW:
            for value in (0, 1):
                child = [x for x in h if bit(q, x) == value]
                if child:
                    for s in raw_sets:
                        assert directly(child, s) == {pred[bases[span(s + (q,))]]}
                        updates += 1
        for perm in permutations(RAW):
            def rename(x):
                return (x & 1) | sum(r for q, r in zip(RAW, perm) if x & q)
            new_h = frozenset(map(rename, h))
            assert new_h in supports
            for s in raw_sets:
                assert directly(new_h, tuple(map(rename, s))) == {pred[s]}
                renamings += 1
    stats = {k: dict(report_sets=len(menus[k]), **profile_counts(hs))
             for k, hs in labels.items()}
    assert len(hazards) == stats['parity_ABCD']['classes'] == 51
    for a, b in zip(menus, list(menus)[1:]):
        # Each richer state identifies one coarser state.
        assert len({(labels[a][h], labels[b][h]) for h in open_h}) == stats[b]['classes']
    def support(*rows):
        return frozenset(x for x in WORLD if all(not bit(q, x) for q in rows))
    def rawflags(h):
        return list(labels['raw'][h])
    x, y = support(A ^ B ^ C), support(A ^ B ^ D)
    assert labels['single'][x] == labels['single'][y] and rawflags(x) != rawflags(y)
    assert directly(x, (B, C)) == {True} and directly(y, (B, C)) == {False}
    l, r = support(A ^ B, C), support(A ^ B, D)
    assert rawflags(l) == rawflags(r)
    assert directly(l, (B ^ C,)) == {True} and directly(r, (B ^ C,)) == {False}
    nonlinear = {x for x in WORLD if bit(A, x) == bit(B, x)*bit(C, x)}
    assert nonlinear not in supports and directly(nonlinear, (B,)) == {False, True}
    # Negative control. Even the full profile forgets which value will follow.
    opposite = frozenset(x ^ A for x in l)
    assert labels['parity_ABCD'][l] == labels['parity_ABCD'][opposite]
    assert {a & 1 for a in opposite if not a & B} == {1}
    assert {a & 1 for a in l if not a & B} == {0}
    return dict(affine_supports=len(supports), A_ambiguous=len(open_h),
                distinct_spans=len(bases), direct_span_checks=len(open_h)*len(bases),
                raw_update_checks=updates, raw_permutation_checks=renamings,
                menus=stats, raw_order=[''.join('ABCD'[q.bit_length()-1] for q in s)
                                        or 'none' for s in raw_sets],
                joint_example=[rawflags(x), rawflags(y)],
                comparison_example=[rawflags(l), rawflags(r)],
                nonlinear_B_branches=['fixed','open'], opposite_values_same_profile=True)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))

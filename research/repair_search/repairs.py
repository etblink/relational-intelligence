"""Derive minimal changes to a one-parent, accurate-copy explanation."""
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linked_projects"))
from images import ALL, catalog, check, core, table, write

NAMES = "BCDY"
LINKS = list(combinations(range(4), 2))
COPIED = 84 | (239 << 9)
FULL = (1 << 18)-1
ENTRY = (0, 511, 511 << 9, 0)


def bits(n):
    while n:
        yield n & -n
        n &= n-1


def show(g):
    return "".join(x for i, x in enumerate(NAMES) if g >> i & 1)


def cells(m):
    return " ".join("CD"[j//9]+str(j%9//3)+str(j%3) for j in range(18) if m >> j & 1)


def links(blocks):
    return sum(1 << j for j, (a, b) in enumerate(LINKS)
               if not any(g >> a & g >> b & 1 for g in blocks))


def named(partition):
    return "/".join(sorted(show(g) for g in partition))


def supports():
    past, _, ids = catalog()
    def get(x, n):
        k = core(table(x, n, n))
        return ALL if k in past else ids[k]
    return [get(c, 3) for c in range(512)], [get(y, 4) for y in (0x12de, 0x12df)]


def search(target=None, locked=False):
    three, targets = supports()
    ym = targets[0] | targets[1] if target is None else targets[target]

    @lru_cache(None)
    def possibilities(x, untrusted):
        if not untrusted:
            return three[x]
        j = untrusted & -untrusted
        return possibilities(x, untrusted-j) | possibilities(x ^ j, untrusted-j)

    def compatible(g, free):
        m = ALL
        if g & 1:
            m &= three[10]
        if g & 2:
            m &= possibilities(84, free & 511)
        if g & 4:
            m &= possibilities(239, free >> 9)
        if g & 8:
            m &= ym
        return m

    def conflict(block, free):
        # Discard irrelevant reports, then irrelevant trusted entries.
        g, omitted = block, free
        for b in bits(block):
            if not compatible(g ^ b, omitted):
                g ^= b
        editable = sum(ENTRY[i] for i in range(4) if g >> i & 1)
        for b in bits(editable & ~free):
            if not compatible(g, omitted | b):
                omitted |= b
        return g, editable & ~omitted

    found, visited, causes = {}, set(), Counter()

    def refine(blocks, free):
        loss = free | (links(blocks) << 18)
        if loss in visited or any(s & loss == s for s in found):
            return
        visited.add(loss)
        bad = next((g for g in blocks if not compatible(g, free)), None)
        if bad is None:
            for s in list(found):
                if loss & s == loss:
                    del found[s]
            found[loss] = (blocks, free)
            return
        g, evidence = conflict(bad, free)
        causes[show(g), cells(evidence)] += 1
        # Every eventual refinement must release an implicated entry
        # or separate some members of this inconsistent group.
        part = (bad-1) & bad
        while part:
            other = bad ^ part
            if part < other and part & g and other & g:
                refine(tuple(sorted((part, other, *(k for k in blocks if k != bad)))), free)
            part = (part-1) & bad
        if not locked:
            for b in bits(evidence):
                refine(blocks, free | b)

    refine((15,), 0)
    # An inclusion-minimal relaxation forces every released cell to flip.
    # Otherwise it could be retained at no cost.
    for blocks, free in found.values():
        check(all(compatible(g, free) for g in blocks), "inconsistent")
        for b in bits(free):
            check(not all(compatible(g, free ^ b) for g in blocks), "gratuitous change")
        for a, b in combinations(blocks, 2):
            check(not compatible(a | b, free), "mergeable")
    return list(found.values()), causes, len(visited)


def examples(blocks, x, three, targets):
    for a, m in enumerate(targets):
        sets = three[10], three[x & 511], three[x >> 9], m
        parents = []
        for name in named(blocks).split("/"):
            common = ALL
            for k in name:
                common &= sets[NAMES.index(k)]
            if not common:
                break
            parents.append((common & -common).bit_length()-1)
        else:
            yield a, parents


def run():
    three, targets = supports()
    rows, conflicts, frontier = [], [], []
    for scope, answer, locked in (("clean", None, True), ("visible", None, False),
                                  ("S", 0, False), ("A", 1, False)):
        repairs, causes, n = search(answer, locked)
        counts = Counter()
        for blocks, free in sorted(repairs, key=lambda x: (len(x[0]), named(x[0]), x[1])):
            x = COPIED ^ free
            witnesses = {a: " ".join(map(str, p)) for a, p in examples(blocks, x, three, targets)
                         if answer is None or a == answer}
            check(witnesses, "no literal witness")
            rows.append((scope, named(blocks), free.bit_count(), cells(free), x & 511, x >> 9,
                         witnesses.get(0, "-"), witnesses.get(1, "-")))
            counts[len(blocks), free.bit_count(), "".join("SA"[a] for a in witnesses)] += 1
        for k in range(1, 5):
            cost = min((f.bit_count() for blocks, f in repairs if len(blocks) <= k), default=-1)
            frontier.append((scope, k, cost))
        conflicts.extend((scope, g, where, v) for (g, where), v in sorted(causes.items()))
        print(scope, "visited", n, "minimal", len(repairs), "by groups, changes, allowed", sorted(counts.items()))
    write("repairs.csv", "scope groups flips positions C D S_parents A_parents", rows)
    write("conflicts.csv", "scope reports trusted_cells uses", conflicts)
    write("frontier.csv", "scope max_groups least_flips", frontier)

"""Propose with a hypothesis. Retain only a fully observed example."""
import csv
from collections import Counter
from itertools import combinations, permutations, product
from functools import lru_cache
from learn import least, rival
from inquire import observe


def read(name):
    with open(name) as f:
        return list(csv.DictReader(f))


def canonical(x):
    rows = sorted({tuple(x >> (4*i+j) & 1 for j in range(4)) for i in range(4)})
    return min(tuple(sorted(zip(*p))) for p in permutations(set(zip(*rows))))


def placements(t):
    out = set()
    for rows in permutations(range(4), len(t)):
        for cols in permutations(range(4), len(t[0])):
            mask, value = 0, 0
            for a, i in enumerate(rows):
                for b, j in enumerate(cols):
                    bit = 1 << (4*i+j)
                    mask |= bit
                    if t[a][b]:
                        value |= bit
            if mask & 1 == 0:
                out.add((mask, value))
    return out


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def complete_truth(x):
    # Separate reference by direct row and column counts on all 3x3 cuts.
    # Codes 1 and 2 indicate the common count of A in each row and column.
    facts = 0
    for rows, cols in CUTS:
        sums = [(x & r).bit_count() for r in rows]
        n = sums[0]
        if n in (1, 2) and sums == [n]*3 and all((x & c).bit_count() == n for c in cols):
            facts |= n
    return facts


def cuts():
    for rr, cc in product(combinations(range(4), 3), repeat=2):
        rows = [sum(1 << (4*i+j) for j in cc) for i in rr]
        cols = [sum(1 << (4*i+j) for i in rr) for j in cc]
        yield rows, cols


CUTS = list(cuts())


def run():
    history = [(int(r["rows"]), int(r["columns"]), int(r["pass_bits"]))
               for r in read("archive.csv")]
    tree = {(int(r["observed"][1:], 16), int(r["passes"][1:], 16)):
            int(s) if s.isdigit() else s for r in read("tree.csv") for s in [r["next_or_leaf"]]}
    p, _ = least(history)
    extras = rival(p)[0]-p
    templates = sorted({canonical(x) for x in extras})
    print("templates", templates)
    check(len(templates) == 2, "reference scope")
    candidates = {}
    for t in templates:
        label = sum(t[0])
        check(label in (1, 2) and all(sum(v) == label and len(v) == 3
                                    for v in (*t, *zip(*t))), "unexpected template")
        for witness in placements(t):
            candidates[witness] = label
    by_table = {x: [(m, a) for m, a in candidates if x & m == a] for x in extras}

    @lru_cache(maxsize=32768)
    def proposal(mask, passed):
        possible = [(m, a) for w in extras if w & mask == passed for m, a in by_table[w]]
        if not possible:
            return 0, 0
        m, a = min(possible, key=lambda item: ((item[0] & ~mask).bit_count(), *item))
        unknown = m & ~mask
        if not unknown:
            return 0, candidates[m, a]
        return unknown & -unknown, 0

    def follow(mask, passed, ask, guided):
        while True:
            if guided:
                bit, answer = proposal(mask, passed)
            else:
                answer = next((t for (m, a), t in candidates.items()
                               if m & mask == m and m & passed == a), 0)
                free = 65534 & ~mask
                bit = 0 if answer else free & -free
            if not bit:
                return answer, mask, passed
            check(not bit & mask and 1 < bit < 65536, "invalid inquiry")
            mask |= bit
            if ask(bit.bit_length()-1):
                passed |= bit

    truth = [complete_truth(w) for w in range(65536)]
    check(not any(truth[w] for w in p), "old policies")
    check({truth[w] for w in extras} == {1, 2}, "both patterns required")

    @lru_cache(maxsize=65536)
    def certain(mask, passed):
        free = 65535 ^ mask
        part = free
        common = 3
        while True:
            common &= truth[passed | part]
            if not part or not common:
                return common
            part = (part-1) & free

    counts = Counter()
    examples = {}
    for x in range(65536):
        def ask(j):
            return (x >> j) & 1
        m, a, leaf = observe(tree, ask)
        if leaf == "inside":
            continue
        check(x not in p, "unsafe rejection")
        group = "extra" if x in extras else "beyond"
        initial = certain(m, a)
        limit = truth[x] & truth[x ^ 1]
        check(not initial & ~limit, "nonmonotone")
        for method in ("guided", "ordered"):
            learned, mask, passed = follow(m, a, ask, method == "guided")
            check(not learned & ~certain(mask, passed), "unsupported addition")
            check(not mask & 1 and x & mask == passed, "hidden bit or bad answer")
            key = group, method, bool(initial), bool(limit), bool(learned), (mask ^ m).bit_count()
            counts[key] += 1
            if group == "extra":
                examples.setdefault((method, bool(limit), bool(learned)),
                                    (f"m{x:04x}", f"m{m:04x}", f"m{mask:04x}", learned))
    with open("revision.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow("group method forced_before forced_at_15 retained more_replies tables".split())
        for k in sorted(counts):
            writer.writerow((*k, counts[k]))
    print("group method projects forced_before forced_at_15 retained more_replies replies_on_success")
    for group, method in product(("extra", "beyond"), ("guided", "ordered")):
        rows = [(n, b, c, r, d) for (g, mode, b, c, r, d), n in counts.items()
                if (g, mode) == (group, method)]
        print(group, method, *(sum(n*field for n, field in pairs) for pairs in
              zip(*[[(n, v) for v in (1, b, c, r, d, r*d)] for n, b, c, r, d in rows])))
    print("examples", sorted(examples.items()))


if __name__ == "__main__":
    run()

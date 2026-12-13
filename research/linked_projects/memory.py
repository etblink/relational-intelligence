"""A memory of distinct small projects with an explicit bound on bad reports."""
from collections import Counter, defaultdict
from functools import lru_cache
from images import ALL, catalog, check, core, images, sources, table, write


def positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def deletions(e):
    return [e ^ (1 << i) for i in positions(e)]


def as_word(rows):
    return sum((v == "A") << k for k, v in enumerate("".join(rows)))


def run():
    past, _, supports = catalog()
    keys = sorted({core(table(b, 3, 3)) for b in range(512)} - past)
    n = len(keys)
    check(n == 12, keys)
    write("patterns.csv", "id pattern code sources",
          ((i, "/".join(k), as_word(k), supports[k].bit_count()) for i, k in enumerate(keys)))

    def allowed(k):
        return ALL if k in past else supports[k]

    # Both answers must be possible without small reports.
    inputs = defaultdict(list)
    for v in range(0, 65536, 2):
        a, b = core(table(v)), core(table(v+1))
        if allowed(a) and allowed(b):
            inputs[a, b].append(v)
    pairs = list(inputs)
    support = [(allowed(a), allowed(b)) for a, b in pairs]
    print("initially ambiguous", sum(map(len, inputs.values())), "paired cores", len(pairs))

    @lru_cache(None)
    def possible(m):
        # Each bit here indexes an ordered pair of possible target cores.
        return tuple(sum(1 << j for j, p in enumerate(support) if m & p[a]) for a in range(2))

    exact, tolerant = [ALL], [ALL]
    for e in range(1, 1 << n):
        i = next(positions(e))
        prev = e ^ (1 << i)
        t = supports[keys[i]]
        exact.append(exact[prev] & t)
        tolerant.append(exact[prev] | (tolerant[prev] & t))
        check(tolerant[e] == union(exact[d] for d in deletions(e)), "removal test")

    @lru_cache(None)
    def comparable(k):
        return sum(1 << i for i, b in enumerate(keys) if k in images(b) or b in images(k))

    ordered = sorted(range(1, 1 << n), key=lambda e: (e.bit_count(), e))
    for budget, memory in enumerate((exact, tolerant)):
        counts = Counter()
        examples = {}
        for e in ordered:
            ds = deletions(e)
            size = e.bit_count()
            if not memory[e]:
                if all(memory[d] for d in ds):
                    counts[size, "inconsistent"] += 1
                    examples.setdefault("conflict", list(positions(e)))
                continue
            counts[size, "possible"] += 1
            pair = possible(memory[e])
            # A decision is minimal exactly if every deletion admits both answers.
            restored = (1 << len(pairs))-1
            for d in ds:
                u, v = possible(memory[d])
                restored &= u & v
            for bit in (0, 1):
                for j in positions(pair[bit] & ~pair[1-bit] & restored):
                    y = pairs[j][bit]
                    vs = inputs[pairs[j]]
                    counts[size, "minimal"] += len(vs)
                    actual = memory[e] & support[j][bit]
                    if "largest" not in examples or size > len(examples["largest"][0]):
                        examples["largest"] = (list(positions(e)), f"m{vs[0]:04x}", "SA"[bit])
                    if y in past or comparable(y) & e:
                        continue
                    counts[size, "incomparable"] += len(vs)
                    # Even under perfect trust no single report resolves this target.
                    if any(not (support[j][1-bit] & supports[keys[i]]) for i in positions(e)):
                        continue
                    counts[size, "weak_singles"] += len(vs)
                    if actual.bit_count() <= 1 or not (actual & exact[e]):
                        continue
                    counts[size, "multiple_sources"] += len(vs)
                    detail = (size, len(y[0]) == 4, len(y) == 4, vs[0], e, bit)
                    if "joint" not in examples or detail < examples["joint"][0]:
                        examples["joint"] = (detail, list(positions(e)), f"m{vs[0]:04x}", "SA"[bit],
                                             actual.bit_count(), (actual & exact[e]).bit_count())
        fields = ["possible", "inconsistent", "minimal", "incomparable", "weak_singles", "multiple_sources"]
        write(f"memory{budget}.csv", "size " + " ".join(fields),
              ((s, *(counts[s, f] for f in fields)) for s in range(1, n+1)))
        print("budget", budget, "examples", examples)
        print("total by column", [sum(counts[s, f] for s in range(1, n+1)) for f in fields])

    # Changing one observed cell can replace one canonical pattern by another.
    for e in ordered:
        if not exact[e]:
            continue
        left = possible(exact[e])
        for i in positions(e):
            old = as_word(keys[i])
            for pos in range(9):
                changed = core(table(old ^ (1 << pos), 3, 3))
                if changed not in keys:
                    continue
                k = keys.index(changed)
                if e & (1 << k):
                    continue
                f = (e ^ (1 << i)) | (1 << k)
                right = possible(exact[f])
                for bit in (0, 1):
                    flips = left[bit] & ~left[1-bit] & right[1-bit] & ~right[bit]
                    if flips:
                        j = next(positions(flips))
                        v = inputs[pairs[j]][0]
                        check(tolerant[e] & exact[f] == exact[f], "repair beyond budget")
                        print("reversal", list(positions(e)), "replace", i, "at", pos, "by", k,
                              "target", f"m{v:04x}", "from", "SA"[bit], "to", "AS"[bit])
                        return
    print("no reversal")


def union(values):
    result = 0
    for m in values:
        result |= m
    return result

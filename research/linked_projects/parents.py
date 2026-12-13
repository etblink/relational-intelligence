"""Relax one common parent to a catalog with two slots."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from images import ALL, SOURCE, catalog, check, core, images, sources, table, write
from memory import deletions, positions, union


def classes():
    # For each partition, the two orientations of a balanced row.
    panels = {low + (u << 4) + (v << 8) + (w << 12)
              for classes in permutations(((3, 12), (5, 10), (9, 6)))
              for u, v, w in product(*classes) for low in range(0, 16, 2)}
    check(len(panels) == 384, "report count")
    orders = [(0,) + p for p in permutations((1, 2, 3))]
    while panels:
        y = SOURCE if SOURCE in panels else min(panels)
        plain = {sum(((y >> (4*i+j)) & 1) << k for k, (i, j) in enumerate(product(rr, cc)))
                 for rr, cc in product(orders, repeat=2)}
        reverse = {x ^ 65534 for x in plain} - plain
        check((plain | reverse) <= panels, "overlap")
        panels -= plain | reverse
        yield y, plain, reverse


def options(z, past, keys):
    support = Counter()
    for i, x in enumerate(sources()):
        for k in images(core(table(x ^ SOURCE ^ z))):
            support[k] |= 1 << i
    # A historical project imposes no restriction on the parent choices.
    for k in past:
        support[k] = ALL
    profiles = [sum(1 << j for j, k in enumerate(keys) if (support[k] >> i) & 1)
                for i in range(160)]
    exact = [ALL]
    for h in range(1, 4096):
        j = next(positions(h))
        exact.append(exact[h ^ (1 << j)] & support[keys[j]])
    for one in (exact, [ALL] + [union(exact[d] for d in deletions(h)) for h in range(1, 4096)]):
        # An individual parent i can explain the target iff a second parent
        # can cover the reports left over after using i wherever possible.
        two = [ALL if m else sum(1 << i for i, p in enumerate(profiles) if one[h & ~p])
               for h, m in enumerate(one)]
        yield support, one, two


def outcome(m, a, b):
    return ("conflict", "S", "A", "ambiguous")[bool(m & a)+2*bool(m & b)]


def run():
    past, _, _ = catalog()
    keys = sorted({core(table(b, 3, 3)) for b in range(512)} - past)
    targets = Counter()
    first = {}
    for y in range(0, 65536, 2):
        k = core(table(y)), core(table(y+1))
        targets[k] += 1
        first.setdefault(k, y)
    totals, example = Counter(), Counter()
    rows, membership, printed = [], [], set()
    for z, plain, reverse in classes():
        mult = len(plain)+len(reverse)
        label = f"m{z:04x}"
        for flip, group in enumerate((plain, reverse)):
            membership.extend((f"m{x:04x}", label, flip) for x in sorted(group))
        for t, (s, one, two) in enumerate(options(z, past, keys)):
            weights = Counter()
            for (a, b), n in targets.items():
                if s[a] and s[b]:
                    weights[s[a], s[b]] += n
            initial = sum(weights.values())

            @lru_cache(None)
            def score(m):
                if not m or m == ALL:
                    return 0, initial if m else 0
                resolved = ambiguous = 0
                for (a, b), n in weights.items():
                    if m & a and m & b:
                        ambiguous += n
                    elif m & (a | b):
                        resolved += n
                return resolved, ambiguous

            n1 = sum(map(bool, one))
            n2 = sum(map(bool, two)) - n1
            gained = [h for h, m in enumerate(two) if score(m)[0]]
            check(all(not one[h] for h in gained), "free parent")
            shortest = min((h.bit_count() for h in gained), default=0)
            left_open = sum(bool(m and not one[h] and score(m)[1]) for h, m in enumerate(two))
            stats = dict(one=n1, two_only=n2, neither=4096-n1-n2, gain1=sum(score(m)[0] for m in one),
                         gain2=sum(score(m)[0] for m in two), histories2=len(gained), open2=left_open)
            rows.append((label, mult, t, initial, *stats.values(), shortest))
            totals.update({(t, key): value*mult for key, value in stats.items()})
            if gained and t not in printed:
                h = min(gained, key=lambda x: (x.bit_count(), x))
                m = two[h]
                a, b = next((a, b) for a, b in targets if s[a] and s[b] and bool(m & s[a]) != bool(m & s[b]))
                print(label, "budget", t, "reports", list(positions(h)), f"m{first[a,b]:04x}",
                      outcome(m, s[a], s[b]), "individual parents", m.bit_count(),
                      "remaining ambiguous", score(m)[1])
                printed.add(t)
            # For the fixed three-project example, swap the labels back
            # when the source panel was related to z by complementation.
            for flip, group in enumerate((plain, reverse)):
                e = sum(1 << keys.index(core(table(b ^ (511*flip), 3, 3))) for b in (351, 95, 143))
                a, b = [s[core(table(y ^ (65535*flip)))] for y in (54, 55)]
                for limit, masks in enumerate((one, two), 1):
                    example[t, limit, outcome(masks[e], a, b)] += len(group)
            score.cache_clear()
    write("classes.csv", "report representative exchanged", membership)
    write("parents.csv", "representative multiplicity budget initial one two_only neither gain1 "
          "gain2 histories2 open2 shortest", rows)
    print("representatives", len(rows)//2)
    print("weighted totals", sorted(totals.items()))
    print("fixed three reports", sorted(example.items()))

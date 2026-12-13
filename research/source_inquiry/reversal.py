"""Search for positive evidence that forces withdrawal and then reversal."""
from collections import Counter
from itertools import combinations
from families import check, core, domain, first, positions, positive, table, write


def partials(keys):
    # For each partial project store the possible nonhistorical questions it
    # could instantiate. Any historical completion makes it uninformative.
    tags = [core(table(c, 3, 3)) for c in range(512)]
    labels = [0 if k not in keys else 1 << keys.index(k) for k in tags]
    best = {}
    for mask in sorted(range(512), key=int.bit_count):
        possible = Counter()
        for c, tag in enumerate(labels):
            possible[c & mask] |= tag if tag else 4096
        for observed, types in possible.items():
            if types < 4096:
                best.setdefault(types, (mask.bit_count(), mask, observed))
    return best


def run():
    keys, _, yes, cases, examples = domain()
    partial = partials(keys)
    print("cheapest cost per distinct constraint", sorted(Counter(v[0] for v in partial.values()).items()))
    possible = {m: combine(yes[i] for i in positions(m)) for m in partial}
    mask = combine(r for _, _, r in cases)
    # Intersections are conditions on the *same* unknown family.
    records = sorted((partial[a][0]+partial[b][0], a, b, possible[a] & possible[b])
                     for a, b in combinations(partial, 2) if possible[a] & possible[b] & mask)
    print("distinct useful constraints", len(partial), "pairs", len(records))
    histogram, chosen = Counter(), {}
    size_sets = [sum(1 << v for v in range(4096) if v.bit_count() == d) for d in range(13)]
    for (h, o, r), n in cases.items():
        admissible = positive(r, yes) & ~positive(o, yes)
        least = next((d for d, z in enumerate(size_sets) if admissible & z), -1)
        if least != 2:
            check(least == -1 or least > 2, "single project reversal")
            histogram[least, -1] += n
            continue
        best = next((item for item in records if item[3] & r and not item[3] & o), None)
        check(best is not None, "complete pair missing")
        cost, a, b, test = best
        histogram[least, cost] += n
        item = examples[h, o, r]
        steps = []
        active = o | r
        for t in (a, b):
            active &= possible[t]
            steps.append((partial[t], list(positions(t)),
                          *((active & z).bit_count() for z in (h, o, r))))
        rank = (cost, steps[0][2] != 0, steps[0][4] == 0, item[1:])
        if not chosen or rank < chosen["rank"]:
            chosen = dict(rank=rank, input=item, steps=steps, final_reply=first(test & r))
    write("reversal.csv", "minimum_projects cells_with_two inputs",
          ((d, k, n) for (d, k), n in sorted(histogram.items())))
    print("cheapest example", chosen)


def combine(values):
    result = 0
    for v in values:
        result |= v
    return result

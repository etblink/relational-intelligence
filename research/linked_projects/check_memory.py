"""Verify whole histories as sets of labelled targets, without core matching."""
import csv
from itertools import combinations
from reference import read, bits, parents, maps, join, check_sizes, swap, ARCHIVE


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify_table(predictions, budget, exact, related, profiles, family):
    rows = read(f"memory{budget}.csv")
    counts = [[0]*6 for _ in rows]
    initially_open = exact[0] & swap(exact[0])
    for h, allowed in enumerate(predictions):
        if not h:
            continue
        ids = [i for i in range(12) if h & (1 << i)]
        row = counts[len(ids)-1]
        smaller = [predictions[h ^ (1 << i)] for i in ids]
        if not allowed:
            row[1] += int(all(smaller))
            continue
        row[0] += 1
        chosen = initially_open & allowed & ~swap(allowed)
        for m in smaller:
            chosen &= swap(m)
        row[2] += chosen.bit_count()
        if not chosen:
            continue
        for i in ids:
            chosen &= ~related[i]
        row[3] += chosen.bit_count()
        for i in ids:
            chosen &= swap(exact[1 << i])
        row[4] += chosen.bit_count()
        if not chosen:
            continue
        # Count candidates supported by at least two literal sources and
        # at least one fully compatible source, even if one report may be bad.
        once = twice = 0
        for can_make, targets in zip(profiles, family):
            if (h & ~can_make).bit_count() <= budget:
                twice |= once & targets
                once |= targets
        row[5] += (chosen & twice & exact[h]).bit_count()
    for row, line in zip(rows, counts):
        require(list(map(int, list(row.values())[1:])) == line, (budget, row, line))
    print("budget", budget, "all six columns agree at all sizes", flush=True)


def run():
    src = list(parents())
    past = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    p3, p4 = [join(maps(t, n) for t in past) for n in (3, 4)]
    small = [maps(t, 3) for t in src]
    family = [maps(t, 4) | p4 for t in src]
    keys = [int(r["code"]) for r in read("patterns.csv")]
    reps, containing, _, _ = check_sizes()
    require(len(set(reps[b] for b in keys)) == len(keys) == 12, "patterns")
    outside = {reps[b] for b in range(512) if not (p3 >> b & 1)}
    require(outside == {reps[b] for b in keys}, "missing nonhistorical pattern")
    related = [p4 | maps(bits(b, 3, 3), 4) | containing[reps[b]] for b in keys]
    profiles = [sum(1 << i for i, b in enumerate(keys) if (m >> b) & 1) for m in small]
    # Build the full set of labelled targets for each exact history by
    # unioning source families and propagating from supersets to subsets.
    exact = [0]*4096
    for h, targets in zip(profiles, family):
        exact[h] |= targets
    for i in range(12):
        for h in range(4096):
            if h & (1 << i):
                exact[h ^ (1 << i)] |= exact[h]
    tolerant = [exact[0]] + [join(exact[h ^ (1 << i)] for i in range(12) if (h >> i) & 1)
                              for h in range(1, 4096)]
    verify_table(exact, 0, exact, related, profiles, family)
    verify_table(tolerant, 1, exact, related, profiles, family)

    def counts(reports, visible, fault):
        viable = [a for m, a in zip(small, family)
                  if sum(not (m >> b & 1) for b in reports) <= fault]
        return (len(viable), *(sum((a >> y) & 1 for a in viable) for y in (visible, visible+1)))

    with open("examples.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("visible reports errors sources support_S support_A".split())
        for n in range(4):
            for group in combinations(keys[:3], n):
                totals = counts(group, 54, 0)
                require((totals[1] == 0) == (n >= 2) and totals[2] > 0, group)
                w.writerow(("m0036", "/".join(map(str, group)) or "-", 0, *totals))
        totals = counts(keys[:3], 54, 1)
        require(totals[1:] == (0, 15), totals)
        w.writerow(("m0036", "/".join(map(str, keys[:3])), 1, *totals))
        require(reps[keys[0] ^ 1] == reps[keys[4]], "relabel correction")
        for code in (keys[0], keys[0] ^ 1):
            for k in (0, 1):
                totals = counts([code], 0x13e, k)
                expected = (True, True) if k else (code != keys[0], code == keys[0])
                require(tuple(map(bool, totals[1:])) == expected, totals)
                w.writerow(("m013e", code, k, *totals))
    print("three-report example, one-bit reversal and cautious abstentions verified")

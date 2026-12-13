"""Full execution with raw-source and convention callbacks. Reference by profiles."""
from collections import Counter
import csv
from decide import schedule, evaluate
from panels import panels, opposites, covers


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(path):
    with open(path) as src:
        return list(csv.DictReader(src))


def regular(x):
    # Use the profile count characterization instead of the archive.
    rows = len({(x >> i) & 15 for i in (0, 4, 8, 12)})
    cols = len({(x >> i) & 4369 for i in range(4)})
    return min(rows, cols) <= 2 and max(rows, cols) <= 3


def matching(diff):
    # Every isolated change that reverses the verdict is mandatory.
    singles = diff[0].bit_count()+sum(row & 1 for row in diff)
    edges = {r: [e for e in range(1, 16) if line >> e & 1 and not diff[0] >> e & 1]
             for r, line in enumerate(diff[1:]) if not line & 1}
    owner = {}

    def extend(r, seen):
        for e in edges[r]:
            if e in seen:
                continue
            seen.add(e)
            if e not in owner or extend(owner[e], seen):
                owner[e] = r
                return True
        return False

    for r in edges:
        extend(r, set())
    # Disjoint remaining pairs give a lower bound, compared to a concrete cover.
    return singles+len(owner)


def run():
    visible = {x & 65534 for x in range(65536) if regular(x)}
    check(len(visible) == 2264, "visible family")
    counts, errors, costs, details, cases = (Counter() for _ in range(5))
    sizes, locations = Counter(), Counter()
    total = clean = worst = 0
    cal = [sum(1 << j for j in range(1, 16) if j//4 == r) for r in range(-1, 4)]
    flips = [0]+[1 << j for j in range(1, 16)]
    for y, observed in panels():
        rows = tuple(sum(1 << e for e, b in enumerate(flips) if (y ^ code ^ b) in visible)
                     for code in cal)
        check(observed == rows, "matrix")
        diff = opposites(observed)
        path = schedule(diff)
        k, rc, cc = min(covers(diff))
        check(k == matching(diff), "lower bound")
        check(all((1 << r) & rc or not v & ~cc for r, v in enumerate(diff)), "not a cover")
        polarity = "fit" if y in visible else "conflict"
        sizes[polarity, k, k-diff[0].bit_count()-sum(r & 1 for r in diff)] += 1
        cases[polarity, bool(diff[0]), any(r & 1 for r in diff[1:]),
              any(r >> 1 for r in diff[1:])] += 1
        # Count unresolved settings when the other channel remains unknown.
        for e in range(16):
            n = sum(r >> e & 1 for r in rows)
            locations["copy"] += 5*(n not in (0, 5))
        locations["convention"] += 16*sum(r not in (0, 65535) for r in rows)
        for c, code in enumerate(cal):
            for e, flip in enumerate(flips):
                x = y ^ code ^ flip
                kind = ("clean", "copy", "convention", "both")[2*bool(c)+bool(e)]
                asked = set()

                def compare(j):
                    check(1 <= j <= 15 and j not in asked, "invalid source check")
                    asked.add(j)
                    return j == e

                def calibrate(i):
                    check(1 <= i <= 4 and -i not in asked, "invalid calibration")
                    asked.add(-i)
                    return i == c

                changed = evaluate(path, diff, compare, calibrate)
                truth = (x in visible) != (y in visible)
                check(changed == truth, "wrong structural decision")
                counts[kind] += 1
                errors[kind, polarity] += truth
                total += len(asked)
                costs[kind] += len(asked)
                worst = max(worst, len(asked))
                if not e and not c:
                    clean += len(asked)
                # Locations are determined only by a match or exhaustion.
                found_both = ((e and e in asked) or sum(j > 0 for j in asked) == 15) and (
                    (c and -c in asked) or sum(j < 0 for j in asked) == 4)
                details[kind] += bool(found_both)
    for row in read("trust.csv"):
        t = row["faults"]
        check((counts[t], errors[t, "conflict"], errors[t, "fit"]) ==
              tuple(map(int, list(row.values())[1:])), "raw decision")
    check({(r["recorded"], *(v == "True" for v in list(r.values())[1:4])): int(r["panels"])
           for r in read("alternatives.csv")} == cases, "alternative categories")
    check({(r["recorded"], int(r["minimum_checks"]), int(r["beyond_singles"])): int(r["panels"])
           for r in read("minimum.csv")} == sizes, "minimum histogram")
    row, = [r for r in read("costs.csv") if r["method"] == "adaptive"]
    check((total, clean) == (int(row["total_checks"]), int(row["checks_on_clean"])), "cost")
    print("worlds", sum(counts.values()), "checks", total, "maximum", worst)
    print("unresolved", sorted(locations.items()))
    print("faults worlds checks both_locations_determined")
    for t in ("clean", "copy", "convention", "both"):
        print(t, counts[t], costs[t], details[t])


if __name__ == "__main__":
    run()

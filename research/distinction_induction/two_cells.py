"""Two missing entries. Construct both table sets before masking any target."""
from collections import defaultdict
from itertools import product
import csv
from audit import check, name, read, reject


def policies():
    old = {int(r["visible_mask"][1:], 16) + (choice[0] == "A")
           for r in read("../structure_discovery/observations.csv") if r["errors"] == "0"
           for choice in r["joint_options"].split("|")}
    full = old | {int(r["table"][1:], 16) for r in read("../explanation_repair/splits.csv")}
    relaxed = set(range(65536))
    for r in read("deletions.csv"):
        if r["policy"] == "expanded" and int(r["minimum_sets_using"]):
            relaxed -= reject(tuple(r["exclusion"].split("/")))
    # Separate construction from equality or inequality of three labels.
    onto = [a for a in product(range(3), repeat=4) if len(set(a)) == 3]
    equality = {sum((a == b) << k for k, (a, b) in enumerate(product(rows, cols)))
                for rows in onto for cols in onto}
    difference = {65535-w for w in equality}
    extra = equality | difference
    check(len(full) == 2536 and full <= relaxed and relaxed-full == extra, "extra tables")
    print("equality", len(equality), "inequality", len(difference), "extra", len(extra))
    distances = [min((w ^ q).bit_count() for q in full) for w in extra]
    print("minimum distance to allowed family", min(distances), "maximum", max(distances))
    return full, relaxed


def replies(family, j):
    groups = defaultdict(set)
    for w in family:
        groups[w & ~(1 | (1 << j))].add("SA"[w & 1] + "SA"[(w >> j) & 1])
    return groups


def options(outcomes):
    return "|".join(sorted(outcomes))


def run():
    full, relaxed = policies()
    by_shape = {}
    with open("two_cells.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("row", "column", "shape", "records", "joint_changes",
                         "target_definite", "target_changes", "example_visible", "before", "after"))
        for j in range(1, 16):
            row, col = divmod(j, 4)
            shape = "row" if not row else "column" if not col else "separate"
            a, b = replies(full, j), replies(relaxed, j)
            check(all(a[v] <= b[v] for v in a), "lost completion")
            joint = {v for v in a if a[v] != b[v]}
            definite = {v for v in a if len({x[0] for x in a[v]}) == 1}
            lost = {v for v in definite if len({x[0] for x in b[v]}) > 1}
            stats = (len(a), len(joint), len(definite), len(lost))
            check(by_shape.setdefault(shape, stats) == stats, "asymmetry")
            v = min(lost or joint) if joint else None
            example = (name(v), options(a[v]), options(b[v])) if joint else ("", "", "")
            writer.writerow((row, col, shape, *stats, *example))
    print("shape records joint_changes target_definite target_changes")
    for shape, stats in by_shape.items():
        print(shape, *stats)


if __name__ == "__main__":
    run()

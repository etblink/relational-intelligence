"""Which recorded verdicts can change, and what evidence is indispensable?"""
from collections import Counter
from panels import panels, opposites, covers, check, write, code, name


def run():
    groups, errors, unresolved, sizes, starts = (Counter() for _ in range(5))
    examples = {}
    for y, rows in panels():
        raw = rows[0] & 1
        state = "fit" if raw else "conflict"
        diff = opposites(rows)
        single_copy = diff[0].bit_count()
        single_code = sum(r & 1 for r in diff[1:])
        joint = sum((r >> 1).bit_count() for r in diff[1:])
        signature = state, bool(single_copy), bool(single_code), bool(joint)
        groups[signature] += 1
        examples.setdefault(signature, code(y))
        k, _, _ = min(covers(diff))
        sizes[state, k, k-single_copy-single_code] += 1
        check(k >= single_copy+single_code, "missing mandatory check")
        starts[state] += 1
        if not (single_copy or single_code or joint):
            starts[state, "unanimous"] += 1
        if k > single_code+single_copy:
            starts[state, "joint_demand"] += 1
        for kind, n, wrong in (("clean", 1, 0), ("copy", 15, single_copy),
                               ("convention", 4, single_code), ("both", 60, joint)):
            errors[kind, state, "total"] += n
            errors[kind, state, "incorrect"] += wrong
        # Knowing the copy fault fixes a column, still leaving five possible
        # conventions. Knowing the convention fixes a row, leaving sixteen copies.
        for c in range(5):
            unresolved["convention"] += 16 * (rows[c] not in (0, 65535))
        for e in range(16):
            n = sum((r >> e) & 1 for r in rows)
            unresolved["copy"] += 5 * (0 < n < 5)

    write("alternatives.csv", "recorded copy_alone convention_alone both_together panels example",
          ((*keys, groups[keys], examples[keys]) for keys in sorted(groups)))
    write("minimum.csv", "recorded minimum_checks beyond_singles panels",
          ((*keys, sizes[keys]) for keys in sorted(sizes)))
    data = []
    for kind in ("clean", "copy", "convention", "both"):
        false_reject = errors[kind, "conflict", "incorrect"]
        false_fit = errors[kind, "fit", "incorrect"]
        n = sum(errors[kind, state, "total"] for state in ("conflict", "fit"))
        data.append((kind, n, false_reject, false_fit))
    write("trust.csv", "faults worlds false_conflict false_fit", data)
    print("recorded", sorted((str(k), v) for k, v in starts.items()))
    print("only one channel checked, unresolved worlds", sorted(unresolved.items()))
    print("clean-path lower bound", sum(k*n for (_, k, _), n in sizes.items()))
    print("extra checks forced by interactions", sum(d*n for (_, _, d), n in sizes.items()))
    print("minimum histogram", sorted((k, sum(n for (_, j, _), n in sizes.items() if k == j))
                                      for k in {i for _, i, _ in sizes}))
    print("worlds and errors", data)
    print("joint-only example")
    for y, rows in panels():
        if code(y) == examples.get(("conflict", False, False, True)):
            print(code(y), [(i-1, name(j)) for i, r in enumerate(rows)
                            for j in range(16) if r >> j & 1])
            break


if __name__ == "__main__":
    run()

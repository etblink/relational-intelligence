"""Compare whole investigations before exposing any current project records."""
from collections import Counter
from pathlib import Path
from study import history, check, rows, BASE, write
from relations import relation, VISIBLE, bits, question
from optimum import solve


def compile_tree(mode, records, optimal):
    # Keys contain only indices read and the observed pass bits.
    nodes, widths = {}, Counter()

    def visit(m, a, candidates):
        free = VISIBLE ^ m
        if not candidates:
            action = "reject"
        elif len(candidates) == 1 << free.bit_count():
            action = "fits"
        elif mode == "optimal":
            _, action = optimal(m, a)
        elif mode.startswith("relations"):
            k, group, allowed = relation(free, tuple(w & free for w in candidates))
            widths[k] += 1
            action = group[0] if k <= int(mode[9:]) else "open"
            if not m:
                words = {"".join("A" if v & bit else "S" for bit in group) for v in allowed}
                missing = ["".join("SA"[x >> i & 1] for i in range(k))
                           for x in range(1 << k)]
                print(mode, "initial group", tuple(map(question, group)),
                      "excluded", sorted(set(missing)-words))
        elif mode == "order":
            action = free & -free
        else:
            def minority(b):
                n = sum(bool(v & b) for v in candidates)
                return min(n, len(candidates)-n)
            select = min if mode == "consensus" else max
            action = select(bits(free), key=minority)
        nodes[m, a] = action
        if isinstance(action, int):
            check(action and action & free and action.bit_count() == 1, "illegal action")
            visit(m | action, a, [w for w in candidates if not w & action])
            visit(m | action, a | action, [w for w in candidates if w & action])
    visit(0, 0, sorted(records))
    if widths:
        print(mode, "next restriction widths", sorted(widths.items()))
    return nodes


def score(mode, nodes, p, records, extra):
    counts = Counter()
    for w in range(65536):
        m = 0
        while isinstance(step := nodes[m, w & m], int):
            m |= step
        d = m.bit_count()
        check(step == "open" or (step == "reject") == (w & VISIBLE not in records), "bad leaf")
        counts["max"] = max(counts["max"], d)
        counts["total"] += d
        counts["on_p"] += d if w in p else 0
        counts["exposed"] += step == "reject"
        if w in extra:
            counts["extra"] += step == "reject"
            counts["extra_max"] = max(counts["extra_max"], d)
            counts["extra_cost"] += d
    return (mode, *(counts[k] for k in FIELDS))


FIELDS = "exposed total on_p max extra extra_cost extra_max".split()


def run():
    p = history()
    records = {w & VISIBLE for w in p}
    optimal = solve(records)
    # No previous tree, cases or selected exceptions used to plan these tests.
    trees = {mode: compile_tree(mode, records, optimal) for mode in
             ("order", "split", "consensus", "relations6", "relations15", "optimal")}
    old = rows(BASE / "cases.csv")
    extra = {int(r["table"][1:], 16) for r in old if r["leaf"] == "outside"}
    output = [("stop", 0, 0, 0, 0, 0, 0, 0)]
    for mode, nodes in trees.items():
        output.append(score(mode, nodes, p, records, extra))
    check(output[-1][2] == 2*optimal(0, 0)[0], "replay cost")
    old_extra = [int(r["observed"][1:], 16).bit_count() for r in old if r["leaf"] == "outside"]
    total = hits = 0
    stops = {(r["read"], r["passed"]): r for r in rows(Path("stops.csv"))}
    for row in rows(BASE / "tree.csv"):
        if row["next_or_leaf"] not in ("inside", "outside"):
            continue
        m, a = (int(row[key][1:], 16) for key in ("observed", "passes"))
        d = m.bit_count()
        total += d << (16-d)
        hits += (1 << (16-d)) if row["next_or_leaf"] == "outside" else 0
        if row["next_or_leaf"] == "inside":
            suffix = stops[row["observed"], row["passes"]]
            check(int(suffix["complete_cost"]) == 2*max(0, optimal(m, a)[0]), "prefix")
    # Complete the old tree with the same globally optimal rule after an inside stop.
    # Keep the original outside branches intact. Resolve ties consistently.
    combined = {}
    def attach(m, a):
        value, bit = optimal(m, a)
        combined[m, a] = bit if bit else ("fits" if value == -1 else "reject")
        if bit:
            attach(m | bit, a)
            attach(m | bit, a | bit)
    for r in rows(BASE / "tree.csv"):
        m, a = (int(r[key][1:], 16) for key in ("observed", "passes"))
        step = r["next_or_leaf"]
        if step == "inside":
            attach(m, a)
        else:
            combined[m, a] = 1 << int(step) if step.isdigit() else "reject"
    print("prior tree alone", total, "replies", hits, "exposed")
    complete, = [r for r in rows(Path("effort.csv")) if r["strategy"] == "complete"]
    inherited = score("prior_then_optimal", combined, p, records, extra)
    check(inherited[1:3] == (hits+int(complete["exposed"]), total+int(complete["replies"])), "old replay")
    check(inherited[5:] == (len(extra), sum(old_extra), max(old_extra)), "old extra")
    output.append(inherited)
    header = "strategy "+" ".join(FIELDS)
    write("fresh.csv", header, output)
    print(header)
    for row in output:
        print(*row)


if __name__ == "__main__":
    run()

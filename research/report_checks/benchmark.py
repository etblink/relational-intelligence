"""Count extra checks. No world labels are supplied to the planner."""
from collections import Counter
from decide import shape, scan, start, solve, schedule
from panels import panels, code, opposites, covers, write, name, check


def controls(diff):
    # First locate one error completely. The second channel can then use
    # only the checks needed to establish the verdict.
    copy_first = 5*scan(16, 15)
    for j in range(16):
        k = sum((r ^ diff[0]) >> j & 1 for r in diff)
        copy_first += scan(5, k)
    code_first = 16*scan(5, 4)
    for r in diff:
        k = r.bit_count() if not r & 1 else 16-r.bit_count()
        code_first += scan(16, k)
    # Each row or column differing from its default is indispensable
    # for a set chosen in advance with no early exits.
    fixed = (sum(r != diff[0] for r in diff) +
             sum(any((r >> j ^ r) & 1 for r in diff) for j in range(1, 16)))
    return {"both_locations": (16*scan(5, 4)+5*scan(16, 15), 19),
            "fixed": (80*fixed, fixed),
            "copy_first": (copy_first, 15+sum(r & 1 for r in diff)),
            "code_first": (code_first, 4+diff[0].bit_count())}


def label(kind, j):
    return "copy"+name(j) if kind == "copy" else "code"+str(j-1)


def show(y, diff):
    print("panel", code(y), "no-match path and tests on each match")
    for kind, j, after in schedule(diff):
        print(label(kind, j), [label("code" if kind == "copy" else "copy", p) for p in after])


def run():
    counts, first, gaps, totals, clean = (Counter() for _ in range(5))
    representatives = {}
    for y, rows in panels():
        diff = opposites(rows)
        key = shape(diff)
        counts[key] += 1
        representatives.setdefault(key, (y, diff))
    print("matrix shapes", len(counts), flush=True)
    entries = []
    for key, size in counts.items():
        y, diff = representatives[key]
        alternatives = controls(diff)
        alternatives["better_stage"] = min(alternatives["copy_first"], alternatives["code_first"])
        best, length, _, _ = solve(5, *key)
        alternatives["adaptive"] = (best, length)
        lower = min(covers(diff))[0]
        gaps[length-lower] += size
        check(lower <= length and best <= min(v[0] for v in alternatives.values()), "bound")
        init = start(*key)
        first[init] += size
        for mode, (total, regular) in alternatives.items():
            totals[mode] += size*total
            clean[mode] += size*regular
        entries.append((code(y), size, init, lower, length, best, alternatives["fixed"][0],
                        alternatives["copy_first"][0], alternatives["code_first"][0]))
        if y == 0x027c:
            show(y, diff)
    for y, rows in panels():
        if y == 0x027c:
            if representatives[shape(opposites(rows))][0] != y:
                show(y, opposites(rows))
            break
    print("optimal opening", sorted(first.items()))
    print("extra clean checks under mean objective", sorted(gaps.items()))
    write("shapes.csv", "representative panels first clean_minimum clean_used adaptive fixed "
          "copy_first code_first", entries)
    data = [(mode, totals[mode], clean[mode]) for mode in totals]
    write("costs.csv", "method total_checks checks_on_clean", data)
    for row in data:
        print(*row)


if __name__ == "__main__":
    run()

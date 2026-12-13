"""Separate Bellman calculation with fixed column types and explicit yes states."""
import csv
from collections import Counter
from functools import lru_cache
from itertools import permutations


def check(ok, why):
    if not ok:
        raise ValueError(why)


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def allowed():
    truth = set()
    for x in range(65536):
        s = f"{x:016b}"
        a = len({s[k:k+4] for k in range(0, 16, 4)})
        b = len({s[k::4] for k in range(4)})
        if max(a, b) <= 3 and min(a, b) <= 2:
            truth.add(x//2)
    return truth


def signatures():
    visible = allowed()
    corrected = [0]+[sum(1 << j for j in range(15) if (j+1)//4 == r) for r in range(4)]
    vectors = [tuple(int((x ^ flip) in visible) for flip in corrected) for x in range(32768)]
    for x in range(32768):
        signs = tuple(vectors[x ^ bit] for bit in [0]+[1 << i for i in range(15)])
        if signs[0][0]:
            signs = tuple(tuple(1-v for v in column) for column in signs)
        yield f"m{2*x:04x}", (signs[0], *sorted(signs[1:]))


def canonical(vectors):
    def order(perm):
        t = [tuple(v[i] for i in perm) for v in vectors]
        return (t[0], *sorted(t[1:]))
    return min(order((0, *p)) for p in permutations(range(1, 5)))


def optimum(matrix, code_weight=1, copy_weight=1, clean_first=False):
    # Keep permanent groups of indistinguishable nondefault columns. A
    # positive test creates an explicit row-only or column-only subproblem.
    groups = Counter(matrix[1:])
    patterns = [matrix[0], *groups]
    initial = (1, *groups.values())
    cells = [sum(1 << i for i, b in enumerate(col) if b) for col in patterns]

    @lru_cache(None)
    def dp(rows, counts, matched):
        values = [col & rows for n, col in zip(counts, cells) if n]
        if not any(values) or all(x == rows for x in values):
            return (0, 0)
        costs = (value[:2] for value in actions(rows, counts, matched))
        if clean_first:
            # When a positive result has already occurred, this branch
            # contributes no clean weight to the original objective.
            if not matched and rows & 1:
                return min(costs, key=lambda v: (v[1], v[0]))
        return min(costs)

    def actions(rows, counts, matched):
        # matched is the column group of a specified positive copy check,
        # or zero while "no transcription error" is a possibility.
        size = ((rows.bit_count()+(code_weight-1)*(rows & 1))
                * (sum(counts)+(copy_weight-1)*counts[0]))
        if rows & 1:
            for i in range(1, 5):
                bit = 1 << i
                if rows & bit:
                    no = dp(rows-bit, counts, matched)
                    yes = dp(bit, counts, matched)
                    yield size+no[0]+yes[0], 1+no[1], "code"
        if not matched:
            for j in range(1, len(counts)):
                if counts[j]:
                    no = dp(rows, counts[:j]+(counts[j]-1,)+counts[j+1:], 0)
                    yes = dp(rows, (0,)*j+(1,)+(0,)*(len(counts)-j-1), j)
                    yield size+no[0]+yes[0], 1+no[1], "copy"

    cost, clean = dp(31, initial, 0)
    first = {a[2] for a in actions(31, initial, 0) if a[0] == cost
             and (not clean_first or a[1] == clean)} if cost else {"stop"}
    dp.cache_clear()
    return cost, clean, ("either" if len(first) == 2 else first.pop())


def controls(matrix):
    def cost(line):
        checks = [i for i in range(1, len(line)) if line[i] != line[0]]
        return sum(checks.index(i)+1 if i in checks else len(checks) for i in range(len(line)))

    rows = list(zip(*matrix))
    copies = sum(v != matrix[0] for v in matrix)
    codes = sum(v != rows[0] for v in rows)
    return (80*(copies+codes), 5*(sum(range(1, 16))+15)+sum(map(cost, matrix)),
            16*(sum(range(1, 5))+4)+sum(map(cost, rows)))


def run():
    previous = {r["representative"]: r for r in read("shapes.csv")}
    counts = Counter()
    answers = {}
    for name, matrix in signatures():
        if not counts[matrix]:
            r = previous[name]
            key = canonical(matrix)
            if key not in answers:
                answers[key] = optimum(key)
            check(answers[key] == (int(r["adaptive"]), int(r["clean_used"]), r["first"]), name)
            check(controls(matrix) == tuple(int(r[x]) for x in ("fixed", "copy_first", "code_first")),
                  "baseline")
            previous[name]["matrix"] = matrix
        counts[matrix] += 1
    check(sum(counts.values()) == 32768 and len(previous) == len(counts), "shape count")
    check(all(counts[r["matrix"]] == int(r["panels"]) for r in previous.values()), "frequencies")
    print("verified", len(counts), "column types in", len(answers), "orbits")
    print("all first choices, mean and clean costs matched")


if __name__ == "__main__":
    run()

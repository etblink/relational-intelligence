"""After a discrepancy, rebuild the smallest ways to change the current verdict."""
from collections import Counter
from functools import lru_cache
from math import comb
from proofs import domain
from repairs import COPIED, FULL, bits, cells, check, write
import csv


def controller():
    fit = domain()
    with open("proofs.csv") as f:
        priority = int(next(csv.DictReader(f))["mask"])

    @lru_cache(None)
    def local(word, checked):
        # The current word already incorporates every correction so far.
        # Among the untested positions, seek changes that would flip fit.
        m = 511 ^ checked
        v = m
        candidates = []
        while v:
            if fit[word ^ v] != fit[word]:
                candidates.append(v)
            v = (v-1) & m
        small = []
        for v in sorted(candidates, key=int.bit_count):
            if not any(z & v == z for z in small):
                small.append(v)
        counts = Counter(q for z in small for q in bits(z))
        return fit[word], len(small), tuple(counts.items())

    def choose(method, joint, checked, found):
        x = COPIED ^ found
        c, nc, vc = local(x & 511, checked & 511)
        d, nd, vd = local(x >> 9, checked >> 9)
        # When both fit, changing either verdict suffices (union).
        # Otherwise repair every failing report (Cartesian product).
        if c and d:
            number, left, right = nc+nd, 1, 1
        else:
            number = (1 if c else nc)*(1 if d else nd)
            left, right = (0 if c else 1 if d else nd), (0 if d else 1 if c else nc)
        if not number and (not joint or found or checked == FULL):
            return 0, c and d, bool(found) if joint else None, number
        remaining = FULL ^ checked
        if method == "repair" and number:
            options = [(k*left, -b) for b, k in vc] + [(k*right, -(b << 9)) for b, k in vd]
            best, negative = max(options)
            check(best > 0 and -negative & remaining, "invalid comparison")
            q = -negative
        else:
            options = priority & remaining if method == "proof" else 0
            q = next(bits(options or remaining))
        return q, None, None, number
    return choose


def run():
    choose = controller()
    summaries, levels, traces = [], [], []
    for joint in (False, True):
        task = "both" if joint else "structure"
        for method in ("row", "proof", "repair"):
            effort, totals = Counter(), Counter()
            def visit(checked, found):
                q, ok, error, number = choose(method, joint, checked, found)
                check(not (checked & q), "duplicate")
                if q:
                    visit(checked | q, found)
                    visit(checked | q, found | q)
                    return
                depth = checked.bit_count()
                for k in range(19-depth):
                    n = comb(18-depth, k)
                    d = k+found.bit_count()
                    totals[d] += n
                    effort[d] += depth*n
                    effort["worst", d] = max(effort["worst", d], depth)
            visit(0, 0)
            check(all(totals[k] == comb(18, k) for k in range(19)), "incomplete")
            levels.extend((task, method, k, totals[k], effort[k], effort["worst", k]) for k in range(19))
            summaries.append((task, method, sum(effort[k] for k in range(19)),
                              max(effort["worst", k] for k in range(19)), effort[0],
                              effort[1], effort["worst", 1]))
            if method == "repair":
                for x in (0, 1, 1024, 1025, 1029):
                    checked = found = 0
                    while True:
                        q, ok, error, n = choose(method, joint, checked, found)
                        traces.append((task, x, checked.bit_count(), n, cells(q) if q else "-",
                                       int(bool(q & x)) if q else "-", "-" if q else int(ok),
                                       "-" if error is None else int(error)))
                        if not q:
                            break
                        checked |= q
                        found |= q & x
    write("strategies.csv", "task strategy checks worst clean single_total single_worst", summaries)
    write("effort.csv", "task strategy errors worlds checks worst", levels)
    write("trace.csv", "task mask completed alternatives next mismatch fits error", traces)
    for row in summaries:
        print(*row)

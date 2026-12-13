"""Build exact answer callbacks independently for each exposed panel."""
from itertools import combinations_with_replacement
from encode import check, pairs, partitions, write
from order import parity
from selective import recover
import csv


def probe(visible, slots, panel):
    calls = []
    def row(slot):
        return sum(p for p in panel if p & slot)
    def ask(pivots):
        check(not calls and len(set(pivots)) == 3 and set(pivots) <= set(slots), "query")
        chosen = sum(pivots)
        calls.append(chosen)
        return sum((p & chosen) == chosen for p in panel)
    prediction = recover(visible, slots, sum(panel), row, ask)
    check(prediction == panel, (panel, prediction))
    return len(calls)


def run():
    output = []
    with open("graphs.csv") as f:
        tests = [r for r in csv.DictReader(f) if r["order"] == "2"]
    for r in tests:
        n, g = int(r["reports"]), int(r["representative"])
        edges = [p for j,p in enumerate(pairs(n)) if g >> j & 1]
        slots = [1 << (3*i) for i in range(len(edges))]
        pool = sorted({sum(s for s,(i,j) in zip(slots,edges) if t[i] == t[j]) for t in partitions(n)})
        total = count = 0
        for panel in combinations_with_replacement(pool,4):
            total += 1
            count += probe(edges, slots, panel)
        # A common Gram record produces the same pre-query behavior. Since
        # every answer is correct and there are two possible panels at most,
        # each lost key needs exactly two requests across its two inputs.
        check(total == int(r["inputs"]) and count == 2*int(r["excess"]), r)
        output.append((n,g,int(r["masks"]),total,count))
    for j in [1,2]:
        print("weighted" if j == 2 else "representatives",
              *(sum(row[i]*(row[2] if j == 2 else 1) for row in output) for i in (3,4)))
    edges = pairs(6)
    slots = [1 << (3*i) for i in range(len(edges))]
    for side in (0,1):
        panel = tuple(sorted(sum(s for s,(i,j) in zip(slots,edges) if p[i] == p[j])
                             for p in parity(2,side)))
        check(probe(edges,slots,panel) == 1, "six-report example")
    print("both six-report alternatives resolved by one question each")
    write("selective.csv", "reports mask multiplicity inputs questions", output)

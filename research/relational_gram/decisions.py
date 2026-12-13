"""Is the extra count necessary for the support question?"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from encode import check, pairs, partitions, write
from order import atom, profile
from selective import candidates, feasible
import csv


def collisions(n, mask, views):
    # Find every pair of different exposed panels with an identical Gram.
    terms = {v: atom(v, len(pairs(n))) for v in views}
    first, second = {}, {}
    for a,b,c,d in combinations_with_replacement(sorted(views), 4):
        key = terms[a]+terms[b]+terms[c]+terms[d]
        if key in first:
            check(key not in second, "third panel")
            second[key] = (a,b,c,d)
        else:
            first[key] = (a,b,c,d)
    for key in second:
        panels = [first[key], second[key]]
        # Give the policy only the diagonal and Gram rows of the common key.
        edges = [e for j,e in enumerate(pairs(n)) if mask >> j & 1]
        slots = [1 << (3*i) for i in range(len(edges))]
        ids = [j for j in range(len(pairs(n))) if mask >> j & 1]
        unpack = {sum(s for s,i in zip(slots,ids) if v >> i & 1): v for v in views}
        packed = {v:p for p,v in unpack.items()}
        panel = [packed[v] for v in panels[0]]
        options, pivots = candidates(slots, sum(panel), lambda s: sum(p for p in panel if s & p))
        check(len(options) == 2 and all(feasible(edges,slots,t) for t in options), key)
        order = [tuple(sorted(unpack[p] for p in t)) for t in options]
        check(sorted(order) == panels, key)
        query = sum(1 << ids[slots.index(s)] for s in pivots)
        for i, candidate in enumerate(order):
            check(sum(v & query == query for v in candidate) == i, "triple result")
        yield order, query


def answers(panel, views, active, edges):
    # Keep which triples survive simultaneously in each possible completion.
    triples = list(combinations(active,3))
    bits = [sum(1 << edges.index(e) for e in combinations(t,2)) for t in triples]
    states = {(1 << len(bits))-1}
    for v in panel:
        masks = {sum(int(not (profile(p) & b)) << j for j,b in enumerate(bits))
                 for p in views[v]}
        states = {a & b for a in states for b in masks}
    result = {bool(s) for s in states}
    # Literal witness test on the original equality partitions.
    direct = {any(all(len({p[i] for i in t}) == 3 for p in world) for t in triples)
              for world in product(*(views[v] for v in panel))}
    check(result == direct, (panel,active))
    return "open" if len(result) == 2 else ("support" if True in result else "loss")


def run():
    with open("graphs.csv") as f:
        tests = list(csv.DictReader(f))
    kinds = list(combinations_with_replacement(("loss", "open", "support"),2))
    rows, samples = [], {}
    for n in (4,5):
        total = [0]*6
        for r in tests:
            if int(r["reports"]) != n or r["order"] != "2" or not int(r["excess"]):
                continue
            g, weight = int(r["representative"]), int(r["masks"])
            views = defaultdict(list)
            for p in partitions(n):
                views[profile(p) & g].append(p)
            count = [0]*6
            for panels, query in collisions(n,g,views):
                for active in combinations(range(n),4):
                    sets = tuple(answers(t,views,active,pairs(n)) for t in panels)
                    count[kinds.index(tuple(sorted(sets)))] += 1
                    samples.setdefault((n,*sets), (g, "".join(str(i+1) for i in active),
                                       query, *(" ".join(map(str,t)) for t in panels)))
            check(sum(count) == int(r["excess"])*(1 if n == 4 else 5), g)
            rows.append((n,g,weight,*count))
            for i,k in enumerate(count):
                total[i] += k*weight
        div = 1 if n == 4 else 5
        check(all(t % div == 0 for t in total), "orbit weights")
        print(n, "signature pairs for fixed active reports",
              [(*kind,t//div) for kind,t in zip(kinds,total)])
        print(n, "representative pairs with all choices of active reports",
              [sum(r[3+i] for r in rows if r[0] == n) for i in range(6)])
    write("decisions.csv", "reports mask multiplicity "+" ".join("_".join(p) for p in kinds), rows)
    write("transitions.csv", "reports answer0 answer1 mask active query panel0 panel1",
          ((*k,*v) for k,v in samples.items()))

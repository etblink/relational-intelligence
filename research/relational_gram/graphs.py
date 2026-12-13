"""Compare the proposed forest obstruction against direct counts of signatures."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb
from encode import check, pairs, write


def witness(n, mask, k):
    edges = pairs(n)
    present = [i for i in range(len(edges)) if mask >> i & 1]
    for subset in combinations(present, k+1):
        ids = list(range(n))
        for j in subset:
            a,b = edges[j]
            if ids[a] == ids[b]:
                break
            x,y = ids[a],ids[b]
            ids = [x if v == y else v for v in ids]
        else:
            if all(ids[edges[j][0]] != ids[edges[j][1]] for j in present if j not in subset):
                return sum(1 << j for j in subset)
    return 0


def signatures(views, mask, k):
    # Project labelled assignments, then form all multisets of anonymous
    # profiles. Separate 4-bit slots for all intersection counts.
    p = sorted({x & mask for x in views})
    ids = [i for i in range(mask.bit_length()) if mask >> i & 1]
    queries = [sum(1 << j for j in sub) for r in range(1,k+1) for sub in combinations(ids,r)]
    codes = [sum(int(v & s == s) << (4*i) for i,s in enumerate(queries)) for v in p]
    seen = set()
    for group in combinations_with_replacement(codes, 1 << k):
        seen.add(sum(group))
    total = comb(len(p)+(1 << k)-1, 1 << k)
    return total, total-len(seen)


def classes(n):
    edges = pairs(n)
    remaining = set(range(1 << len(edges)))
    while remaining:
        rep = min(remaining)
        here = [e for j,e in enumerate(edges) if rep >> j & 1]
        orbit = {sum(1 << edges.index(tuple(sorted((p[i],p[j])))) for i,j in here)
                 for p in permutations(range(n))}
        remaining -= orbit
        yield rep, orbit


def star(views):
    # Pairs in order 12,13,14,23,24,34. The observable star is 12,13,14.
    results = []
    for cols in combinations_with_replacement(sorted(views),4):
        sets = [{i for i,c in enumerate(cols) if c >> j & 1} for j in range(4)]
        x,y,z,w = sets
        if any(len(p) != 2 for p in (x,y,z)) or any(len(a & b) != 1
                                                     for a,b in combinations((x,y,z),2)):
            continue
        triple = len(x & y & z)
        chord = len(w & z)
        check((triple == 1) == (chord > 0), "chord test")
        results.append((" ".join(map(str,cols)),triple,len(w),chord))
    check({r[1] for r in results} == {0,1}, "two panels")
    check(any({r[1] for r in results if r[2] == v} == {0,1} for v in (1,2)), "raw count")
    write("star.csv", "profiles triple count23 intersection23_14", results)
    print("star completions by triple, count and chord", sorted(Counter(r[1:] for r in results).items()))


def run():
    records, totals = [], []
    for n in range(2,6):
        edges = pairs(n)
        views = {sum((labels[a] == labels[b]) << j for j,(a,b) in enumerate(edges))
                 for labels in product(range(n),repeat=n)}
        if n == 4:
            star(views)
        for k in (1,2):
            risks = {}
            for mask, orbit in classes(n):
                total, excess = signatures(views, mask, k)
                for h in orbit:
                    risks[h] = bool(witness(n,h,k))
                    check(risks[h] == bool(excess), (n,k,h,excess))
                records.append((n,k,mask,len(orbit),total,excess,witness(n,mask,k)))
            risky = [m for m in risks if risks[m]]
            fixed = sum(any(not risks[m | 1 << j] for j in range(len(edges)) if not m >> j & 1)
                        for m in risky)
            totals.append((n,k,len(risks),len(risky),fixed))
            print(*totals[-1])
    write("graphs.csv", "reports order representative masks inputs excess forest", records)
    write("risks.csv", "reports order masks collision removable_with_one_edge", totals)

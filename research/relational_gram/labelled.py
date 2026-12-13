"""Check all masks using labelled assignments and explicit Gram products."""
import csv
from collections import Counter
from itertools import combinations, permutations, product


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def assignments(n):
    pairs = list(combinations(range(n), 2))
    unique = {}
    for labels in product(range(n), repeat=n):
        r = tuple(int(labels[i] == labels[j]) for i, j in pairs)
        unique.setdefault(r, labels)
    data = []
    for i, (a, p) in enumerate(unique.items()):
        for j, (b, q) in enumerate(unique.items()):
            votes = (int(len(set(p[:4])) >= 3), int(len(set(q[:4])) >= 3))
            joint = int(any(len({p[k] for k in t}) == len({q[k] for k in t}) == 3
                            for t in combinations(range(4), 3)))
            gram = [[x*y+u*v for y, v in zip(a, b)] for x, u in zip(a, b)]
            d = sum(gram[r][r] << (2*r) for r in range(len(a)))
            g = sum(x << (2*k) for k, x in enumerate(sum(gram, [])))
            av = sum(x << r for r, x in enumerate(a))
            bv = sum(x << r for r, x in enumerate(b))
            data.append((av, bv, d, g, (joint, sum(votes), votes, tuple(sorted((i,j))))))
    return data


def check_permutations(n, data):
    edges = list(combinations(range(n), 2))
    k = len(edges)
    by_labels = {(a,b): (g,t) for a,b,d,g,t in data}
    for u in permutations(range(4)):
        perm = u + tuple(range(4,n))
        order = [edges.index(tuple(sorted((perm[i],perm[j])))) for i,j in edges]
        remap = {a: sum(((a >> x) & 1) << j for j,x in enumerate(order)) for a,b in by_labels}
        for a,b,d,g,t in data:
            gp, tp = by_labels[remap[a],remap[b]]
            require(tp[:3] == t[:3] and by_labels[b,a][0] == g, "renaming")
            for i,r in enumerate(order):
                for j,s in enumerate(order):
                    require(((gp >> (2*(k*i+j))) ^ (g >> (2*(k*r+s)))) & 3 == 0, "permutation")


def run():
    with open("coverage.csv") as f:
        rows = list(csv.DictReader(f))
    for n in (4, 5):
        pop = assignments(n)
        check_permutations(n, pop)
        m = n*(n-1)//2
        records = Counter()
        for mask in range(1 << m):
            ids = [i for i in range(m) if mask >> i & 1]
            md = sum(3 << (2*i) for i in ids)
            mg = sum(3 << (2*(m*i+j)) for i in ids for j in ids)
            groups = [{}, {}, {}]
            correspondence = {}
            anchor = {}
            for a, b, d, g, targets in pop:
                p, q = a & mask, b & mask
                canonical = min(p,q), max(p,q)
                code = g & mg
                require(correspondence.setdefault(code, canonical) == canonical, "Gram collision")
                diff = p ^ q
                mark = bool(p & (diff & -diff))
                require(anchor.setdefault((code, mark), (p,q)) == (p,q), "missing name")
                for store, key in zip(groups, (d & md, code, (p,q))):
                    if key not in store:
                        store[key] = [1, *targets]
                    else:
                        old = store[key]
                        old[0] += 1
                        for k, v in enumerate(targets, 1):
                            if old[k] != v:
                                old[k] = None
            require(len(set(correspondence.values())) == len(correspondence), "overdistinction")
            for name, store in zip(("counts", "gram", "named"), groups):
                key = len(ids), name
                records[key,0] += len(store)
                records[key,1] += len(pop)
                for v in store.values():
                    for j in range(1,5):
                        if v[j] is None:
                            records[key,j+1] += v[0]
        for r in rows:
            if int(r["n"]) == n:
                key = int(r["exposed"]), r["store"]
                require([records[key,j] for j in range(6)] == list(map(int,list(r.values())[3:])), r)
        print(n, "reports, explicit Gram projections agree across", len(pop)*(1<<m),
              "cases and 24 relabellings of each full world")

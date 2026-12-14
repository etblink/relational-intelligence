"""Find all possible smaller decisions using only the labelled size-four panels."""
import csv
from functools import lru_cache
from itertools import combinations, permutations, product


def check(test, what):
    if not test:
        raise ValueError(what)


def write(name, header, rows):
    with open(name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def parts(n, s="0"):
    if len(s) == n:
        yield s
    else:
        for j in range(int(max(s))+2):
            yield from parts(n, s+str(j))


def panels(n):
    return product(parts(n), repeat=2)


def restrict(x, ids):
    d = {}
    return "".join(d.setdefault(x[i], str(len(d))) for i in ids)


@lru_cache(None)
def canonical(a, b):
    return min((restrict(a,t),restrict(b,t)) for t in permutations(range(len(a))))


def local(a,b,t):
    return canonical(restrict(a,t),restrict(b,t))


def lessons():
    table = {}
    with open("lessons.csv") as f:
        for r in csv.DictReader(f):
            k = canonical(r["author"],r["source"])
            y = sum(int(r[name]) << j for j,name in enumerate("PQR"))
            check(table.setdefault(k,y) == y, "label symmetry")
    check(set(table) == {canonical(*x) for x in panels(4)}, "missing lesson")
    return table


def infer(table):
    # A single rejecting extension forbids the smaller pattern.
    possible = {}
    for (a,b), approvals in table.items():
        for n in (1,2,3):
            for t in combinations(range(4),n):
                pat = local(a,b,t)
                possible[pat] = possible.get(pat,7) & approvals
    check(set(possible) == {canonical(*x) for n in (1,2,3) for x in panels(n)}, "patterns")
    check(all(len(x[0]) == 3 or not v for x,v in possible.items()), "free smaller labels")
    return [(j,a,b) for j in range(3) for (a,b),v in sorted(possible.items()) if v >> j & 1]


def run():
    table = lessons()
    probes = infer(table)
    for i,(j,a,b) in enumerate(probes):
        print(i,"PQR"[j],a,b)
    print("four-report orbits",len(table),"free bits",len(probes))
    write("probes.csv","id reviewer author source",
          [(i,"PQR"[j],a,b) for i,(j,a,b) in enumerate(probes)])
    # A policy with four-report witnesses is free to accept extra fours.
    # With a cap of three every positive four must have a smaller witness.
    masks = []
    for (a,b), y in table.items():
        tris = {local(a,b,t) for t in combinations(range(4),3)}
        a4 = tuple(sum(1 << i for i,(r,u,v) in enumerate(probes)
                       if r == j and (u,v) in tris) for j in range(3))
        masks.append((y,a4))
    rows = []
    for yes in range(1 << len(probes)):
        derived = [sum(int(bool(s & yes)) << j for j,s in enumerate(t)) for y,t in masks]
        check(all(not (d & ~y) for d,(y,_) in zip(derived,masks)), "negative extension")
        missing = sum((y & ~d).bit_count() for d,(y,_) in zip(derived,masks))
        rows.append((yes,missing))
    print("cap four",len(rows),"cap three",[x for x,r in rows if not r])
    write("rules.csv","positive_bits extra_four_approvals",rows)

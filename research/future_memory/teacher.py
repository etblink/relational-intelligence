"""Generate review labels using explicit identities. No learner imports."""
from itertools import combinations, product
import csv


def named(n):
    seen = set()
    for x in product(range(n), repeat=n):
        names = {}
        s = "".join(str(names.setdefault(v, len(names))) for v in x)
        if s not in seen:
            seen.add(s)
            yield s


def decisions(a, b):
    p = len(set(a)) >= 3
    q = len(set(b)) >= 3
    r = any(len({a[i] for i in t}) == 3 and len({b[i] for i in t}) == 3
            for t in combinations(range(len(a)), 3))
    return tuple(int(v) for v in (p,q,r))


def run():
    rows = sorted(named(4))
    with open("lessons.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("author","source","P","Q","R"))
        for a,b in product(rows, repeat=2):
            w.writerow((a,b,*decisions(a,b)))
    print(len(rows)**2, "four-report panels")


def respond():
    with open("probes.csv") as f, open("replies.csv","w",newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(("id","reply"))
        for r in csv.DictReader(f):
            w.writerow((r["id"],decisions(r["author"],r["source"])["PQR".index(r["reviewer"])]))

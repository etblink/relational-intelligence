"""Second cost calculation by iterative feasibility tests on projected labels."""
import csv
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from labelled import assignments, require
from encode import write


@lru_cache(12000)
def cost(keys, labels, relative):
    # Literal keys are ordered singleton labels, not equivalence classes.
    k = len(keys[0])
    questions = list(combinations(range(k), 2)) if relative else [(j,j) for j in range(k)]
    replies = [tuple(p[i] == p[j] if relative else p[i] for i,j in questions) for p in keys]

    @lru_cache(None)
    def works(ids, budget):
        needed = len({labels[i] for i in ids})
        if needed == 1:
            return True
        if needed > (1 << budget):
            return False
        for q in range(len(questions)):
            lo = tuple(i for i in ids if not replies[i][q])
            if not lo or len(lo) == len(ids):
                continue
            if works(lo, budget-1) and works(tuple(i for i in ids if replies[i][q]), budget-1):
                return True
        return False

    first = next(b for b in range(k+1) if works(tuple(range(len(keys))), b))
    works.cache_clear()
    return first


def run():
    totals = Counter()
    sample = []
    for n in (4,5):
        pop = assignments(n)
        m = n*(n-1)//2
        for mask in range(1 << m):
            idx = [j for j in range(m) if mask >> j & 1]
            md = sum(3 << (2*j) for j in idx)
            mg = sum(3 << (2*(m*i+j)) for i in idx for j in idx)
            cells = defaultdict(dict)
            for a,b,d,g,t in pop:
                orientations = cells[d & md]
                v = orientations.setdefault(a & mask, [g & mg, 0, 0, 0])
                v[1] |= 1 << t[0]
                v[2] |= 1 << t[1]
                v[3] += 1
            for d, oriented in cells.items():
                size = sum(z[3] for z in oriented.values())
                ids = [i for i in idx if d >> (2*i) & 3 == 1]
                keys = tuple(tuple(p >> j & 1 for j in ids) for p in sorted(oriented))
                if n == 5 and mask == 78 and ids == idx:
                    for k,p in zip(keys,sorted(oriented)):
                        z = oriented[p]
                        sample.append(("".join("AS"[1-b] for b in k), z[3], z[1]))
                        require(z[1] == (1 if k[0] == k[1] or k[2] == k[3] else 3), "two comparisons")
                for j, task in enumerate(("gram","joint","count")):
                    y = tuple(oriented[p][j] for p in sorted(oriented))
                    if len(set(y)) == 1:
                        r = s = 0
                    else:
                        labels = tuple(dict.fromkeys(y))
                        target = tuple(labels.index(v) for v in y)
                        r = cost(keys, target, True)
                        s = cost(keys, target, False)
                    point = (n, int(mask == (1 << m)-1), task, r, s)
                    totals[point,0] += 1
                    totals[point,1] += size
        print("projected assignment check complete", n)
    with open("cost.csv") as f:
        for r in csv.DictReader(f):
            key = int(r["n"]), int(r["full"]), r["task"], int(r["relative"]), int(r["named"])
            totals[key,0] -= int(r["records"])
            totals[key,1] -= int(r["cases"])
    require(not any(totals.values()), "cost distributions")
    require(len(sample) == 16, "orientation count")
    write("two_checks.csv", "matches worlds joint_answers", sample)
    print("All depth distributions agree. Every orientation in the four-bit example occurs.")

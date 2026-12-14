"""Reference check using literal future answer tables on all survivor sets."""
from functools import lru_cache
from itertools import combinations, product
import csv
import infer
import memory
import teacher


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


REMAINS = [tuple(i for i in range(5) if m >> i & 1) for m in range(32)]
RULES = ["".join(t) for t in product("01", repeat=7)]


def literal(a,b):
    # Independent interpretation of the seven probe IDs in probes.csv.
    # Each reviewer has one bit per survivor set. Bits for zero, one
    # and two survivors are always off. Larger panels use the four labels.
    base = 0
    delta = [0]*7
    for m,t in enumerate(REMAINS):
        u,v = "".join(a[i] for i in t),"".join(b[i] for i in t)
        p,q = len(set(u)),len(set(v))
        if len(t) >= 4:
            base |= sum(y << (32*j+m) for j,y in enumerate(teacher.decisions(u,v)))
        elif len(t) == 3:
            if p == 3:
                delta[q-1] |= 1 << m
            if q == 3:
                delta[p+2] |= 1 << (32+m)
            if p == q == 3:
                delta[6] |= 1 << (64+m)
    values = [base]
    for change in delta:
        values = [x | y for x in values for y in (0,change)]
    return values


@lru_cache(None)
def decoded(value):
    return sum(memory.read(value,j,t) << (32*j+m)
               for j in range(3) for m,t in enumerate(REMAINS))


def compatible(status):
    return [i for i,y in enumerate(RULES) if all(c in ("-",d) for c,d in zip(status,y))]


def check_bounds(counts):
    # For each potential first question exhibit an answer for which every
    # possible second question still has an over-budget reply.
    def cost(known):
        return counts["".join(known.get(j,"-") for j in range(7))]
    for i in range(7):
        require(any(all(any(cost({i:x,j:y}) > 2048 for y in "01")
                        for j in range(7) if j != i) for x in "01"),i)
    for group in combinations(range(7),3):
        require(any(cost(dict(zip(group,z))) > 2048 for z in product("01",repeat=3)),group)
    print("no adaptive pair or fixed triple suffices in all branches")


def run():
    named = sorted(teacher.named(5))
    tables = list(product(named,repeat=2))
    require(tables == list(infer.panels(5)), "domain")
    truth = [literal(a,b) for a,b in tables]
    with open("frontier.csv") as f:
        counts = {r["replies"]:int(r["states"]) for r in csv.DictReader(f)}
    require(len(counts) == 3**7,"coverage")
    for status,total in counts.items():
        ids = compatible(status)
        observed = {tuple(answer[i] for i in ids) for answer in truth}
        require(len(observed) == total,(status,total,len(observed)))
    print(len(counts),"counts match explicit vectors across",len(RULES),"rules")
    check_bounds(counts)
    table = infer.lessons()
    rows = list(memory.templates(table,infer.infer(table)))
    with open("schedules.csv") as f:
        leaves = list(csv.DictReader(f))
    for name in ("worst","total"):
        covered = []
        for leaf in leaves:
            if leaf["objective"] != name:
                continue
            w = leaf["terminal"]
            ids = compatible(w)
            covered.extend(ids)
            codec = memory.Codec(rows,w)
            states = [codec.store(r) for r in rows]
            require(len(set(states)) == counts[w] and max(states) < 2048,w)
            for state,reference in zip(states,truth):
                for i in ids:
                    value = codec.restore(state,RULES[i])
                    require(decoded(value) == reference[i],(w,state,i))
        require(sorted(covered) == list(range(len(RULES))),"coverage")
        print(name,len(tables)*len(covered)*32*3,"individual answers matched")

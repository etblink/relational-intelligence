"""Check recorded encodings and comparison scores by direct sets of outcomes."""
import csv
from itertools import combinations, product
from teacher import named, decisions
from audit import literal, compatible, require


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def verify(groups,actual,policy,expected):
    # Explicitly reconstruct all non-singleton cells from the stored CSV.
    used = set()
    loss = 0
    worst = 0
    rule_ids = compatible(policy)
    for cell in groups:
        require(not used.intersection(cell) and len(cell) == len(set(cell)),"not disjoint")
        used.update(cell)
        tables = [literal(*x) for x in cell]
        require(all(len({row[i] for row in tables}) == 1 for i in rule_ids),"withdrawal")
        outcomes = [actual[x] for x in cell]
        missing = sum(len(set(y)) > 1 for y in zip(*outcomes))
        loss += len(cell)*missing
        worst = max(worst,missing)
    states = len(groups)+len(set(actual)-used)
    require((states,loss,worst) == expected,policy)
    print(policy,"checked",len(groups),"non-singletons across",len(rule_ids),"rules",states,loss,worst)


def run():
    data = list(product(sorted(named(5)),repeat=2))
    # A fresh third report passes one named requirement exactly when the
    # corresponding two old identities differ.
    old = {t:tuple(int(x[i] != x[j]) for x in t for i,j in combinations(range(5),2))
           for t in data}
    pairs = [[(r["author1"],r["source1"]),(r["author2"],r["source2"])] for r in read("merges.csv")]
    verify(pairs,old,"11-11--",(2048,5248,4))
    blocks = [[tuple(s.split("/")) for s in row["members"].split()] for row in read("splits.csv")]
    verify(blocks,old,"11-----",(2048,5868,7))
    # Recompute every fixed-control representative using literal labels.
    queries = [survivors for n in (4,3) for survivors in combinations(range(5),n)]
    def responses(a,b):
        ys = [decisions("".join(a[i] for i in t),"".join(b[i] for i in t)) for t in queries]
        return sum(y << (3*k+j) for k,r in enumerate(ys) for j,y in enumerate(r))
    answers = [(sum(v << j for j,v in enumerate(old[t])),responses(*t)) for t in data]
    for file in ("subsets.csv","ranked.csv"):
        records = read(file)
        results = []
        for r in records:
            mask = int(r["mask"])
            cells = {}
            for bits,truth in answers:
                key = bits & mask
                a,b,n = cells.get(key,(0,0,0))
                cells[key] = (a | truth,b | ~truth,n+1)
            loss = sum((a & b).bit_count()*n for a,b,n in cells.values())
            require((len(cells),loss) == (int(r["states"]),int(r["open"])),r)
            results.append(loss)
        print(file,len(records),"representatives checked, minimum",min(results))

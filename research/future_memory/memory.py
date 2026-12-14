"""A finite encoder for rules that may be revealed after the panel is gone."""
from itertools import combinations
import csv
from infer import check, infer, lessons, local, panels, write

TRIPLES = list(combinations(range(5),3))
FOURS = list(combinations(range(5),4))
LOW = (1 << 15)-1
BLOCK = (1 << 30)-1


def templates(table, probes):
    # Bits 0..14 are the known four-set decisions. Each term is a bit
    # vector of the triple decisions that would change with one reply.
    for a,b in panels(5):
        hits = [local(a,b,t) for t in TRIPLES]
        four = sum(table[local(a,b,t)] << (3*i) for i,t in enumerate(FOURS))
        terms = tuple(sum(1 << (3*i+j) for i,k in enumerate(hits) if k == (u,v))
                      for j,u,v in probes)
        check(sum(t.bit_count() for t in terms) == sum(terms).bit_count(), "overlap")
        yield four, terms


def signature(row, status):
    # '-' denotes an unrevealed bit. Positions are fixed by the public probes.
    four, terms = row
    value = four
    for i,(t,c) in enumerate(zip(terms,status,strict=True)):
        if c == "-":
            value |= t << (45+30*i)
        elif c == "1":
            value |= t << 15
    return value


def resolve(code, later):
    # Only stored expressions and the subsequently supplied rules are used.
    value = code & ((1 << 45)-1)
    for i,c in enumerate(later):
        if c == "1":
            value |= ((code >> (45+30*i)) & BLOCK) << 15
    return value


def read(value, reviewer, keep):
    ids = tuple(sorted(keep))
    if len(ids) < 3:
        return 0
    if len(ids) == 3:
        return (value >> (15+3*TRIPLES.index(ids)+reviewer)) & 1
    if len(ids) == 4:
        return (value >> (3*FOURS.index(ids)+reviewer)) & 1
    return int(any(read(value,reviewer,t) for t in combinations(ids,4)))


class Codec:
    # Shared public dictionary, generated from the hypothesis set.
    def __init__(self, rows, status):
        self.status = status
        self.words = sorted({signature(r,status) for r in rows})
        self.rank = {w:i for i,w in enumerate(self.words)}

    def store(self, row):
        return self.rank[signature(row,self.status)]

    def restore(self, state, later):
        check(all(c == "-" or c == y for c,y in zip(self.status,later,strict=True)), "rule change")
        return resolve(self.words[state],later)


def all_counts(rows):
    # Enumerate every possible early transcript, including replies the
    # actual teacher does not give. Combine terms without recomputing prefixes.
    def visit(prefix, values):
        i = len(prefix)
        if i == len(rows[0][1]):
            yield prefix,len(set(values))
            return
        yield from visit(prefix+"0",values)
        for c,shift in (("1",15),("-",45+30*i)):
            yield from visit(prefix+c,[v | (row[1][i] << shift) for v,row in zip(values,rows)])
    return dict(visit("",[x for x,_ in rows]))


def choice(counts,n):
    # Select a fixed pair without access to the teacher's actual replies.
    # First count branches over budget, then total states, then indices.
    options = []
    for i,j in combinations(range(n),2):
        costs = [v for w,v in counts.items() if w.count("-") == n-2 and w[i] != "-" and w[j] != "-"]
        check(len(costs) == 4,"pair")
        options.append((sum(x > 2048 for x in costs),sum(costs),i,j))
    return min(options)[2:]


def replies():
    with open("replies.csv") as f:
        y = list(csv.DictReader(f))
    return "".join(r["reply"] for r in sorted(y,key=lambda r:int(r["id"])))


def run():
    table = lessons()
    probes = infer(table)
    rows = list(templates(table,probes))
    counts = all_counts(rows)
    n = len(probes)
    chosen = choice(counts,n)
    print("panels",len(rows),"transcripts",len(counts),"pair chosen before reading replies",chosen)
    actual = replies()
    early = "".join(y if j in chosen else "-" for j,y in enumerate(actual))
    print("selected",early,counts[early],"fully known",actual,counts[actual])
    write("frontier.csv","replies states bits",((w,t,(t-1).bit_length()) for w,t in sorted(counts.items())))
    for k in range(n+1):
        subset = {w:t for w,t in counts.items() if w.count("-") == n-k}
        on_path = {w:t for w,t in subset.items() if all(x in ("-",y) for x,y in zip(w,actual))}
        fits = [w for w,t in on_path.items() if t <= 2048]
        print("replies",k,"actual range",min(on_path.values()),max(on_path.values()),
              "fit",len(fits),"of",len(on_path),"other replies included",min(subset.values()),max(subset.values()))
        if k <= 2:
            print("fit transcripts",fits)
    # Named reviewers and their combinations, given the actual rule.
    resolved = [signature(r,actual) for r in rows]
    results = []
    for selection in range(1,8):
        mask = sum(selection << (3*i) for i in range(15))
        for name, part in (("one",LOW),("two",BLOCK << 15),("both",LOW | (BLOCK << 15))):
            total = len({v & mask & part for v in resolved})
            results.append((selection,name,total,(total-1).bit_length()))
    write("states.csv","reviewers withdrawals states bits",results)

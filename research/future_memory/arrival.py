"""Stress the fixed memories and build an 11-bit code for two future uses."""
from collections import Counter, defaultdict
from itertools import product
from infer import check, infer, lessons, panels, parts, write
from memory import LOW, replies, signature, templates
from controls import EDGES, raw, simple, weak
from schedule import choices, load, path
from teacher import decisions


def toggle(x,i):
    # On a partition with at most two classes, switch report i to the other
    # class, then normalize the two names by the first report.
    bits = [int(c) ^ int(j == i) for j,c in enumerate(x)]
    return "".join(str(b ^ bits[0]) for b in bits)


def design(data):
    # Match weak columns two at a time, always changing one report in one
    # column. Spread the cost over the 10 choices of column and report.
    sets = list(parts(5))
    strong = [x for x in sets if not weak(x)]
    small = [x for x in sets if weak(x)]
    matched = {}
    pairs = []
    def link(t,j,i):
        u = list(t)
        u[j] = toggle(u[j],i)
        u = tuple(u)
        if u in matched or t in matched:
            return False
        check(t != u and simple(*t) == simple(*u),"unsafe link")
        matched[t] = matched[u] = min(t,u)
        pairs.append((*t,*u,j,i+1))
        return True

    for x,k in zip(strong,range(len(strong))):
        for v in small:
            link((v,x),0,k % 5)
            link((x,v),1,k % 5)
    # The 36 choices add 64 pairs at the first report and 56 at each other
    # report per column. Add 40 more per column to reach 65,65,66,66,66.
    pool = list(product(small,repeat=2))
    for i,needed in enumerate((1,9,10,10,10)):
        for _ in range(needed):
            for j in (0,1):
                check(any(link(t,j,i) for t in pool),"matching exhausted")
    check(len(pairs) == 656, "pair count")
    write("merges.csv","author1 source1 author2 source2 axis report",pairs)
    words = [matched.get(t,t) for t in data]
    rank = {k:i for i,k in enumerate(sorted(set(words)))}
    return [rank[w] for w in words]


def fresh(a,b):
    replies = []
    for i,j in EDGES:
        p,q,_ = decisions(a[i]+a[j]+"X",b[i]+b[j]+"Y")
        check((p,q) == (int(a[i] != a[j]),int(b[i] != b[j])),"arrival")
        replies.append((p,q))
    return sum(x[j] << (10*j+i) for i,x in enumerate(replies) for j in (0,1))


def profile(codes, observed):
    groups = defaultdict(list)
    for w,v in zip(codes,observed,strict=True):
        groups[w].append(v)
    counts = [0]*20
    largest = 0
    for values in groups.values():
        lost = 0
        for x in values:
            lost |= x ^ values[0]
        for j in range(20):
            if lost >> j & 1:
                counts[j] += len(values)
        largest = max(largest,lost.bit_count())
    return (len(groups),sum(counts),largest,max(counts),*counts)


def run():
    data = list(panels(5))
    table = lessons()
    rows = list(templates(table,infer(table)))
    y = replies()
    truth = [fresh(a,b) for a,b in data]
    actual = [signature(r,y) for r in rows]
    counts = load()
    worst = path(choices(counts,2048,True),y)[0]
    mean = path(choices(counts,2048,False),y)[0]
    scores = []
    def score(name,keys):
        scores.append((name,*profile(keys,truth)))

    score("all_named",[raw(*p) for p in data])
    score("anonymous",[tuple(sorted(t)) for t in data])
    score("single_withdrawal",[v & LOW for v in actual])
    for w,label in [("-"*7,"unresolved_rules"),("-1--1--","fixed_pair"),(worst,"adaptive_worst"),
                    (mean,"adaptive_total"),(y,"known_rules")]:
        score(label,[signature(r,w) for r in rows])
    score("viable_axes",[simple(*p) for p in data])
    improved = design(data)
    score("redesigned",improved)
    check(scores[-1][1:5] == (2048,5248,4,264),"optimality")
    for s in scores:
        print(*s[:5])
    write("arrival.csv","store states open worst_panel worst_pair "+
          " ".join(f"{j}{a+1}{b+1}" for j in "PQ" for a,b in EDGES),scores)
    # Equality of all 45 answer bits implies equality for all survivor sets.
    # Test the exact expression for all remaining rules, not only today's.
    output = []
    for w,t in sorted(counts.items()):
        if not all(c in (v,"-") for c,v in zip(w,y)):
            continue
        words = [signature(row,w) for row in rows]
        capacity = sum(s//2 for s in Counter(words).values())
        compatible = len(set(zip(improved,words))) == len(set(improved))
        check(capacity < 656 or compatible,"inconclusive capacity")
        output.append((w,7-w.count("-"),t,capacity,int(compatible)))
    write("capacity.csv","transcript replies states pair_bound design_fits",output)
    print("fewest replies preserving the optimum",min(r[1] for r in output if r[-1]))
    for k in range(5):
        options = [r for r in output if r[1] == k and r[2] <= 2048]
        print(k,"replies, fitting transcripts",len(options),
              "largest pair bound",max((r[3] for r in options),default=None))

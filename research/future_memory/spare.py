"""Use all 2,048 states with just the two positive early replies."""
from collections import Counter, defaultdict
from itertools import combinations
from infer import check, infer, lessons, panels, write
from memory import replies, signature, templates
from schedule import load
from controls import raw
from arrival import fresh, profile


def match(xs, k):
    # Tiny classes only. Find k disjoint pairs at minimum distance.
    if not k:
        return []
    if len(xs) < 2*k:
        return None
    for i in range(1,len(xs)):
        if (raw(*xs[0]) ^ raw(*xs[i])).bit_count() == 4:
            rest = match(xs[1:i]+xs[i+1:],k-1)
            if rest is not None:
                return [[xs[0],xs[i]]]+rest
    return match(xs[1:],k)


def partition(rows,status):
    groups = defaultdict(list)
    for p,r in zip(panels(5),rows):
        groups[signature(r,status)].append(p)
    return sorted(tuple(sorted(xs)) for xs in groups.values())


def run():
    table = lessons()
    rows = list(templates(table,infer(table)))
    groups = partition(rows,"11-----")
    swap = sorted(tuple(sorted((b,a) for a,b in block)) for block in groups)
    actual = replies()
    checked = 0
    for w,k in load().items():
        if k <= 2048 and w.count("-") >= 4 and all(c in ("-",z) for c,z in zip(w,actual)):
            check(partition(rows,w) in (groups,swap),w)
            checked += 1
    print(checked,"fitting transcripts with at most three replies, same partition up to exchange")
    sizes = Counter(map(len,groups))
    print("class histogram",sorted(sizes.items()))
    packed = []
    squares = 155
    for block in groups:
        n = len(block)
        if n in (1,3):
            if n == 3:
                values = [raw(*p) for p in block]
                check(all((u ^ v).bit_count() == 6 for u,v in combinations(values,2)),block)
                check(((values[0]^values[1]) | (values[0]^values[2])).bit_count() == 9,block)
            packed.extend([[p] for p in block])
        elif n in (7,9):
            matched = match(block,n//2)
            check(matched is not None,block)
            packed.extend(matched)
            packed.extend([[p] for p in block if all(p not in m for m in matched)])
        else:
            check(n in (16,256),"size")
            for j in range(0,n,4):
                sub = block[j:j+4]
                if squares:
                    packed.append(sub)
                    squares -= 1
                else:
                    packed.extend((sub[:2],sub[2:]))
    print("message histogram",sorted(Counter(map(len,packed)).items()))
    check(len(packed) == 2048 and squares == 0,"size")
    assign = {p:k for k,ps in enumerate(packed) for p in ps}
    check(sum(map(len,packed)) == len(assign) == len(rows),"partition")
    score = profile([assign[p] for p in panels(5)],[fresh(*p) for p in panels(5)])
    print("states, open, worst per panel, worst per pair",*score[:4])
    floor = 10*len(rows)-12*2048+2*(sizes[1]+sizes[7]+sizes[9])+6*sizes[3]
    check(score[:3] == (2048,floor,7),"bound")
    write("splits.csv","state size members",
          ((k,len(ps)," ".join(a+"/"+b for a,b in ps)) for k,ps in enumerate(packed) if len(ps)>1))

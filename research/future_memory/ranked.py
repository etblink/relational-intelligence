"""A fixed subset can use the rank of its answers instead of raw bits."""
from itertools import permutations
from infer import check, infer, lessons, panels, parts, write
from memory import replies, signature, templates
from controls import EDGES, evaluate, raw, same


def maximal():
    columns = [same(a) for a in parts(5)]
    size = [len({x & m for x in columns}) for m in range(1024)]
    nxt = [min((size[m | 1 << j] for j in range(10) if not m >> j & 1),default=2049)
           for m in range(1024)]
    feasible = 0
    masks = set()
    for a,s in enumerate(size):
        for b,t in enumerate(size):
            if s*t <= 2048:
                feasible += 1
                if nxt[a]*t > 2048 and s*nxt[b] > 2048:
                    masks.add(a | (b << 10))
    print("all masks",len(size)**2,"feasible",feasible,"maximal",len(masks))
    return masks,size


def run():
    masks,size = maximal()
    table = lessons()
    y = replies()
    values = [signature(r,y) for r in templates(table,infer(table))]
    codes = [raw(a,b) for a,b in panels(5)]
    results = []
    for m in sorted(masks):
        if m not in masks:
            continue
        group = set()
        for perm in permutations(range(5)):
            a,b = (sum(1 << EDGES.index(tuple(sorted((perm[i],perm[j]))))
                       for k,(i,j) in enumerate(EDGES) if m >> (k+shift) & 1) for shift in (0,10))
            group.update((a | b << 10,b | a << 10))
        check(group <= masks,"class")
        masks -= group
        score = evaluate((z & m for z in codes),values)
        check(score[0] == size[m & 1023]*size[m >> 10] <= 2048,"rank")
        results.append((m,len(group),m.bit_count(),*score))
    check(not masks,"coverage")
    write("ranked.csv","mask multiplicity comparisons states rank_bits open P1 Q1 R1 P2 Q2 R2",results)
    print("classes",len(results),"best",min(results,key=lambda r:(r[5],r[0])))

"""Equal fixed-width storage caps and simple baselines on five reports."""
from itertools import combinations, permutations
from math import comb
from infer import check, infer, lessons, panels, write
from memory import BLOCK, LOW, Codec, replies, resolve, signature, templates
from schedule import choices, load, path

EDGES = list(combinations(range(5),2))
TASKS = [sum(1 << (3*i+j) for i in ids) for ids in (range(5),range(5,15)) for j in range(3)]


def same(x):
    return sum(int(x[i] == x[j]) << k for k,(i,j) in enumerate(EDGES))


def raw(a,b):
    return same(a) | (same(b) << 10)


def weak(x):
    return len(set(x)) < 3


def simple(a,b):
    return tuple("*" if weak(x) else x for x in (a,b))


def evaluate(keys,values):
    cells = {}
    for k,v in zip(keys,values,strict=True):
        if k in cells:
            lo,hi,c = cells[k]
            cells[k] = (lo & v,hi | v,c+1)
        else:
            cells[k] = (v,v,1)
    loss = [0]*6
    for lo,hi,c in cells.values():
        if lo != hi:
            for j,task in enumerate(TASKS):
                loss[j] += ((lo ^ hi) & task).bit_count()*c
    return (len(cells),(len(cells)-1).bit_length(),sum(loss),*loss)


def orbits():
    # All fixed choices of 11 out of 20 literal equality bits. The total
    # objective is unchanged by swapping axes or permuting the five reports.
    maps = []
    for p in permutations(range(5)):
        moves = [1 << EDGES.index(tuple(sorted((p[i],p[j])))) for i,j in EDGES]
        v = [0]
        for bit in moves:
            v += [x | bit for x in v]
        maps.append(v)
    pool = {sum(1 << i for i in ids) for ids in combinations(range(20),11)}
    for mask in sorted(pool):
        if mask not in pool:
            continue
        a,b = mask & 1023,mask >> 10
        group = {m[x] | (m[y] << 10) for m in maps for x,y in ((a,b),(b,a))}
        check(group <= pool,"orbit")
        pool -= group
        yield mask,len(group)
    check(not pool,"missing masks")


def run():
    table = lessons()
    rows = list(templates(table,infer(table)))
    data = list(panels(5))
    y = replies()
    truth = [signature(r,y) for r in rows]
    both = [raw(a,b) for a,b in data]
    costs = load()
    result = []
    def add(name, keys):
        result.append((name,*evaluate(keys,truth)))

    add("named_all",both)
    add("pair_counts", [(same(a)^same(b),same(a)&same(b)) for a,b in data])
    add("anonymous_groups", [tuple(sorted(p)) for p in data])
    add("single_withdrawal", [v & LOW for v in truth])
    add("viable_axes", [simple(a,b) for a,b in data])
    for w,name in (("-"*7,"unresolved_rules"),("-1--1--","fixed_pair"),
                   (path(choices(costs,2048,True),y)[0],"adaptive_worst"),
                   (path(choices(costs,2048,False),y)[0],"adaptive_total"),(y,"known_rules")):
        codec = Codec(rows,w)
        states = [codec.store(r) for r in rows]
        check([codec.restore(s,y) for s in states] == truth,w)
        add(name, states)
    # Retain the first concrete ambiguity of each simple lossy control.
    sample = []
    for name, keys in (("anonymous_groups",[tuple(sorted(t)) for t in data]),
                       ("single_withdrawal",[v & LOW for v in truth])):
        seen = {}
        for i,k in enumerate(keys):
            j = seen.setdefault(k,i)
            diff = truth[i] ^ truth[j]
            if diff:
                bit = (diff & -diff).bit_length()-1
                sample.append((name,*data[j],*data[i],bit))
                break
    write("counterexamples.csv","store author1 source1 author2 source2 bit",sample)
    search = [(m,n,*evaluate((z & m for z in both),truth)) for m,n in orbits()]
    check(sum(t[1] for t in search) == comb(20,11),"subset coverage")
    best = min(search,key=lambda t:(t[4],t[0]))
    print("fixed subsets",sum(t[1] for t in search),"orbits",len(search),"best mask",best[0])
    header = "states rank_bits open P1 Q1 R1 P2 Q2 R2"
    write("subsets.csv","mask multiplicity "+header,search)
    result.append(("fixed_11_bits",*best[2:]))
    write("controls.csv","store "+header,result)
    print("individual decisions",len(data)*45)
    for r in result:
        print(*r)

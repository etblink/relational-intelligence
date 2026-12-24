"""RI-WD-14. Bit masks, reachable transcripts and cube edges. No study imports."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json

if not __debug__:
    raise SystemExit('Enable assertions')

V = range(8)
F = range(1, 255)
FULL = 255
P = (240, 204, 170)  # vertex masks with B, C or D equal to 1
EDGES = [(i, j) for i, j in combinations(V, 2) if i ^ j in (1, 2, 4)]
PAIRS = list(combinations(range(3), 2))


def count(x):
    return bin(x).count('1')


def split(h, i):
    return h & ~P[i], h & P[i]


def blocks(s):
    cells = [FULL]
    for i in s:
        cells = [child for h in cells for child in split(h, i)]
    return cells


def determined(f, h):
    return (f & h) in (0, h)


def allowed_traces(f, strict):
    # Nonrecursive language of permitted ordered readings with their replies.
    pending = [(FULL, ())]
    reached = set()
    while pending:
        parent, path = pending.pop()
        for i in range(3):
            lo, hi = split(parent, i)
            if not lo or not hi:
                continue
            ok = (count(f & lo) == count(f & hi) if strict else
                  not (determined(f, lo) or determined(f, hi)))
            if ok:
                for reply, child in enumerate((lo, hi)):
                    extended = path + ((i, reply),)
                    reached.add(extended)
                    pending.append((child, extended))
    return frozenset(reached)


def edge_vector(f):
    return tuple(((f >> i) ^ (f >> j)) & 1 for i,j in EDGES)


def fields(f):
    single = (count(f),) + tuple(count(f & x) for x in P)
    active = [2*k != single[0] for k in single[1:]]
    risk, diagnostic = [], []
    for n in range(4):
        for s in combinations(range(3), n):
            cells = blocks(s)
            flags = [determined(f, h) for h in cells]
            diagnostic.extend(flags)
            risk.append(sum(flags)*count(cells[0]))  # numerator over 8
    flags00 = tuple(determined(f, FULL & ~(P[i] | P[j])) for i,j in PAIRS)
    bits = tuple(flag for flag,(i,j) in zip(flags00, PAIRS) if active[i] != active[j])
    assert len(bits) in (0,2)
    basic = single, tuple(risk)
    ops = allowed_traces(f, False), allowed_traces(f, True)
    return dict(single=single,risk=tuple(risk),basic=basic,edge=edge_vector(f),
                diagnostic=tuple(diagnostic),ops=ops,weak=ops[0],strong=ops[1],
                bits=bits, fixed=flags00)


def table(rules, key, value):
    buckets = defaultdict(set)
    for f in rules:
        buckets[key(f)].add(value(f))
    return buckets


def histogram(buckets):
    return dict(sorted(Counter(map(len, buckets.values())).items()))


def independent_counts(rules, db):
    classes = {k: len({db[f][k] for f in rules}) for k in
               ('single','risk','basic','edge','diagnostic','weak','strong','ops')}
    assert classes['edge'] == classes['diagnostic'] == len(rules)//2
    pairs = [(f,g) for f,g in combinations(rules,2) if db[f]['basic'] == db[g]['basic']]
    split_counts = {k: sum(db[f][k] != db[g][k] for f,g in pairs)
                    for k in ('diagnostic','weak','strong','ops')}
    return dict(classes=classes, matched=len(pairs), split_counts=split_counts)


def main():
    db = {f: fields(f) for f in F}
    balanced = [f for f in F if count(f)==4]
    linear = set()
    for m in range(1,8):
        f = sum((count(m & x)%2) << x for x in V)
        linear.update([f, FULL ^ f])
    groups = dict(all=F, balanced=balanced, affine=sorted(linear))
    checks = {n: independent_counts(fs,db) for n,fs in groups.items()}
    # Reconstruct the normalized rule on vertices by walking from vertex zero.
    masks = 0
    for f in F:
        v = db[f]['edge']
        recovered = [0]
        for x in range(1,8):
            parent = x & (x-1)
            recovered.append(recovered[parent] ^ v[EDGES.index((parent,x))])
        assert sum(b<<x for x,b in enumerate(recovered)) == (f if f%2==0 else FULL ^ f)
        # Test each reply branch against the induced subcube.
        for i in range(3):
            for h in split(FULL,i):
                for j in range(3):
                    if i==j:
                        continue
                    for child in split(h,j):
                        vertices = tuple(x for x in V if child & (1<<x))
                        assert determined(f,child) == (v[EDGES.index(vertices)]==0)
                        masks += 1
    distances = Counter()
    for f,g in combinations(F,2):
        diff = f ^ g
        boundary = sum(bool(diff & (1<<x)) != bool(diff & (1<<y)) for x,y in EDGES)
        d = sum(x!=y for x,y in zip(db[f]['edge'],db[g]['edge']))
        assert d == boundary and (d==0) == (g==FULL ^ f)
        distances[d] += 1
    # Post hoc. Side information is the combined forecast. No extra rule lookup.
    def grouped(key, out):
        return table(F,lambda f:key(db[f]),lambda f:db[f][out])
    by_size = {out:histogram(grouped(lambda x:x['basic'],out))
               for out in ('ops','weak','strong','diagnostic')}
    assert max(by_size['weak']) == max(by_size['strong']) == max(by_size['ops']) == 4
    def collisions(key,out):
        return sum(len(bucket)>1 for bucket in grouped(key,out).values())
    tag = lambda x:(x['basic'],x['bits'])
    assert collisions(tag,'ops') == 0
    fixed = [collisions(lambda x:(x['basic'],tuple(x['fixed'][i] for i in pos)),'ops')
             for pos in combinations(range(3),2)]
    assert min(fixed)>0
    # An explicit four-rule lower bound. Strings are in lexicographic BCD order.
    witness = ['00011110','00101101','01001011','10000111']
    rows = [db[int(s[::-1],2)] for s in witness]
    for key,size in [('basic',1),('bits',4),('weak',4),('strong',4)]:
        assert len({row[key] for row in rows}) == size
    return dict(independent=checks, conditional_edge_checks=masks, pair_checks=sum(distances.values()),
                edge_disagreement_counts=dict(sorted(distances.items())),
                forecast_buckets_by_required_classes=by_size, lower_bound_rules=witness,
                lower_bound_tags=[list(map(int,r['bits'])) for r in rows],
                unresolved_after_tag={k:collisions(tag,k) for k in ('ops','diagnostic')},
                unresolved_fixed_two_flags=fixed,
                unresolved_without_risk=collisions(lambda x:(x['single'],x['bits']),'ops'))


if __name__ == '__main__':
    print(json.dumps(main(),indent=2))

"""RI-ME-05. Enumerate latent supports, then ask only about unresolved distinctions."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'self_correction'))
import format_fault as previous

s = previous.s
ROWS = s.BATCH + [s.POOL[27], previous.merged_menu()[516]]
BITS = [1 << i for i in range(6)]
PAIRS = list(combinations(range(6), 2))
TRIPLES = list(combinations(range(6), 3))
NEEDS = {(a,b): (n, sum(bit for bit,r in zip(BITS, ROWS, strict=True)
                         if s.opposed(r,a,b)))
         for (a,b),n in s.OLD.items() if n < 3}
TESTS = sorted(set(NEEDS.values()))


def layouts():
    # Each column is the bit mask of reports it can affect. Grow one row at a time.
    states = {()}
    for bit in BITS:
        following = set()
        for d in states:
            ext = d + (0, 0)
            for i,j in combinations(range(len(ext)), 2):
                cols = list(ext)
                cols[i] |= bit
                cols[j] |= bit
                following.add(tuple(sorted(filter(None, cols))))
        states = following
    return sorted(states)


def indices(mask):
    return [i for i,x in enumerate(BITS) if mask & x]


def observations(d):
    rows = [sum(1 << k for k,col in enumerate(d) if col & bit) for bit in BITS]
    g = tuple((rows[i] & rows[j]).bit_count() for i,j in PAIRS)
    t = tuple((rows[i] & rows[j] & rows[k]).bit_count() for i,j,k in TRIPLES)
    return g,t


def guarantee(columns):
    # For a class of layouts, take the union of possible single-cause supports.
    # The two explanations can use different layouts, each contributing one fault.
    for old,mask in TESTS:
        if any((mask & ~union(c)) == 0 for c in combinations(columns, 2-old)):
            return False
    return True


def union(c):
    return 0 if not c else c[0] | c[-1]


def solve(group, full=False):
    # Each member is (layout, triple signature, guarantee assuming that layout).
    # A positive leaf must exclude collisions even across different layouts.
    if len(group) == 1:
        return 0, None
    if not full:
        if not any(r[2] for r in group):
            return 0, None
        if guarantee(set(c for d,_,_ in group for c in d)):
            return 0, None
    options = []
    for q in range(len(TRIPLES)):
        parts = defaultdict(list)
        for r in group:
            parts[r[1][q]].append(r)
        if len(parts) >= 2:
            depth = 1 + max(solve(part, full)[0] for part in parts.values())
            options.append((depth,q))
    assert options, 'indistinguishable residual layouts'
    return min(options)


def averages(d):
    # Exact uniform sign average, independent of the intersection formulas.
    active = [[j for j,col in enumerate(d) if col & bit] for bit in BITS]
    ys = [tuple(sum(z[j] for j in ix) for ix in active)
          for z in product((-1,1), repeat=len(d))]
    def mean(fn):
        n,r = divmod(sum(map(fn,ys)),len(ys))
        assert r == 0
        return n
    assert all(mean(lambda y: y[i]**2) == 2 for i in range(6))
    g,t = observations(d)
    assert tuple(mean(lambda y: y[i]*y[j]) for i,j in PAIRS) == g
    table = dict(zip(PAIRS,g,strict=True))
    moments = []
    for (i,j,k),count in zip(TRIPLES,t,strict=True):
        assert mean(lambda y: y[i]*y[j]*y[k]) == 0
        m = mean(lambda y: y[i]**2*y[j]*y[k])
        assert m == 2*table[j,k] + 2*table[i,j]*table[i,k] - 2*count
        moments.append(m)
    return moments


def main():
    groups = defaultdict(list)
    sizes = Counter()
    for d in layouts():
        sizes[len(d)] += 1
        g,t = observations(d)
        groups[g].append((d,t,guarantee(d)))
    baseline = tuple(sorted(sum(BITS[i] for i in col) for col in previous.causes(ROWS)))
    # Triangle or common hub on 0,1,2. The last three rows are parallel.
    examples = {'ME04':baseline, 'triangle':(3,5,6,56,56), 'hub':(1,2,4,7,56,56)}
    examples.update(cross_A=(7,26,41,52), cross_B=(11,22,37,56))
    assert observations(examples['cross_A'])[0] == observations(examples['cross_B'])[0]
    assert observations(examples['triangle'])[0] == observations(examples['hub'])[0]
    cross = []
    hist = Counter()
    counts = Counter()
    for g,group in groups.items():
        assert len(set(t for _,t,_ in group)) == len(group)
        union = set(c for d,_,_ in group for c in d)
        ok = sum(int(yes) for _,_,yes in group)
        pooled = guarantee(union)
        state = ('certified' if pooled else 'none' if not ok else
                 'cross_only' if ok == len(group) else 'mixed')
        a,q = solve(group)
        if state == 'cross_only':
            left,right = sorted(d for d,_,_ in group)
            u,v = next((x,y) for x in left for y in right if x | y == 63)
            records = s.ARCHIVE + ROWS
            answers = s.labels(records,s.p.T)
            for i in indices(u):
                answers[486+i] *= -1
            errors = s.defects(records,answers)
            assert errors[s.p.T] == {486+i for i in indices(u)}
            assert errors[s.p.X] == {486+i for i in indices(v)}
            cross.append(dict(T_layout=left,X_layout=right,T_fault=u,X_fault=v,
                              answers=answers[486:],query=TRIPLES[q]))
        b,_ = solve(group,True)
        assert a <= b
        hist[len(group),ok,state,a,b] += 1
        counts['classes'] += 1
        counts['layouts'] += len(group)
        counts['safe_known'] += ok
        counts['safe_pooled'] += len(group)*pooled
        counts['ambiguous_classes'] += len(group)>1
        counts['decision_queries_needed_classes'] += a>0
        counts['decision_queries_needed_layouts'] += len(group)*(a>0)
        counts['classes_'+state] += 1
    witnesses = {}
    for label,d in examples.items():
        g,t = observations(d)
        group = groups[g]
        assert d in [x for x,_,_ in group]
        depth,q = solve(group)
        moments = averages(d)
        assert moments == averages(d[::-1])
        witnesses[label] = dict(supports=list(map(indices,d)), gram_upper=g,
            layouts=len(group), guaranteed=guarantee(d), depth=depth,
            query=None if q is None else TRIPLES[q],
            mixed_fourth=moments, triple_counts=t)
    assert witnesses['ME04']['guaranteed'] and guarantee(BITS)
    print(json.dumps(dict(counts=counts, layout_sizes=sizes, treating_as_separate=guarantee(BITS),
        cross_collisions=cross, critical_pairs=[[a,b,n,indices(mask)] for (a,b),(n,mask) in NEEDS.items()],
        histogram=[dict(size=k, safe=w, status=z, decision=a, reconstruct=b, classes=n)
                   for (k,w,z,a,b),n in sorted(hist.items())], witnesses=witnesses),indent=2))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()

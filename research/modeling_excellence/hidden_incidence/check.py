"""Separate finite check. No import from the discovery program or earlier studies."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod
from pathlib import Path
import json

if not __debug__:
    raise SystemExit('Assertions required')
ROOT = Path(__file__).resolve().parent
read = lambda path: json.loads((ROOT/path).read_bytes())
results = read('results.json')
archive = read('../imperfect_teacher/results.json')['design']
follow = read('../self_correction/format.json')
models = read('../priorities/results.json')['hypotheses']
assert len(models) == 100
rows = [r['key'] for r in archive['questions'] + follow['questions']]
assert archive['chosen'] == [3,33,60,305] and follow['selected'] == [27,516]
assert all(r[0] == 0 for r in rows)


def sign(a,row):
    _,eb,ec,hb,hc,tb,tc = row
    def cost(e,h,t):
        if a == 100:
            return 4*(e + max(h,t))
        _,u,v = models[a]
        return 4*e + u*h + v*t
    b,c = cost(eb,hb,tb),cost(ec,hc,tc)
    # Total expected costs multiplied by 64.
    return (16*c + 12*b) - (16*b + 9*c)


critical = []
for a in (95,100):
    for b,n in enumerate(archive['old_distances'][str(a)]):
        if a != b and n < 3:
            critical.append([a,b,n,[i for i,r in enumerate(rows) if sign(a,r)*sign(b,r)<0]])
assert critical == results['critical_pairs']
rules = {a for a,b,n,ix in critical} | {b for a,b,n,ix in critical}
# For each rule and single faulty column, encode the complete set of possible
# six-answer transcripts as a 64-bit integer. Bit i of a transcript means B.
possible = {}
for rule in rules:
    mistakes = [sum(1<<i for i,r in enumerate(rows)
                    if sign(rule,r)*(1 if t>>i & 1 else -1)<0) for t in range(64)]
    possible[rule] = [sum(1<<t for t,w in enumerate(mistakes) if w | c == c)
                      for c in range(64)]


def safe(cols):
    flex = {}
    for a in rules:
        live = 0
        for col in cols:
            live |= possible[a][col]
        flex[a] = live
    for a,b,n,_ in critical:
        # Each old disagreement must consume a different explanation's fault.
        for spent_a in (0,1):
            spent_b = n-spent_a
            if spent_b in (0,1):
                x = possible[a][0] if spent_a else flex[a]
                y = possible[b][0] if spent_b else flex[b]
                if x & y:
                    return False
    return True


I = range(6)
pairs = tuple(combinations(I,2))
triples = tuple(combinations(I,3))
members = {c:frozenset(i for i in I if c>>i & 1) for c in range(1,64)}


def generate(left=(2,)*6, picked=()):
    # Finish the first incomplete row with an unordered batch of columns.
    i = next((i for i in I if left[i]), None)
    if i is None:
        yield tuple(sorted(picked))
        return
    candidates = [c for c,ids in members.items() if i in ids and all(left[k] for k in ids)]
    for batch in combinations_with_replacement(candidates,left[i]):
        new = tuple(left[k]-sum(k in members[c] for c in batch) for k in I)
        if min(new) >= 0:
            yield from generate(new,picked+batch)


def rebuild(g,t):
    # Two slots per row. A row sharing both slots belongs to the same block.
    # Its one-slot neighbors group by whether a triple has a common slot.
    result = Counter()
    for i in I:
        block = {j for j in I if g[i][j] == 2}
        rem = {j for j in I if g[i][j] == 1}
        slots = []
        while rem:
            j = min(rem)
            same = {j} | {k for k in rem-{j} if t[frozenset((i,j,k))]}
            slots.append(block | same)
            rem -= same
        assert len(slots) <= 2
        slots.extend([block]*(2-len(slots)))
        result |= Counter(sum(1<<j for j in ids) for ids in slots)
    return tuple(sorted(result.elements()))


groups = defaultdict(dict)
labeled = Counter()
known = {}
for cols in generate():
    assert cols not in known
    slots = [{k for k,c in enumerate(cols) if i in members[c]} for i in I]
    assert all(len(x)==2 for x in slots)
    g = [[len(x & y) for x in slots] for y in slots]
    t = {frozenset((i,j,k)):len(slots[i]&slots[j]&slots[k]) for i,j,k in triples}
    assert rebuild(g,t) == cols
    key = tuple(g[i][j] for i,j in pairs)
    # Independent standard Gaussians give the three pairings only.
    gauss = tuple(g[i][i]*g[j][k]+2*g[i][j]*g[i][k] for i,j,k in triples)
    signs = tuple(x-2*y for x,y in zip(gauss,t.values(),strict=True))
    groups[key][cols] = (gauss,signs)
    known[cols] = safe(cols)
    labeled[len(cols)] += factorial(len(cols)) // prod(factorial(n) for n in Counter(cols).values())

for m in range(2,13):
    assert labeled[m] == sum((-1)**(m-j)*comb(m,j)*comb(j,2)**6 for j in range(m+1))
assert Counter(str(len(c)) for c in known) == results['layout_sizes']


def done(group,complete):
    if complete:
        return len(group) == 1
    return not any(known[c] for c in group) or safe(set().union(*group))


def depth(group,complete):
    # Exhaust zero and one question. For depth two, require a fixed pair
    # that works even without adapting the second question to the first.
    for n in range(3):
        for qs in combinations(range(20),n):
            buckets = defaultdict(list)
            for c,(_,signs) in group.items():
                buckets[tuple(signs[q] for q in qs)].append(c)
            if all(done(part,complete) for part in buckets.values()):
                return n
    raise AssertionError('No fixed pair suffices')


hist = Counter()
cross = set()
for group in groups.values():
    assert len({v[0] for v in group.values()}) == 1
    assert len({v[1] for v in group.values()}) == len(group)
    n = sum(known[c] for c in group)
    status = ('none' if not n else 'mixed' if n < len(group) else
              'certified' if safe(set().union(*group)) else 'cross_only')
    if status == 'cross_only':
        cross.add(tuple(sorted(group)))
    hist[len(group),n,status,depth(group,False),depth(group,True)] += 1
assert hist == {(r['size'],r['safe'],r['status'],r['decision'],r['reconstruct']):r['classes']
                for r in results['histogram']}
for row in results['cross_collisions']:
    a,b = tuple(row['T_layout']),tuple(row['X_layout'])
    cross.remove((a,b))
    assert sorted(63-c for c in a) == list(b)
    # Twice the orthogonal map U = J/2 - I. It complements each row.
    u = [[1 - 2*(i == j) for j in range(4)] for i in range(4)]
    assert all(sum(x*y for x,y in zip(v,w)) == 4*(v==w) for v in u for w in u)
    for i in I:
        assert [sum(v[j] for j,c in enumerate(a) if i in members[c]) for v in u] == [
            2*(i not in members[c]) for c in a]
    assert row['T_fault'] in a and row['X_fault'] in b
    t = sum(1<<i for i,x in enumerate(row['answers']) if x==1)
    assert possible[95][row['T_fault']] & possible[100][row['X_fault']] & (1<<t)
assert not cross
stats = results['counts']
assert stats['layouts'] == len(known) and stats['classes'] == len(groups)
assert stats['safe_known'] == sum(known.values())
assert stats['safe_pooled'] == sum(k*n for (k,w,z,a,b),n in hist.items() if z=='certified')
assert stats['ambiguous_classes'] == sum(len(v)>1 for v in groups.values())
assert stats['decision_queries_needed_classes'] == sum(n for (k,w,z,a,b),n in hist.items() if a)
assert stats['decision_queries_needed_layouts'] == sum(k*n for (k,w,z,a,b),n in hist.items() if a)
for key in ('certified','none','mixed','cross_only'):
    assert stats['classes_'+key] == sum(n for (k,w,z,a,b),n in hist.items() if z==key)
for w in results['witnesses'].values():
    cols = tuple(sum(1<<i for i in idx) for idx in w['supports'])
    group = groups[tuple(w['gram_upper'])]
    assert known[cols] == w['guaranteed'] and len(group)==w['layouts']
    assert group[cols][1] == tuple(w['mixed_fourth'])
    if w['query']:
        q = triples.index(tuple(w['query']))
        assert len({v[1][q] for v in group.values()}) == len(group)
print('Verified layouts, transcript comparisons, reconstruction, question bounds and controls.')

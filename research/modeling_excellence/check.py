"""Same-author second implementation. No imports from the candidate."""
from itertools import combinations, permutations, product
from functools import cmp_to_key
from fractions import Fraction
from pathlib import Path
import json

if not __debug__:
    raise SystemExit('Assertions required')
data = json.loads(Path('results.json').read_bytes())
orders = list(permutations(range(3)))
train = [(n, t) for n in (1, 3, 5) for t in (1, 2, 4)]
probe = [(n, t) for n in (2, 4, 6) for t in (1, 3, 5)]
tests = list(combinations([(n, t) for n in (1, 3, 5, 7) for t in (3, 5, 6, 7)], 3))
assert len(tests) == data['transfer_cases'] == 560


def enumerate_costs(items, joined):
    # Count equally likely worlds, including outcomes of never-executed checks.
    costs = {o: 0 for o in orders}
    for flags in product((0, 1), repeat=3):
        if joined and flags[0] != flags[1]:
            continue
        mass = 1
        for i, (q, _) in enumerate(items):
            if not (joined and i == 1):
                mass *= q if flags[i] else 8-q
        for order in orders:
            expense = 0
            accepted = True
            for i in order:
                expense += items[i][1]
                if flags[i]:
                    accepted = False
                    break
            assert accepted == (sum(flags) == 0)
            costs[order] += mass * expense
    return {o: Fraction(v, 64 if joined else 512) for o, v in costs.items()}


def compare(x, y, d, k, reverse=False):
    a, b = x
    c, e = y
    return c**d * b**k - a**d * e**k or ((e-b) if reverse else (b-e)) or c-a


def sorted_order(row, d, k, reverse=False):
    return tuple(sorted(range(3), key=cmp_to_key(lambda i, j: compare(row[i],row[j],d,k,reverse))))


def first(pair, d, k):
    return int(compare(*pair, d, k) > 0)


costs = [enumerate_costs(t, False) for t in tests]


def validate(record, decisions):
    loss = [row[o]-min(row.values()) for row,o in zip(costs,decisions,strict=True)]
    assert record['optimal'] == loss.count(0)
    assert Fraction(record['mean_excess']) == sum(loss) / len(loss)
    assert Fraction(record['max_excess']) == max(loss)
    j = tests.index(tuple(map(tuple, record['example'])))
    assert loss[j] == max(loss) and tuple(record['order']) == decisions[j]
    assert costs[j][tuple(record['best_order'])] == min(costs[j].values())


for key, (d,k) in dict(cost=(0,1), likelihood=(1,0), teacher=(1,1), full=(1,1)).items():
    validate(data['controls'][key], [sorted_order(t,d,k) for t in tests])
for fit in data['fits']:
    d = fit['d']
    ks = list(range(3*d+1))
    choices = {k:[sorted_order(t,d,k) for t in tests] for k in ks}
    for k in ks:
        validate(fit['rules'][str(k)], choices[k])
    a = list(combinations(train,2))
    misses = {k:{j for j,p in enumerate(a) if first(p,d,k)!=first(p,1,1)} for k in ks}
    assert fit['observations']['verdict'] == fit['observations']['equal_cost'] == ks
    assert all(a[j][0][1]!=a[j][1][1] for subset in misses.values() for j in subset)
    for j, change in enumerate(fit['flips']):
        assert change['fit'] == [k for k in ks if misses[k]=={j}]
    live = [k for k in ks if not misses[k]]
    assert live == fit['observations']['menu_A']
    for step in fit['probes']:
        def quality(p):
            votes = sum(first(p,d,k) for k in live)
            return abs(2*votes-len(live))
        p = min(combinations(probe,2),key=quality)
        assert p == tuple(map(tuple,step['pair'])) and step['choice'] == first(p,1,1)
        assert step['groups']==[[k for k in live if first(p,d,k)==i] for i in (0,1)]
        live = [k for k in live if first(p,d,k)==first(p,1,1)]
    assert live == fit['observations']['final']
    assert all(len({first(p,d,k) for k in live})==1 for p in combinations(probe,2))
    for name, group in fit['observations'].items():
        for n, field in [(1,'first'),(3,'order')]:
            assert fit['coverage'][name][field] == sum(
                len({choices[k][j][:n] for k in group})==1 for j in range(len(tests)))

source = data['intervention']
assert list(map(tuple, source['order_key'])) == orders
assert len(source['cases']) == 686
assert len({(r['q'],r['r'],r['c'],r['shared']) for r in source['cases']}) == 686
for shared in (False,True):
    losses = []
    best_before = best_after = 0
    for case in source['cases']:
        if case['shared'] != shared:
            continue
        items = [(case['q'],1),(case['q'],2),(case['r'],case['c'])]
        tbl = enumerate_costs(items,shared)
        assert [64*tbl[o] for o in orders] == case['costs64']
        before = sorted_order(items,1,1)
        after = (2,0,1) if before[0]==2 else (0,2,1)
        assert before == tuple(case['original']) and after == tuple(case['moved'])
        best_before += tbl[before] == min(tbl.values())
        best_after += tbl[after] == min(tbl.values())
        losses.append(tbl[before]-tbl[after])
        assert case['gain64'] == losses[-1]*64
    s = source['counts']['shared' if shared else 'independent']
    assert best_before == s['original_optimal'] and best_after == s['moved_optimal']
    assert (s['better'],s['ties'],s['worse']) == (sum(v>0 for v in losses),
            losses.count(0),sum(v<0 for v in losses))
    assert Fraction(s['mean_gain']) == sum(losses)/343
print('Verified both grids, all fits, 560 transfer triples, and 686 source cases.')

# Follow-up. Use cross products and enumerate both possible two-check orders.
for fit, result in zip(data['fits'],json.loads(Path('boundary.json').read_bytes()),strict=True):
    d = fit['d']
    live = fit['observations']['final']
    assert d == result['d']
    assert result['before_probe_min_optimal'] == min(
        fit['rules'][str(k)]['optimal'] for k in fit['observations']['menu_A'])
    found = []
    for x,y in combinations(product(range(1,8),repeat=2),2):
        picks = {first((x,y),d,k) for k in live}
        if len(picks)>1:
            left = 8*x[1]+(8-x[0])*y[1]
            right = 8*y[1]+(8-y[0])*x[1]
            found.append(dict(pair=[list(x),list(y)], gap8=abs(left-right),
                              low=first((x,y),d,min(live)), high=first((x,y),d,max(live))))
    assert found == result['disputes']
    assert max(found,key=lambda case:case['gap8']) == result['largest']
    seen = a + [tuple(map(tuple,step['pair'])) for step in fit['probes']]
    extra = [(k,s) for k in range(3*d+1) for s in (1,-1)
             if all((compare(*p,d,k,s<0)>0)==first(p,1,1) for p in seen)]
    assert list(map(list,extra)) == result['alternate_ties']['compatible']
    assert all(sorted_order(t,d,k,s<0)==sorted_order(t,1,1) for t in tests for k,s in extra)
print('Verified widened pairs, largest expected gaps and the alternative tie convention.')

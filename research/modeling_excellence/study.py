"""RI-ME-01. Exact finite choices, transfer and a common-source intervention."""
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product

A = list(product((1, 3, 5), (1, 2, 4)))
B = list(product((2, 4, 6), (1, 3, 5)))
T = list(product((1, 3, 5, 7), (3, 5, 6, 7)))
assert not (set(A) & set(B) or set(T) & (set(A) | set(B)))
TEST = list(combinations(T, 3))
ORDERS = list(permutations(range(3)))


def rank(items, score):
    return tuple(sorted(range(len(items)), key=lambda i:
                        (-score(*items[i]), items[i][1], -items[i][0], i)))


def teacher(items):
    return rank(items, lambda q, c: F(q, c))


def candidate(items, d, k):
    return rank(items, lambda q, c: F(q**d, c**k))


def verdict(order, failed):
    for i in order:
        if failed[i]:
            return False
    return True


def work(items, order, shared=False):
    """Expected work in units of 1/64. Each distinct source passes once."""
    seen = set()
    mass, total = 64, 0
    for step, i in enumerate(order):
        q, c = items[i]
        total += mass * c
        source = 0 if shared and i == 1 else i
        if step < 2 and source not in seen:
            assert mass % 8 == 0
            mass = mass // 8 * (8 - q)
        seen.add(source)
    return total


COST = [{o: work(t, o) for o in ORDERS} for t in TEST]
BEST = [min(row.values()) for row in COST]


def report(orders):
    loss = [row[o] - b for row, o, b in zip(COST, orders, BEST, strict=True)]
    j = loss.index(max(loss))
    return dict(optimal=loss.count(0), mean_excess=str(F(sum(loss), 64 * len(TEST))),
                max_excess=str(F(loss[j], 64)), example=TEST[j], order=orders[j],
                best_order=min(COST[j], key=COST[j].get))


def learn(d):
    pairs = list(combinations(A, 2))
    keys = list(range(3*d+1))
    labels = [teacher(p)[0] for p in pairs]
    predictions = {k: [candidate(p, d, k)[0] for p in pairs] for k in keys}
    for p in pairs:
        for bits in product((False, True), repeat=2):
            assert all(verdict(candidate(p, d, k), bits) == verdict(teacher(p), bits)
                       for k in keys)
    equal = [j for j, (x, y) in enumerate(pairs) if x[1] == y[1]]
    cheap = [k for k in keys if all(predictions[k][j] == labels[j] for j in equal)]
    live = [k for k in keys if predictions[k] == labels]
    flips = []
    for j, p in enumerate(pairs):
        changed = labels.copy()
        changed[j] ^= 1
        fit = [k for k in keys if predictions[k] == changed]
        flips.append(dict(pair=p, fit=fit, status='contradiction' if not fit else
                          'substitution' if len(fit) == 1 else 'ambiguous'))

    # Probe choice depends only on remaining candidates and the unused menu.
    initial = live.copy()
    trace = []
    while len(live) > 1:
        def split(p):
            left = [k for k in live if candidate(p, d, k)[0] == 0]
            return left, [k for k in live if k not in left]
        def size(p):
            return max(map(len, split(p)))
        p = min(combinations(B, 2), key=lambda p: (size(p), p))
        if size(p) == len(live):
            break
        groups = split(p)
        answer = teacher(p)[0]
        trace.append(dict(pair=p, groups=groups, choice=answer))
        live = groups[answer]
    assert d in live

    # Transfer is computed only after closing the observation protocol.
    orders = {k: [candidate(t, d, k) for t in TEST] for k in keys}
    def coverage(ks):
        first = whole = 0
        witness = None
        for j, t in enumerate(TEST):
            rows = {k: orders[k][j] for k in ks}
            first += len({o[0] for o in rows.values()}) == 1
            whole += len(set(rows.values())) == 1
            if rows[min(ks)] != rows[max(ks)]:
                if witness is None or (not witness['first_differs'] and
                                        rows[min(ks)][0] != rows[max(ks)][0]):
                    witness = dict(items=t, extremes={k: rows[k] for k in (min(ks), max(ks))},
                                   first_differs=rows[min(ks)][0] != rows[max(ks)][0])
        return dict(first=first, order=whole, witness=witness)
    return dict(d=d, observations=dict(verdict=keys, equal_cost=cheap, menu_A=initial, final=live),
                flips=flips, flip_counts=dict(Counter(x['status'] for x in flips)), probes=trace,
                coverage={s: coverage(ks) for s, ks in [('verdict', keys), ('equal_cost', cheap),
                          ('menu_A', initial), ('final', live)]},
                rules={k: report(v) for k, v in orders.items()})


def intervention():
    out = []
    for q, r, c in product(range(1, 8), repeat=3):
        items = ((q, 1), (q, 2), (r, c))
        original = teacher(items)
        assert original.index(0) < original.index(1)
        moved = tuple(i for i in original if i != 1) + (1,)
        for failed in product((False, True), repeat=3):
            assert verdict(original, failed) == verdict(moved, failed) == (not any(failed))
        for shared in (False, True):
            costs = [work(items, o, shared) for o in ORDERS]
            before, after = [costs[ORDERS.index(x)] for x in (original, moved)]
            out.append(dict(q=q, r=r, c=c, shared=shared, original=original, moved=moved,
                            costs64=costs, gain64=before-after, optimal=after == min(costs),
                            original_optimal=before == min(costs)))
    counts = {}
    for flag in [False, True]:
        rows = [x for x in out if x['shared'] == flag]
        gains = [x['gain64'] for x in rows]
        counts['shared' if flag else 'independent'] = dict(
            better=sum(x > 0 for x in gains), ties=gains.count(0), worse=sum(x < 0 for x in gains),
            original_optimal=sum(x['original_optimal'] for x in rows),
            moved_optimal=sum(x['optimal'] for x in rows),
            mean_gain=str(F(sum(gains), 64 * len(rows))),
            largest_change=max(rows, key=lambda x: abs(x['gain64'])))
    return dict(counts=counts, order_key=ORDERS, cases=out)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    result = dict(transfer_cases=len(TEST), fits=[learn(d) for d in (8, 80)],
                  controls=dict(teacher=report([teacher(t) for t in TEST]),
                                full=report([candidate(t, 8, 8) for t in TEST]),
                                likelihood=report([candidate(t, 8, 0) for t in TEST]),
                                cost=report([rank(t, lambda q, c: -c) for t in TEST])),
                  intervention=intervention())
    print(json.dumps(result, sort_keys=True, separators=(',', ':')))

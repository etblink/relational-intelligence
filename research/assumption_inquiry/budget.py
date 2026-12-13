"""Compare the value of a check for one world and for all indistinguishable worlds."""
from collections import Counter
from functools import lru_cache
from itertools import product
from audit import cases, check, diagnose, reason, write
from inquire import scores

SUBSETS = sorted(range(256), key=int.bit_count)


@lru_cache(None)
def hit(differences):
    # A zero difference means full observational equivalence.
    return next((s for s in SUBSETS if all(s & d for d in differences)), None)


def certificates(group):
    contrary = [{w.replies for w in group if w.answer != a} for a in (0, 1)]
    files = [frozenset(w.replies ^ z for z in contrary[w.answer]) for w in group]
    each = [hit(row) for row in files]
    needed = frozenset().union(*(r for r in files if 0 not in r))
    return each, hit(needed)


def show(tree):
    if tree is None:
        return "."
    q, lo, hi = tree
    return f"{q}({show(lo)},{show(hi)})"


def inspect(group, x):
    n = len(group)
    each, fixed = certificates(group)
    full = (1 << n)-1
    two = sum(1 << j for j, t in enumerate(each) if t is not None and t.bit_count() <= 2)
    possible = sum(1 << j for j, t in enumerate(each) if t is not None)
    pos = sum(w.answer << j for j, w in enumerate(group))
    wrong = 0 if x == "?" else pos if not x else full ^ pos
    tests = [sum((w.replies >> j & 1) << i for i, w in enumerate(group)) for j in range(8)]

    def done(m):
        return m & pos in (0, m)

    def splits(m):
        for q, t in enumerate(tests):
            if m & t not in (0, m):
                yield q, m & ~t, m & t

    def replay(m, tree):
        if tree is None:
            return (m if done(m) else 0), 0
        q, l, r = tree
        a, b = replay(m & ~tests[q], l)
        c, d = replay(m & tests[q], r)
        return a | c, m.bit_count()+b+d

    @lru_cache(None)
    def depth(m):
        if not m & possible or done(m):
            return 0, None
        options = []
        for q, a, b in splits(m):
            u, l = depth(a)
            v, r = depth(b)
            options.append((1+max(u, v), (q, l, r)))
        return min(options, key=lambda pair: pair[0])

    k, policy = depth(full)
    depth.cache_clear()
    check(replay(full, policy)[0] == possible and k <= fixed.bit_count(), "depth")

    # Enumerate nonredundant two-step policies. Include stopping early.
    def step(m):
        if done(m):
            yield m, 0, None
            return
        yield 0, 0, None
        for q, a, b in splits(m):
            v = (a if done(a) else 0) | (b if done(b) else 0)
            if v:
                yield v, m.bit_count(), (q, None, None)
    policies = [(full if done(full) else 0, 0, None)]
    if not done(full):
        for q, a, b in splits(full):
            for (u, ca, l), (v, cb, r) in product(step(a), step(b)):
                policies.append((u | v, n+ca+cb, (q, l, r)))
    plans = scores(group)
    solved, cost, tree = plans["adaptive"]
    chosen, used = replay(full, tree)
    check((chosen.bit_count(), used) == (solved, cost), "policy")
    check(max((m.bit_count(), -c) for m, c, _ in policies) == (solved, -cost), "frontier")
    all_two = on_tie = at_best = 0
    for m, c, _ in policies:
        all_two |= m
        if m.bit_count() == solved:
            at_best |= m
            if c == cost:
                on_tie |= m
    check(all_two == two, "world versus tree")
    priority = max(policies, key=lambda t: ((t[0] & wrong).bit_count(), t[0].bit_count(), -t[1]))
    counts = {}
    buckets = {"collision": full ^ possible, "longer": possible ^ two,
               "sacrifice": two ^ at_best, "extra_cost": at_best ^ on_tie,
               "order_tie": on_tie ^ chosen, "settled": chosen}
    for name, m in buckets.items():
        counts[name] = m.bit_count(), (m & wrong).bit_count()
    extra = (n, possible.bit_count(), two.bit_count(), solved, (chosen & wrong).bit_count(),
             priority[0].bit_count(), (priority[0] & wrong).bit_count(), cost, priority[1])
    example = None
    if two != chosen:
        candidates = two ^ chosen
        i = (candidates & -candidates).bit_length()-1
        other = max((t for t in policies if t[0] >> i & 1), key=lambda t: (t[0].bit_count(), -t[1]))
        example = (i, show(tree), show(other[2]), other[0].bit_count(), other[1])
    return each, k, fixed, policy, counts, extra, example


def run():
    distribution, failures, sizes, totals = Counter(), Counter(), Counter(), Counter()
    trades, extremes = [], {}
    for key, group in cases():
        x, alternatives = diagnose(group)
        kind = "open" if x == "?" else "dependent" if alternatives else "forced"
        each, k, fixed, policy, counts, extra, example = inspect(group, x)
        distribution[kind, k, fixed.bit_count()] += 1
        for cert in each:
            sizes[kind, -1 if cert is None else cert.bit_count()] += 1
        for bucket, (n, bad) in counts.items():
            failures[kind, bucket, 0] += n
            failures[kind, bucket, 1] += bad
        for i, v in enumerate(extra):
            totals[kind, i] += v
        if example:
            i, tree, alt, score, cost = example
            w = group[i]
            trades.append((*key[:3], kind, *extra, w.author, w.source, w.answer, tree, alt, score, cost))
        extremes.setdefault((kind, k, fixed.bit_count()), (*key[:3], fixed, show(policy)))
    write("depth.csv", "kind adaptive fixed histories layout author_bits source_bits subset tree",
          ((*key, n, *extremes[key]) for key, n in sorted(distribution.items())))
    write("certificates.csv", "kind length worlds", ((*p, n) for p, n in sorted(sizes.items())))
    write("misses.csv", "kind result worlds initial_errors",
          ((k, b, failures[k, b, 0], failures[k, b, 1]) for k, b in sorted({p[:2] for p in failures})))
    fields = "worlds full attainable settled corrections priority_settled priority_corrections checks priority_checks"
    write("priorities.csv", "kind "+fields, ((k, *(totals[k, i] for i in range(9)))
                                                for k in ("forced", "dependent", "open")))
    write("tradeoffs.csv", "layout author_bits source_bits kind "+fields+
          " author source truth selected alternative alt_settled alt_checks", trades)
    print("histories with unavoidable tradeoffs", len(trades))
    print("maximum depth, fixed", max(k for r, k, f in distribution), max(f for r, k, f in distribution))
    print("cases by certificate length", sorted(sizes.items()))
    print(fields)
    print(*(sum(totals[k, i] for k in ("forced", "dependent", "open")) for i in range(9)))

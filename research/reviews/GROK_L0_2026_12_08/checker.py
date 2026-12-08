#!/usr/bin/env python3
"""Referee checker from the 2026-12-08 L0 external review.

Not an RI laboratory implementation. Not oracle A, baseline B, or candidate C.
Does not read the relational-intelligence repository and does not claim GREEN.

Scope actually checked:
- LAB-0 analytic schedule counts
- Boolean AND/OR identities on {0,1}
- least closure by iteration, by intersection of closed supersets, and by a
  binary-tree ReLU circuit, plus earliest-rank agreement
- domain: all rule-shape subsets for n<=2; n=3 subsets of size <=2 (the
  published LAB-0 slice) and, extra, all size-3 subsets
- no parallel duplicate shapes in that enumeration
- hand examples: empty-premise chain, n-ary AND preactivation, later-enabled
  witness, same-round witness exclusion, sample monotonicity, withdrawal,
  F5 baseline non-identification, domain saturation
"""
import itertools
import math
import random
from math import comb


def shapes(n):
    return n * (1 << n)


def AND(x, y):
    return max(0.0, x + y - 1.0)


def OR(x, y):
    return x + y - max(0.0, x + y - 1.0)


def fold_and(vals):
    if not vals:
        return 1.0
    acc = float(vals[0])
    for v in vals[1:]:
        acc = AND(acc, float(v))
    return acc


def fold_or(vals):
    if not vals:
        return 0.0
    acc = float(vals[0])
    for v in vals[1:]:
        acc = OR(acc, float(v))
    return acc


def closure_iter(n, rules, seed):
    S = set(seed)
    seen = [set(S)]
    for _ in range(n):
        add = {v for (U, v) in rules if U <= S}
        S = S | add
        seen.append(set(S))
    return S, seen


def closure_intersect(n, rules, seed):
    acc = None
    for mask in range(1 << n):
        Q = {i for i in range(n) if mask & (1 << i)}
        if not seed <= Q:
            continue
        if all((not (U <= Q)) or (v in Q) for (U, v) in rules):
            acc = Q if acc is None else (acc & Q)
    return acc


def relu_circuit(n, rules, seed):
    x = [1.0 if i in seed else 0.0 for i in range(n)]
    layers = [list(x)]
    for _ in range(n):
        fires = []
        for (U, v) in rules:
            fires.append((v, fold_and([x[u] for u in U])))
        nxt = []
        for v in range(n):
            incoming = [a for (t, a) in fires if t == v]
            nxt.append(fold_or([x[v]] + incoming))
        x = nxt
        layers.append(list(x))
    return x, layers


def all_shapes(n):
    shapes_ = []
    for mask in range(1 << n):
        U = frozenset(i for i in range(n) if mask & (1 << i))
        for v in range(n):
            shapes_.append((U, v))
    return shapes_


mism = []
rank_mism = []


def check_domain(n, rule_subsets):
    count = 0
    for rs_idx in rule_subsets:
        if n == 0:
            rules = []
        else:
            rules = rs_idx
        for smask in range(1 << n):
            seed = {i for i in range(n) if smask & (1 << i)}
            it, layers_s = closure_iter(n, rules, seed)
            inter = closure_intersect(n, rules, seed)
            out, layers = relu_circuit(n, rules, seed)
            count += 1
            got = {i for i, b in enumerate(out) if b == 1.0}
            if any(b not in (0.0, 1.0) for b in out) or it != inter or got != it:
                mism.append((n, rules, seed, it, inter, out))
                return count
            rank = {}
            for i in range(n):
                ks = [k for k, L in enumerate(layers) if L[i] == 1.0]
                if ks:
                    rank[i] = ks[0]
            S = set()
            sets = []
            S0 = set(seed)
            S = set(S0)
            sets.append(set(S))
            for _ in range(n):
                S = S | {v for (U, v) in rules if U <= S}
                sets.append(set(S))
            for i in range(n):
                ks = [k for k, Sset in enumerate(sets) if i in Sset]
                exp = ks[0] if ks else None
                got_r = rank.get(i)
                if exp != got_r:
                    rank_mism.append((n, rules, seed, i, exp, got_r))
                    return count
    return count


def main():
    rows = []
    total_rulesets = 0
    total_cases = 0
    perm_cases = 0
    for n in range(0, 4):
        sh = shapes(n)
        if n < 3:
            rulesets = 1 << sh
        else:
            rulesets = sum(comb(sh, k) for k in range(0, 3))
        seeds = 1 << n
        cases = rulesets * seeds
        pc = cases * math.factorial(n)
        rows.append((n, sh, rulesets, seeds, cases, pc))
        total_rulesets += rulesets
        total_cases += cases
        perm_cases += pc
    print("rows", rows)
    print("total rulesets", total_rulesets, "cases", total_cases, "perm", perm_cases, "crossed", perm_cases * 4)
    print("binom24,2", comb(24, 2), "n3 rulesets", 1 + 24 + comb(24, 2))

    print("AND", {(a, b): AND(a, b) for a in (0.0, 1.0) for b in (0.0, 1.0)})
    print("OR", {(a, b): OR(a, b) for a in (0.0, 1.0) for b in (0.0, 1.0)})

    total_checked = 0
    for n in range(0, 3):
        shapes_n = all_shapes(n)
        subsets = []
        m = len(shapes_n)
        for rmask in range(1 << m):
            rules = [shapes_n[j] for j in range(m) if rmask & (1 << j)]
            subsets.append(rules)
        c = check_domain(n, subsets)
        total_checked += c
        print(f"n={n} checked {c} mismatches {len(mism)} rank {len(rank_mism)}")

    n = 3
    shapes3 = all_shapes(n)
    assert len(shapes3) == 24
    subsets = [[]]
    for sh in shapes3:
        subsets.append([sh])
    for a, b in itertools.combinations(range(24), 2):
        subsets.append([shapes3[a], shapes3[b]])
    assert len(subsets) == 301
    c = check_domain(n, subsets)
    total_checked += c
    print(f"n=3 size<=2 checked {c} total {total_checked} mism {len(mism)} rank {len(rank_mism)}")

    subsets3 = []
    for comb_idx in itertools.combinations(range(24), 3):
        subsets3.append([shapes3[i] for i in comb_idx])
    c = check_domain(3, subsets3)
    print(f"n=3 size=3 checked {c} mism {len(mism)} rank {len(rank_mism)}")

    rules = [(frozenset(), 0), (frozenset([0]), 1), (frozenset([1]), 2), (frozenset([2]), 3)]
    seed = set()
    it, _ = closure_iter(4, rules, seed)
    out, _ = relu_circuit(4, rules, seed)
    print("empty chain", it, out)

    def nary_and_sum(vals):
        if not vals:
            return 1.0
        k = len(vals)
        s = sum(vals) - (k - 1)
        return s, max(0.0, s)

    print("nary intermediates", nary_and_sum([0, 0, 0]), nary_and_sum([1, 1, 0]), nary_and_sum([0] * 5))
    print("ok")

    rules = [(frozenset([0]), 1), (frozenset([0]), 2), (frozenset([2]), 1)]
    S = set([0])
    layers = [set(S)]
    for k in range(3):
        S = S | {v for (U, v) in rules if U <= S}
        layers.append(set(S))
    rank = {i: min(k for k, L in enumerate(layers) if i in L) for i in range(3)}
    print("layers", layers, "rank", rank)
    C = layers[-1]

    def W(v):
        return [e for e, (U, t) in enumerate(rules) if t == v and U <= C and all(rank[u] < rank[v] for u in U)]

    print("W", {v: W(v) for v in range(3) if v not in {0}})

    rules = [(frozenset([0]), 1), (frozenset([0]), 2), (frozenset([0]), 3), (frozenset([1, 2]), 3)]
    S = set([0])
    layers = [set(S)]
    for k in range(4):
        S = S | {v for (U, v) in rules if U <= S}
        layers.append(set(S))
    rank = {i: min(k for k, L in enumerate(layers) if i in L) for i in range(4)}
    C = layers[-1]
    print("same-round layers", layers, "rank", rank)

    def W2(rules, rank, C, v, n=4):
        return [(U, t) for (U, t) in rules if t == v and U <= C and all(rank[u] < rank[v] for u in U)]

    print("W(d=3)", W2(rules, rank, C, 3))

    random.seed(0)
    fails = 0
    for _ in range(200):
        m = len(shapes3)
        A = set(random.randrange(m) for _ in range(random.randint(0, 4)))
        B = set(A)
        B |= set(random.randrange(m) for _ in range(random.randint(0, 3)))
        sa = set(random.randrange(3) for _ in range(random.randint(0, 3)))
        sb = set(sa) | set(random.randrange(3) for _ in range(random.randint(0, 2)))
        Ca, _ = closure_iter(3, [shapes3[i] for i in A], sa)
        Cb, _ = closure_iter(3, [shapes3[i] for i in B], sb)
        if not Ca <= Cb:
            fails += 1
    print("monotone fails", fails)

    rules = [(frozenset([0]), 1)]
    Cfull, _ = closure_iter(2, rules, {0})
    Cempty, _ = closure_iter(2, rules, set())
    print("withdrawal shrinks", Cfull, Cempty)

    def h1(x, c):
        return x & c

    def h2(x, c):
        return x

    base1 = tuple(h1(x, 1) for x in (0, 1))
    base2 = tuple(h2(x, 1) for x in (0, 1))
    print("baselines", base1, base2, "switch", h1(1, 0), h2(1, 0))

    B = [(0, 0), (0, 1), (1, 0), (1, 1)]

    def w(b):
        return b[0]

    D = [b for b in B if b[1] == 1]
    from collections import defaultdict
    cls = defaultdict(list)
    for b in B:
        cls[w(b)].append(b)
    print("classes", dict(cls), "D", D)
    print("saturated?", all(all(c in D for c in cls[w(b)]) for b in D))


if __name__ == "__main__":
    main()

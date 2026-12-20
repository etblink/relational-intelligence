"""RI-WD-14. Direct finite-world calculation. Standard library, Python 3.9+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import json

if not __debug__:
    raise SystemExit('Enable assertions')

COORDS = (0, 1, 2)
WORLDS = tuple(product((0, 1), repeat=3))
RULES = tuple(product((0, 1), repeat=8))[1:-1]
# -1 means that the input has not been read.
PARTIAL = tuple(product((-1, 0, 1), repeat=3))
ROOT = PARTIAL[0]
SUBSETS = tuple(s for n in range(4) for s in combinations(COORDS, n))
ROWS = {p: tuple(i for i, w in enumerate(WORLDS)
                if all(x == -1 or x == y for x, y in zip(p, w))) for p in PARTIAL}
GROUPS = {s: tuple(p for p in PARTIAL if tuple(i for i in COORDS if p[i] != -1) == s)
          for s in SUBSETS}


def update(p, i, b):
    assert p[i] == -1
    return p[:i] + (b,) + p[i+1:]


def posterior(f):
    return {p: Fraction(sum(f[j] for j in rows), len(rows)) for p, rows in ROWS.items()}


def offered(prob, p, strict):
    assert 0 < prob[p] < 1
    result = []
    for i in COORDS:
        if p[i] != -1:
            continue
        values = [prob[update(p, i, b)] for b in (0, 1)]
        if all(v == prob[p] if strict else 0 < v < 1 for v in values):
            result.append(i)
    return tuple(result)


def tree(prob, p, strict):
    return tuple((i,) + tuple(tree(prob, update(p, i, b), strict) for b in (0, 1))
                 for i in offered(prob, p, strict))


def profiles(f):
    prob = posterior(f)
    fixed = {p: prob[p] in (0, 1) for p in PARTIAL}
    raw = tuple(Fraction(len(ROWS[p]), len(WORLDS)) for p in PARTIAL)
    single = tuple(prob[p] for p in PARTIAL if p.count(-1) >= 2)
    risk = tuple(sum((raw[i] for i, p in enumerate(PARTIAL) if p in GROUPS[s] and fixed[p]),
                     Fraction(0)) for s in SUBSETS)
    return dict(raw_law=raw, prior_and_singles=single, fixed_menu_risk=risk,
                combined_forecasts=(raw, single, risk),
                all_statuses=tuple(fixed.values()), open_actions=tree(prob, ROOT, False),
                unchanged_odds_actions=tree(prob, ROOT, True), joint_law=tuple(prob.values()))


def affine(f):
    return all(f[x] ^ f[y] ^ f[0] == f[x ^ y] for x in range(8) for y in range(8))


def summary(rules, info):
    counts = {name: len({info[r][name] for r in rules}) for name in info[rules[0]]}
    assert counts['raw_law'] == 1 and counts['joint_law'] == len(rules)
    assert counts['all_statuses'] * 2 == len(rules)
    families = Counter(info[r]['combined_forecasts'] for r in rules)
    keys = ('all_statuses', 'open_actions', 'unchanged_odds_actions')
    # Count pairs that collide on the combined forecast but diverge for this task.
    pairs = [(f, g) for f, g in combinations(rules, 2)
             if info[f]['combined_forecasts'] == info[g]['combined_forecasts']]
    return dict(rules=len(rules), classes=counts,
                combined_group_sizes=dict(sorted(Counter(families.values()).items())),
                matching_pairs=len(pairs),
                matching_pairs_split={k: sum(info[f][k] != info[g][k] for f, g in pairs)
                                      for k in keys})


def selector_checks(info):
    checked = 0
    for b, c, d in permutations(COORDS):
        for flip in (0, 1):
            f = tuple(w[(c, d)[w[b]]] ^ flip for w in WORLDS)
            g = tuple(w[(d, c)[w[b]]] ^ flip for w in WORLDS)
            assert info[f]['combined_forecasts'] == info[g]['combined_forecasts']
            assert info[f]['all_statuses'] != info[g]['all_statuses']
            assert info[f]['joint_law'] != info[g]['joint_law']
            prob = [posterior(rule) for rule in (f, g)]
            for strict in (False, True):
                assert all(b in offered(p, ROOT, strict) for p in prob)
                for bit in (0, 1):
                    prefix = update(ROOT, b, bit)
                    actions = [offered(p, prefix, strict) for p in prob]
                    assert actions == [((d,c)[bit],), ((c,d)[bit],)]
                    assert not set(actions[0]).intersection(actions[1])
                    for p, (action,) in zip(prob, actions):
                        for answer in (0, 1):
                            assert p[update(prefix, action, answer)] == Fraction(1, 2)
                            assert p[update(prefix, c+d-action, answer)] in (0, 1)
                            checked += 1
                for fixed in (c, d):
                    ix = SUBSETS.index(tuple(sorted((b, fixed))))
                    assert info[f]['fixed_menu_risk'][ix] == info[g]['fixed_menu_risk'][ix] == Fraction(1,2)
    return checked


def main():
    info = {f: profiles(f) for f in RULES}
    balanced = [f for f in RULES if sum(f) == 4]
    linear = [f for f in RULES if affine(f)]
    assert (len(RULES), len(balanced), len(linear)) == (254, 70, 14)
    groups = dict(all=RULES, balanced=balanced, affine=linear)
    example = tuple(w[1+w[0]] for w in WORLDS)
    return dict(groups={k: summary(v, info) for k,v in groups.items()},
                selector_checks=selector_checks(info),
                subset_order=[''.join('BCD'[i] for i in s) or 'none' for s in SUBSETS],
                selector_fixed_risk=list(map(str, info[example]['fixed_menu_risk'])))


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))

"""Compare the two implementations per rule, then compare all pair partitions."""
from itertools import combinations

import study as direct
import verify as mask


def flatten(tree, path=()):
    reached = set()
    for i, left, right in tree:
        for b, child in enumerate((left, right)):
            extended = path + ((i, b),)
            reached.add(extended)
            reached.update(flatten(child, extended))
    return frozenset(reached)


def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    both = {}
    for rule in direct.RULES:
        f = sum(value << k for k, value in enumerate(rule))
        d = direct.profiles(rule)
        m = mask.fields(f)
        post = direct.posterior(rule)
        risk = tuple(8*x for x in d['fixed_menu_risk'])
        single = (8*post[direct.ROOT],) + tuple(4*post[direct.update(direct.ROOT,i,1)] for i in range(3))
        assert (single,risk) == m['basic']
        flags = tuple(post[p] in (0,1) for s in direct.SUBSETS for p in direct.GROUPS[s])
        assert flags == m['diagnostic']
        ops = tuple(flatten(d[key]) for key in ('open_actions','unchanged_odds_actions'))
        assert ops == m['ops']
        both[f] = (d['combined_forecasts'],ops,flags,m)
    pairs = 0
    for a,b in combinations(both.values(),2):
        assert (a[0]==b[0]) == (a[3]['basic']==b[3]['basic'])
        assert (a[2]==b[2]) == (a[3]['edge']==b[3]['edge'])
        if a[0]==b[0] and a[3]['bits']==b[3]['bits']:
            assert a[1]==b[1]
        pairs += 1
    assert len({(x[0],x[1]) for x in both.values()}) == 232
    print('PASS',len(both),'rules,',pairs,'pairs, 232 joint forecast and policy classes')


if __name__ == '__main__':
    main()

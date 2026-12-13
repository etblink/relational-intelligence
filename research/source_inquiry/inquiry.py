"""Exact two-question policies. A world supplies a yes/no callback only."""
from collections import Counter
from itertools import combinations
from families import check, domain, first, write


def cell(problem, subset):
    one, old, other = problem
    n = subset.bit_count()
    if not n:
        return 0, 0
    return (0 if subset & one else n, 0 if subset & old and subset & other else n)


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def choose(candidates, goal):
    # Maximize the primary score, then the other, then prefer smaller IDs.
    return min(candidates, key=lambda x: (-x[1][goal], -x[1][1-goal], x[0]))


def design(problem, yes):
    _, old, other = problem
    seen = old | other
    q = range(len(yes))
    halves = [(seen & ~y, seen & y) for y in yes]
    single = [((i,), plus(cell(problem, a), cell(problem, b))) for i, (a, b) in enumerate(halves)]
    branches = {}
    fixed = []
    for i, j in combinations(q, 2):
        aa, ab = halves[i]
        ba, bb = halves[j]
        ll, lr = cell(problem, aa & ba), cell(problem, aa & bb)
        rl, rr = cell(problem, ab & ba), cell(problem, ab & bb)
        branches[i, j] = (plus(ll, lr), plus(rl, rr))
        branches[j, i] = (plus(ll, rl), plus(lr, rr))
        fixed.append(((i, j, j), plus(*branches[i, j])))
    out = {"order": fixed[0]}
    for goal, label in enumerate(("challenge", "decide")):
        adaptive = []
        for i in q:
            children = [choose([(j, branches[i, j][b]) for j in q if j != i], goal) for b in range(2)]
            (left, l), (right, r) = children
            adaptive.append(((i, left, right), plus(l, r)))
        out[label+"_1"] = choose(single, goal)
        out[label+"_fixed"] = choose(fixed, goal)
        out[label+"_adaptive"] = choose(adaptive, goal)
    return out


def leaves(problem, yes, policy):
    one, old, other = problem
    seen = old | other
    for b in (0, 1):
        m = seen & (yes[policy[0]] if b else ~yes[policy[0]])
        for r in ((0, 1) if len(policy) == 3 else (None,)):
            checkset = m
            if r is not None:
                y = yes[policy[1+b]]
                checkset = m & (y if r else ~y)
            if checkset:
                state = "fits" if one & checkset else "refuted"
                decision = ("open" if checkset & old and checkset & other else
                            "keep" if checkset & old else "reverse")
                yield (b, r), checkset, state, decision


def observe(policy, ask):
    b = int(ask(policy[0]))
    return b, int(ask(policy[1+b])) if len(policy) == 3 else None


def run():
    _, _, yes, cases, examples = domain()
    totals, disputes, benefits = Counter(), Counter(), Counter()
    witnesses = {}
    for problem, n in cases.items():
        strategies = design(problem, yes)
        h, o, r = problem
        for kind in ("1", "fixed", "adaptive"):
            refute = strategies["challenge_"+kind][1]
            decide = strategies["decide_"+kind][1]
            check(refute[0] >= decide[0] and decide[1] >= refute[1], "ranking")
            if refute != decide:
                check(refute[0] > decide[0] and decide[1] > refute[1], "tie rule")
                disputes[kind] += n
        for goal, label in enumerate(("challenge", "decide")):
            gain = strategies[label+"_adaptive"][1][goal] - strategies[label+"_fixed"][1][goal]
            check(gain >= 0, "adaptive loss")
            if gain:
                benefits[label] += n
        for name, (policy, score) in strategies.items():
            trace = list(leaves(problem, yes, policy))
            covered, refuted, resolved = 0, 0, 0
            for reply, m, status, decision in trace:
                check(not m & covered, "double count")
                covered |= m
                check(observe(policy, lambda j: first(m) >> j & 1) == reply, "route")
                check(status != "refuted" or not m & h, "false refutation")
                check(decision != "keep" or not m & r, "wrong retention")
                check(decision != "reverse" or not m & o, "wrong reversal")
                refuted += m.bit_count()*(status == "refuted")
                resolved += m.bit_count()*(decision != "open")
                totals[name, status+"_"+decision] += n*m.bit_count()
            check(covered == o | r and score == (refuted, resolved), "tree coverage")
            if name != "decide_adaptive":
                continue
            outcomes = {(s, a) for _, _, s, a in trace}
            if ("refuted", "reverse") in outcomes:
                rank = (len(outcomes), ("refuted", "keep") in outcomes, policy[1] != policy[2],
                        strategies["challenge_1"][1] != strategies["decide_1"][1],
                        score[1] - strategies["decide_fixed"][1][1])
                if "rank" not in witnesses or rank > witnesses["rank"]:
                    witnesses.update(rank=rank, example=examples[problem], policies=strategies,
                                     trace=[(q, m.bit_count(), s, a, first(m)) for q, m, s, a in trace])
    cols = ("fits_keep", "fits_open", "refuted_keep", "refuted_reverse", "refuted_open")
    check(not any(k[1] == "fits_reverse" and v for k, v in totals.items()), "reversal without refutation")
    write("scores.csv", "method refuted decided "+" ".join(cols),
          ((k, sum(totals[k, a] for a in cols[2:]), sum(totals[k, a] for a in (cols[0], *cols[2:4])),
            *(totals[k, a] for a in cols)) for k in strategies))
    print("no common optimum", sorted(disputes.items()))
    print("strict gain from adapting", sorted(benefits.items()))
    print("example", witnesses)

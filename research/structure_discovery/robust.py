"""Nine replies, two possible priority orders, and a common scoring population."""
import csv
from functools import cache, lru_cache
from itertools import combinations, product
from study import axes, bit, CELLS, FIRST, check, generate_reference


def transpose(w):
    return sum(bit(w, 4*r+c) << (4*c+r) for r in range(4) for c in range(4))


# Directly assemble tables by choosing up to two distinct row patterns.
rows = {sum(pair[k] << (4*i) for i, k in enumerate(picks))
        for pair in combinations(range(16), 2) for picks in product((0, 1), repeat=4)}
wide = sorted(rows | {transpose(w) for w in rows})
narrow, _ = generate_reference()
check(set(wide) == {w for w in range(65536) if min(len(set(v)) for v in axes(w)) <= 2},
      "wider family mismatch")
check(rows & {transpose(w) for w in rows} == set(narrow), "original family mismatch")


def bits(test):
    return sum(1 << i for i, w in enumerate(wide) if test(w))


ALL = (1 << len(wide)) - 1
ORIGINAL = bits(lambda w: w in narrow)
ASK = [bits(lambda w: bit(w, q)) for q in range(16)]
LABELS = {(w & 1, g) for w, g in narrow.items()}
GROUP = {label: bits(lambda w: w in narrow and (w & 1, narrow[w]) == label)
         for label in LABELS}
BY_INDEX = [GROUP[w & 1, narrow[w]] if w in narrow else 0 for w in wide]
J_MAX = bits(lambda w: w in narrow and (w ^ 1) not in narrow)
wide_set = set(wide)
R_MAX = bits(lambda w: w in narrow and (w ^ 1) not in wide_set)
BASE = len(narrow) + 1


def leaf(live, original):
    size = original.bit_count()
    group = BY_INDEX[(original & -original).bit_length() - 1]
    joint = size if original & group == original else 0
    robust = size if (live & ASK[0]) in (0, live) else 0
    return BASE*joint + robust, BASE*robust + joint


def evaluate(live, left):
    original = live & ORIGINAL
    if not original:
        return 0, 0, None, None
    a, b = leaf(live, original)
    if left == 0:
        return a, b, None, None
    lookup = upper_cache if left >= 3 else lower_cache
    return lookup(live, left, a, b)


def explore(live, left, a, b):
    # Answers obtained even with all fifteen visible entries are upper bounds.
    ceiling = BASE*(live & J_MAX).bit_count() + (live & R_MAX).bit_count()
    first = second = None
    # Immediately after 11, swapping reviewers 2/3, swapping topics 2/3
    # and transposing the panel preserve both objectives. Use one question
    # per orbit (01, 02, 12, 22) at that step only.
    for q in ((1, 2, 6, 10) if left == 8 else CELLS):
        if a == ceiling and b == BASE*(live & R_MAX).bit_count() + (live & J_MAX).bit_count():
            break
        yes = live & ASK[q]
        if not yes or yes == live:
            continue
        ap, bp, _, _ = evaluate(yes, left - 1)
        an, bn, _, _ = evaluate(live ^ yes, left - 1)
        if ap + an > a:
            a, first = ap + an, q
        if bp + bn > b:
            b, second = bp + bn, q
    return a, b, first, second


upper_cache = cache(explore)
lower_cache = lru_cache(maxsize=80000)(explore)


def record(which, writer):
    covered = set()
    score = [0, 0]

    def visit(live, trace):
        # Complementing every answer preserves membership and permutes
        # the joint labels. Use the complementary question tree after 11A.
        mask = sum(1 << i for i, _ in trace)
        observed = sum(v << i for i, v in trace)
        state = live
        if trace and trace[0][1]:
            state = bits(lambda w: w & mask == (observed ^ mask))
        q = FIRST if not trace else evaluate(state, 9 - len(trace))[2 + which]
        if q is not None:
            check(q in CELLS and len(trace) < 9 and q not in dict(trace), trace)
            yes = live & ASK[q]
            check(yes and yes != live, trace)
            visit(live ^ yes, trace + [(q, 0)])
            visit(yes, trace + [(q, 1)])
            return

        # Check every public path with direct filtering over the expanded panel.
        actual = [w for w in wide if w & mask == observed]
        check(actual and covered.isdisjoint(actual), trace)
        covered.update(actual)
        check(live == bits(lambda w: w & mask == observed), trace)
        scored = [w for w in actual if w in narrow]
        joint = len({(w & 1, narrow[w]) for w in scored}) == 1
        robust = len({w & 1 for w in actual}) == 1
        score[0] += int(joint) * len(scored)
        score[1] += int(robust) * len(scored)
        history = " ".join(f"{i//4}{i%4}{'SA'[v]}" for i, v in trace)
        writer.writerow((("joint", "robust")[which], history, len(scored), len(actual),
                         int(joint), int(robust)))

    visit(ALL, [])
    check(covered == wide_set, len(covered))
    return tuple(score)


def run():
    with open("priorities.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("priority", "replies", "scored_tables", "compatible_tables",
                         "narrow_joint_known", "wider_target_known"))
        side = evaluate(ALL ^ ASK[FIRST], 8)
        for i in (0, 1):
            expected = divmod(2*side[i], BASE)
            if i == 1:
                expected = expected[::-1]
            actual = record(i, writer)
            check(expected == actual, (expected, actual))
            check(i != 0 or actual[0] == 448, "previous maximum")
            print(("joint", "robust")[i], "first: narrow joint, robust decision", actual)


if __name__ == "__main__":
    run()

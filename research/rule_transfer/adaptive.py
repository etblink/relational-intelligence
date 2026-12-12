"""Deterministic minimax search and policy replay for ADAPTIVE_PLAN.md."""
import csv
from collections import Counter
from functools import cache, lru_cache
from itertools import product

# A table index specifies four row bits (first fixed at 0) and four column bits.
# The integer live set has one bit per latent table. Cell indices use base 4.
SOURCE = 5
QUESTIONS = tuple(range(1, 16))
ALL = (1 << 128) - 1
STOP, FAIL = -1, -2


def rule(w, cell):
    r, c = divmod(cell, 4)
    reviewer = 0 if r == 0 else (w >> (r - 1)) & 1
    topic = (w >> (3 + c)) & 1
    return reviewer ^ topic


YES = tuple(sum(1 << w for w in range(128) if rule(w, q)) for q in range(16))


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def resolved(live):
    return (live & YES[0]) in (0, live) and (live & YES[SOURCE]) in (0, live)


def update(good, spent, q, reply):
    agree = YES[q] if reply else ALL ^ YES[q]
    return good & agree, (spent & agree) | (good & ~agree)


@cache
def zero_history(mask):
    if not mask:
        return ALL, 0
    q = mask.bit_length() - 1
    return update(*zero_history(mask ^ (1 << q)), q, 0)


@lru_cache(maxsize=80000)
def truthful(mask, live, left):
    """All remaining compatible worlds have already spent their error."""
    if resolved(live):
        return STOP
    if not left:
        return FAIL
    for q in QUESTIONS:
        if mask & (1 << q):
            continue
        yes = live & YES[q]
        if yes == 0 or yes == live:
            continue  # a forced, truthful response cannot improve the budget
        nxt = mask | (1 << q)
        if (truthful(nxt, yes, left - 1) != FAIL and
                truthful(nxt, live ^ yes, left - 1) != FAIL):
            return q
    return FAIL


@cache
def fitting(mask, left):
    """XOR by a fitting table normalizes a consistent transcript to zero."""
    good, spent = zero_history(mask)
    if resolved(good | spent):
        return STOP
    if not left:
        return FAIL
    for q in QUESTIONS:
        if mask & (1 << q):
            continue
        nxt = mask | (1 << q)
        if fitting(nxt, left - 1) == FAIL:  # zero reply is always feasible
            continue
        # If a table fits a 1 as well, both branches are translates.
        if good & YES[q]:
            return q
        # A 1 forces an error somewhere in the extended prefix.
        _, remaining = update(good, spent, q, 1)
        if truthful(nxt, remaining, left - 1) != FAIL:
            return q
    return FAIL


def synthesized(ask, budget):
    mask = 1 << SOURCE
    good, spent = update(ALL, 0, SOURCE, ask(SOURCE))
    while not resolved(good | spent):
        left = budget - mask.bit_count()
        check(left > 0, "budget exhausted")
        q = fitting(mask, left) if good else truthful(mask, spent, left)
        check(q in QUESTIONS, (mask, q))
        good, spent = update(good, spent, q, ask(q))
        mask |= 1 << q
        check(good | spent, "incompatible transcript")
    return int(bool((good | spent) & YES[SOURCE])), int(bool((good | spent) & YES[0]))


def hand(ask, budget):
    order = ("11", "01", "02", "12", "10", "20", "21")
    s, a, b, c, d, e, f = [ask(int(i, 4)) for i in order]
    first = s ^ a ^ b ^ c
    second = s ^ d ^ e ^ f
    if first and second:
        s ^= 1
    elif first:
        a = ask(3) ^ ask(7) ^ s     # 03 and 13
    elif second:
        d = ask(12) ^ ask(13) ^ s   # 30 and 31
    return s, a ^ s ^ d


def replay(policy, budget, writer):
    """Construct truth separately from the first row and column of the table."""
    seen, next_move = {}, {}
    depths = Counter()
    for boundary in product((0, 1), repeat=7):
        row = boundary[:4]
        col = (row[0], *boundary[4:])
        table = [row[j] ^ col[i] ^ row[0] for i in range(4) for j in range(4)]
        for fault in (None, *QUESTIONS):
            trace = []

            def ask(q):
                check(q in QUESTIONS and q not in dict(trace), (trace, q))
                check(trace or q == SOURCE, q)
                check(next_move.setdefault(tuple(trace), q) == q, trace)
                response = table[q] ^ int(q == fault)
                trace.append((q, response))
                return response

            prediction = policy(ask, budget)
            check(prediction == (table[SOURCE], table[0]), (trace, prediction, boundary, fault))
            check(len(trace) <= budget, trace)
            check(next_move.setdefault(tuple(trace), STOP) == STOP, trace)
            check(seen.setdefault(tuple(trace), prediction) == prediction, trace)
            depths[len(trace)] += 1
    for path, (s, t) in sorted(seen.items()):
        observations = " ".join(f"{q//4}{q%4}{'SA'[v]}" for q, v in path)
        writer.writerow([policy.__name__, observations, "SA"[s], "SA"[t]])
    check(sum(depths.values()) == 2048, depths)
    print(policy.__name__, "distinct_leaves", len(seen), "world_fault_counts_by_depth",
          dict(sorted(depths.items())))
    return max(depths)


def run():
    check(len({tuple(rule(w, i) for i in range(16)) for w in range(128)}) == 128, "encoding")
    for depth in range(1, 16):
        # The two first replies have the same difficulty by XOR translation.
        possible = fitting(1 << SOURCE, depth - 1) != FAIL
        print("budget", depth, "feasible", possible)
        if possible:
            break
    check(possible, "no strategy")
    with open("adaptive.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("strategy", "observations", "true_source", "true_target"))
        check(replay(hand, 9, writer) == 9, "hand depth")
        check(replay(synthesized, depth, writer) == depth, "minimax depth")


if __name__ == "__main__":
    run()

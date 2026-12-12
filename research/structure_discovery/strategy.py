"""Exact adaptive search for joint resolution, then an assumption audit."""
import csv
from collections import defaultdict
from functools import lru_cache
from study import axes, bit, check, generate_reference, CELLS, FIRST, VISIBLE

FORMS, _ = generate_reference()
WORLDS = sorted(FORMS)
ALL = (1 << len(WORLDS)) - 1
PROBE = {q: sum(bit(w, q) << i for i, w in enumerate(WORLDS)) for q in CELLS}
CLASSES = defaultdict(int)
for i, w in enumerate(WORLDS):
    CLASSES[w & 1, FORMS[w]] |= 1 << i
LABEL = [CLASSES[w & 1, FORMS[w]] for w in WORLDS]
# A world and its bit-00 twin cannot be separated by any permitted question.
REACHABLE = sum(1 << i for i, w in enumerate(WORLDS) if (w ^ 1) not in FORMS)


def homogeneous(live):
    first = (live & -live).bit_length() - 1
    return (live & LABEL[first]) == live


@lru_cache(maxsize=250000)
def solve(live, left):
    """Return the largest resolvable count and a first question attaining it."""
    if homogeneous(live):
        return live.bit_count(), None
    upper = (live & REACHABLE).bit_count()
    if not left or not upper:
        return 0, None
    best, chosen = 0, None
    for q in CELLS:
        yes = live & PROBE[q]
        if not yes or yes == live:
            continue  # Includes any question already asked on this branch.
        score = solve(yes, left - 1)[0] + solve(live ^ yes, left - 1)[0]
        if score > best:
            best, chosen = score, q
            if best == upper:
                break
    return best, chosen


def optimal(budget):
    first = PROBE[FIRST]
    return solve(first, budget - 1)[0] + solve(ALL ^ first, budget - 1)[0]


def write_policy(budget, name):
    with open(name, "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("questions_and_replies", "worlds", "joint_resolved"))

        def visit(live, trace):
            q = FIRST if not trace else solve(live, budget - len(trace))[1]
            if q is None:
                writer.writerow((" ".join(trace), live.bit_count(), int(homogeneous(live))))
                return
            positive = live & PROBE[q]
            for letter, child in (("S", live ^ positive), ("A", positive)):
                visit(child, trace + [f"{q//4}{q%4}{letter}"])

        visit(ALL, [])


def audit(path, limit, wider):
    """Replay public histories without the planner. Retain a rival for each loss."""
    seen, next_question = set(), {}
    rule_count = joint_count = robust = 0
    with open(path) as inp, open("audit_" + path, "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("trace", "worlds", "target_known", "joint_known",
                         "target_robust", "example_table", "opposing_table"))
        for row in list(csv.reader(inp))[1:]:
            trace = row[0].split()
            check(trace[0][:2] == "11" and len(trace) <= limit, row)
            mask = answer = 0
            for k, token in enumerate(trace):
                q = int(token[:2], 4)
                check(q in CELLS and not bit(mask, q) and token[2] in "SA", token)
                check(next_question.setdefault(tuple(trace[:k]), q) == q, token)
                mask |= 1 << q
                answer |= (token[2] == "A") << q
            check(next_question.setdefault(tuple(trace), None) is None, row)
            live = [w for w in WORLDS if w & mask == answer]
            check(live and len(live) == int(row[1]) and seen.isdisjoint(live), row)
            seen.update(live)
            known = len({w & 1 for w in live}) == 1
            joint = known and len({FORMS[w] for w in live}) == 1
            if row[2] in ("0", "1"):
                check(joint == bool(int(row[2])), row)
            opposite = [w for w in wider if w & mask == answer and (w ^ live[0]) & 1]
            safe = not opposite
            check(known or not safe, row)
            rule_count += known * len(live)
            joint_count += joint * len(live)
            robust += safe * len(live)
            writer.writerow((row[0], len(live), int(known), int(joint), int(safe),
                             f"m{live[0]:04x}", f"m{opposite[0]:04x}" if opposite else ""))
    check(seen == set(WORLDS), path)
    print(path, "target", rule_count, "joint", joint_count, "robust target", robust)
    return joint_count


def run():
    wider = {w for w in range(65536) if min(len(set(v)) for v in axes(w)) <= 2}
    check(set(WORLDS) <= wider, "nesting")
    print("expanded tables", len(wider), "narrow tables", len(WORLDS))
    print("full evidence robust target", sum((w ^ 1) not in wider for w in WORLDS))
    ceiling = REACHABLE.bit_count()
    check(ceiling == 456 and len({w & VISIBLE for w in WORLDS}) == 488, ceiling)
    print("full evidence narrow ceiling", ceiling)
    check(audit("questions.csv", 9, wider) == 410, "greedy replay")
    for budget in range(1, 16):
        count = optimal(budget)
        print("budget", budget, "maximum joint", count, flush=True)
        if budget == 9 or count == ceiling:
            name = f"optimal_{budget}.csv"
            write_policy(budget, name)
            check(audit(name, budget, wider) == count, "policy did not attain score")
        if count == ceiling:
            break
    check(count == ceiling, "unreached ceiling")


if __name__ == "__main__":
    run()

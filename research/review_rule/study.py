"""Finite review-rule study. Writes predictions to stdout and counts to stderr."""
import csv
import sys
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


# Every report has an author and a primary source. Position is the report ID.
# The compact system sees a single question, a reply and a link guarantee.
def infer(probe, reply):
    return {j for j, pair in enumerate(zip(*probe)) if (len(set(pair)) == 2) == reply}


def remember(rules, linked, rows):
    """Keep just the IDs that are unique in a possible deciding column."""
    possible = rules if linked else {0, 1}
    return frozenset(i for j, column in enumerate(zip(*rows)) if j in possible
                     for i, value in enumerate(column) if column.count(value) == 1)


def revise(ids, removed, backup):
    """An absent withdrawal (None) queries the original snapshot."""
    current = frozenset(i != removed for i in ids)
    dependent = frozenset(ok or backup for ok in current)
    return current, dependent


# Ordinary inference. Keep the table and replay under every compatible pair
# of policies. The same procedure can ignore the reply or assume a link.
def replay(probe, reply, linked, rows, removed):
    remaining = [row for i, row in enumerate(rows) if i != removed]
    outcomes = set()
    for source, target in product(range(2), repeat=2):
        if linked and target != source:
            continue
        if reply is not None and (probe[0][source] != probe[1][source]) != reply:
            continue
        outcomes.add(any(x[target] != y[target] for x, y in combinations(remaining, 2)))
    return frozenset(outcomes)


# Direct check by hand-specified possible rules and coverage of both labels.
# Key = second report of the probe, whose first report is always AX.
RESPONSES = {"AX": {False: "AS"}, "AY": {False: "A", True: "S"},
             "BX": {False: "S", True: "A"}, "BY": {True: "AS"}}


def reference(allowed, rows):
    authors, sources = zip(*rows)
    decisions = {"A": set(authors) == {"A", "B"}, "S": set(sources) == {"X", "Y"}}
    return frozenset(decisions[rule] for rule in allowed)


YES, NO, BOTH = frozenset({True}), frozenset({False}), frozenset({False, True})
CODE = {YES: "+", NO: "-", BOTH: "?"}
METHODS = ("reference", "compact", "replay", "ignore_reply", "force_link", "stale", "discard")


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def run():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("probe2", "reply", "link", "authors", "sources", "ids", *METHODS))
    counts = defaultdict(Counter)
    states = set()
    seen = set()
    symmetries = 0
    # All nonconstant binary columns in a three-report target.
    authors = ["".join(a) for a in product("AB", repeat=3) if len(set(a)) == 2]
    sources = ["".join(s) for s in product("XY", repeat=3) if len(set(s)) == 2]
    for second, replies in RESPONSES.items():
        probe = ("AX", second)
        for reply, allowed in replies.items():
            rules = infer(probe, reply)
            check("".join("AS"[j] for j in sorted(rules)) == allowed, (probe, reply))
            for linked, a, s in product((True, False), authors, sources):
                key = (second, int(reply), int(linked), a, s)
                check(key not in seen, key)
                seen.add(key)
                rows = tuple(zip(a, s))
                ids = remember(rules, linked, rows)
                states.add(ids)
                # Compute the entire forecast before looking up any corrected answer.
                forecast = [revise(ids, i, False)[0] for i in range(3)]
                truth_rules = allowed if linked else "AS"
                history = reference(truth_rules, rows)
                check(history == YES and revise(ids, None, False)[0] == history, key)
                group = ("linked" if linked else "unbound",
                         "informative" if len(allowed) == 1 else "neutral")
                tally = counts[group]
                columns = [""] * len(METHODS)
                for i in range(3):
                    truth = reference(truth_rules, rows[:i] + rows[i + 1:])
                    results = (truth, forecast[i], replay(probe, reply, linked, rows, i),
                               replay(probe, None, linked, rows, i),
                               replay(probe, reply, True, rows, i), YES, NO)
                    for j, answer in enumerate(results):
                        columns[j] += CODE[answer]
                        tally[METHODS[j]] += int(answer != truth)
                    tally["cases"] += 1
                    tally["uncertain"] += int(truth == BOTH)
                    for backup in (False, True):
                        now, child = revise(ids, i, backup)
                        check((now, child) == (truth, YES if backup else truth), (key, i, backup))
                    check(revise(ids, None, False) == (history, history), (key, i, "restore"))
                writer.writerow((*key, "".join(str(i + 1) for i in sorted(ids)), *columns))
                # Renaming, changing presentation order and transporting IDs.
                for order in permutations(range(3)):
                    for aa, ss in product((a, a.translate(str.maketrans("AB", "BA"))),
                                          (s, s.translate(str.maketrans("XY", "YX")))):
                        renamed = tuple((aa[i], ss[i]) for i in order)
                        moved = remember(rules, linked, renamed)
                        check({order[i] for i in moved} == ids, (key, order, aa, ss))
                        symmetries += 1

    check(len(seen) == 432 and symmetries == 432 * 24, (len(seen), symmetries))
    total = sum(counts.values(), Counter())
    print("contexts", len(seen), "memory_states", len(states), "transport_checks", symmetries,
          file=sys.stderr)
    print("link probe cases uncertain errors_by_method", *METHODS[1:], file=sys.stderr)
    for label, row in [*counts.items(), (("all", "all"), total)]:
        print(*label, row["cases"], row["uncertain"], "errors", *(row[m] for m in METHODS[1:]),
              file=sys.stderr)
    check(total["cases"] == 1296 and total["compact"] == total["replay"] == 0, total)
    check(all(total[m] > 0 for m in METHODS[3:]), total)


if __name__ == "__main__":
    run()

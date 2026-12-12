"""Clean follow-up. Run from this directory with the preceding study alongside."""
import csv
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from pathlib import Path

PREVIOUS = Path(__file__).resolve().parent.parent / "structure_discovery"
CELLS = tuple(range(1, 16))


def require(ok, why):
    if not ok:
        raise ValueError(why)


def shape(w):
    a = [f"{w:016b}"[i:i+4] for i in range(0, 16, 4)]
    return sorted((len(set(a)), len(set(zip(*a)))))


# Derive the hypothesis set without reading any answer file.
sizes = {w: shape(w) for w in range(65536)}
old = {w for w, (a, b) in sizes.items() if b <= 2}
allowed = {w for w, (a, b) in sizes.items() if a <= 2 and b <= 3}
broad = {w for w, (a, b) in sizes.items() if a <= 2}


def answer(worlds):
    return "".join(sorted({"SA"[w & 1] for w in worlds})) or "-"


# A prediction attainable after all possible observations. Both S and A
# remain possible if the twin differing only in the unasked cell exists.
goal = {w: "AS" if (w ^ 1) in allowed else "SA"[w & 1] for w in allowed}


def split(worlds, q):
    no = frozenset(w for w in worlds if not (w >> q) & 1)
    return no, worlds - no


@cache
def plan(worlds):
    if len({goal[w] for w in worlds}) == 1:
        return 0, None
    choices = []
    for q in CELLS:
        no, yes = split(worlds, q)
        if no and yes:
            choices.append((1 + max(plan(no)[0], plan(yes)[0]), q))
    return min(choices)


def fixed(worlds, remaining):
    conflicts = {(u ^ v) & 65534 for u, v in combinations(worlds, 2) if goal[u] != goal[v]}
    for n in range(len(remaining) + 1):
        for group in combinations(remaining, n):
            mask = sum(1 << i for i in group)
            if all(mask & diff for diff in conflicts):
                return n
    raise ValueError("fixed separation failed")


def verdict(label, w):
    if label == "-":
        return "incompatible"
    if label == "AS":
        return "uncertain"
    return "correct" if label == "SA"[w & 1] else "wrong"


def historical_check():
    with open(PREVIOUS / "observations.csv") as src:
        original = {int(row["visible_mask"][1:], 16): row["joint_options"][0]
                    for row in csv.DictReader(src)
                    if row["errors"] == "0" and "|" not in row["joint_options"]}
    require(len(original) == 456, "old unambiguous records")
    lost = {x for x, rule in original.items() if (x | int(rule == "S")) in broad}
    with open("records.csv") as src:
        records = {int(row["visible"][1:], 16): row for row in csv.DictReader(src)}
    flipped = {x for x, row in records.items()
               if row["old"] in ("A", "S") and (row["row"] != "-" or row["topic"] != "-")}
    require(lost == flipped, "collision identities differ")
    require(all(original[x] == records[x]["old"] for x in original), "old labels")
    with open("collisions.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("visible", "old_answer", "split_axis", "opposing_answer"))
        for x in sorted(lost):
            row = records[x]
            axis = "row" if row["row"] != "-" else "topic"
            require(row[axis] in ("A", "S") and row[axis] != original[x], x)
            writer.writerow((f"m{x:04x}", original[x], axis, row[axis]))
    print("same lost records", len(lost), "surviving old certainties", len(original)-len(lost))
    return {x: "".join(sorted(set(r["old"] + r["row"] + r["topic"]) - {"-"}))
            for x, r in records.items()}


def run():
    require((len(old), len(allowed), len(broad)) == (520, 2536, 2872), "domain")
    final = historical_check()  # held by the evaluator, never supplied to plan()
    totals, depths, prices = defaultdict(Counter), Counter(), Counter()
    visited, all_prefixes, actions = set(), set(), {}
    with open(PREVIOUS / "priorities.csv") as src, open("continuations.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("prefix", "old", "trigger", "proactive", "adaptive_max", "fixed_min",
                         "continuation", "tables", "final"))
        for row in csv.DictReader(src):
            if row["priority"] != "joint":
                continue
            prefix = row["replies"]
            trace = prefix.split()
            asked, mask, obs = set(), 0, 0
            require(trace[0][:2] == "11" and len(trace) <= 9, trace)
            for j, token in enumerate(trace):
                q = int(token[:2], 4)
                require(q in CELLS and q not in asked, trace)
                require(actions.setdefault(tuple(trace[:j]), q) == q, trace)
                asked.add(q)
                mask |= 1 << q
                obs |= int(token[2] == "A") << q
            require(actions.setdefault(tuple(trace), 0) == 0, trace)
            start = frozenset(w for w in allowed if w & mask == obs)
            if not start:
                continue
            require(visited.isdisjoint(start), trace)
            visited.update(start)
            all_prefixes.add(prefix)
            initial, cautious = answer(start & old), answer(start)
            trigger = initial if initial != "-" else cautious
            cost = plan(start)[0]
            preselected = fixed(start, sorted(set(CELLS) - asked))
            require(cost <= preselected, trace)
            prices[cost, preselected] += 1
            leaves = Counter()
            for w in start:
                group = "original" if w in old else "novel"
                survivors = start
                extra, used = [], set(asked)
                while True:
                    q = plan(survivors)[1]
                    if q is None:
                        break
                    require(q not in used and q in CELLS, (w, q))
                    used.add(q)
                    value = (w >> q) & 1
                    extra.append(f"{q//4}{q%4}{'SA'[value]}")
                    survivors = split(survivors, q)[value]
                terminal = answer(survivors)
                require(terminal == final[w & 65534] == goal[w], (w, terminal))
                require("SA"[w & 1] in cautious and w in survivors, w)
                leaves[" ".join(extra) or "-", terminal] += 1
                depths[group, len(extra)] += 1
                for method, label in (("old", initial), ("trigger", trigger),
                                      ("proactive", cautious), ("continued", terminal)):
                    totals[group, method][verdict(label, w)] += 1
            require(max(0 if p == "-" else len(p.split()) for p, t in leaves) == cost, prefix)
            for (path, answer_set), count in sorted(leaves.items()):
                writer.writerow((prefix, initial, trigger, cautious, cost, preselected,
                                 path, count, answer_set))
    require(visited == allowed, "incomplete coverage")
    print("compatible prefixes", len(all_prefixes))
    print("group method correct wrong uncertain incompatible")
    for key, counter in sorted(totals.items()):
        print(*key, *(counter[k] for k in ("correct", "wrong", "uncertain", "incompatible")))
    print("worst extra: adaptive, fixed, prefixes")
    for k, v in sorted(prices.items()):
        print(*k, v)
    print("actual extra: family, questions, tables")
    for k, v in sorted(depths.items()):
        print(*k, v)


if __name__ == "__main__":
    run()

"""Competing role splits and recording errors. See PLAN.md for the domain."""
import csv
from collections import Counter, defaultdict
from functools import cache
from itertools import product

VISIBLE = range(1, 16)
LETTERS = "SA"


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def profiles(w, transpose=False):
    rows = tuple(tuple((w >> (4*i+j)) & 1 for j in range(4)) for i in range(4))
    return tuple(zip(*rows)) if transpose else rows


def counts(w):
    return len(set(profiles(w))), len(set(profiles(w, True)))


def construct(w, side):
    """Merge a singleton into an existing class. Inverting this gives the split."""
    rows = profiles(w, side == "T")
    for i, row in enumerate(rows):
        if rows.count(row) != 1:
            continue
        for j, replacement in enumerate(rows):
            if j == i:
                continue
            parent = list(rows)
            parent[i] = replacement
            normal = parent if side == "R" else list(zip(*parent))
            p = sum(x << (4*a+b) for a, line in enumerate(normal) for b, x in enumerate(line))
            if counts(p) == (2, 2):
                return p, i, j
    raise ValueError(("split has no parent", w, side))


# Candidate: group by observed behavior on each possible completion.
# Precompute for all 16-bit inputs without answer labels or oracle calls.
def classify():
    kinds, parents = {}, {}
    for w in range(65536):
        r, c = counts(w)
        if max(r, c) <= 2:
            kinds[w] = "O"
        elif (r, c) in ((3, 2), (2, 3)):
            side = "R" if r == 3 else "T"
            kinds[w] = side
            parents[w] = construct(w, side)
    return kinds, parents


def explain(observed, kinds):
    # Triple: suspected position (0 = clean), proposed structure, hidden value.
    proposals = set()
    for target in (0, 1):
        full = observed | target
        if full in kinds:
            proposals.add((0, kinds[full], target))
        for q in VISIBLE:
            if kinds.get(full ^ (1 << q)) == "O":
                proposals.add((q, "E", target))
    return proposals


# Reference: generate old mechanisms from two latent labels on each axis.
# Split a member of a repeated class by giving it a new function on opposite
# roles. This does not call the candidate partition, merge or repair routines.
def generate():
    tables = {}
    for a, b, gate in product(product((0, 1), repeat=4), repeat=3):
        w = sum(gate[2*x+y] << (4*i+j)
                for i, x in enumerate(a) for j, y in enumerate(b))
        tables[w] = "O"
        if len(set(a)) < 2 or len(set(b)) < 2:
            continue
        for side, axis, other, step, offset, patterns in (
            ("R", a, b, 4, 1, (gate[:2], gate[2:])),
            ("T", b, a, 1, 4, (gate[::2], gate[1::2]))):
            if patterns[0] == patterns[1]:
                continue
            for member in range(4):
                if axis.count(axis[member]) < 2:
                    continue
                for pattern in product((0, 1), repeat=2):
                    if pattern in patterns:
                        continue
                    new = w
                    for k, t in enumerate(other):
                        pos = step*member + offset*k
                        new = (new & ~(1 << pos)) | (pattern[t] << pos)
                    check(tables.setdefault(new, side) == side, (w, new))
    index = defaultdict(set)
    for w, side in tables.items():
        record = w & 65534
        index[record].add((0, side, w & 1))
        if side == "O":
            for q in VISIBLE:
                index[record ^ (1 << q)].add((q, "E", w & 1))
    return tables, index


def sig(values):
    return "".join(sorted({LETTERS[t] for t in values})) or "-"


def cell(q):
    return f"{q//4}{q%4}"


def schedule(groups):
    """Retest only locations whose signature differs from the retained group."""
    keep = groups[0] if 0 in groups else Counter(groups.values()).most_common(1)[0][0]
    return tuple(sorted(q for q, value in groups.items() if value != keep))


@cache
def depth(state):
    """Compare against every informative question and both feasible replies."""
    if len({v for q, v in state}) == 1:
        return 0
    return 1 + min(max(depth(((q, value),)), depth(tuple(p for p in state if p[0] != q)))
                   for q, value in state if q)


def audit(groups):
    plan = schedule(groups)
    check(0 not in plan and len(plan) == depth(tuple(sorted(groups.items()))), groups)
    for fault, correct in groups.items():
        # Same public observation may have multiple possible explanations.
        survivors = set(groups)
        for q in plan:
            survivors = {e for e in survivors if (q == fault) == (q == e)}
            if fault == q:
                break
        check({groups[e] for e in survivors} == {correct}, (fault, groups))
    return plan


def compare(predicted, possible):
    if predicted == "-":
        return "blocked"
    if predicted == possible:
        return "exact"
    return "overconfident" if len(possible) == 2 else "wrong"


def run():
    kinds, parents = classify()
    tables, reference = generate()
    check(kinds == tables, "family mismatch")
    check(Counter(tables.values())["O"] == 520, "baseline")
    print("clean tables", sorted(Counter(tables.values()).items()))
    with open("splits.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("table", "axis", "parent", "split_member", "old_peer"))
        for w, (p, i, j) in sorted(parents.items()):
            axis = kinds[w] == "T"
            parent, new = profiles(p, axis), profiles(w, axis)
            check(parent[i] == parent[j] and parent[i] != new[i] and
                  all(parent[k] == new[k] for k in range(4) if k != i), (p, w))
            check(tables[p] == "O" and tables[w] in ("R", "T"), (p, w))
            writer.writerow((f"m{w:04x}", kinds[w], f"m{p:04x}", i, j))

    tally, repairs, shifts, baselines = Counter(), Counter(), Counter(), Counter()
    closed = Counter()
    with open("records.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("visible", "old", "row", "topic", "errors", "before",
                         "check_for_prediction", "check_for_cause"))
        for obs in range(0, 65536, 2):
            alts = explain(obs, kinds)
            check(alts == reference.get(obs, set()), ("disagreement", obs))
            if not alts:
                tally["outside"] += 1
                continue
            ans = {k: sig(t for q, s, t in alts if s == k) for k in "ORT"}
            groups = {q: sig(t for e, s, t in alts if e == q) for q in sorted({e for e, s, t in alts})}
            alarm = ans["O"] == "-"
            clean = groups.get(0, "-")
            errors = sig(t for q, s, t in alts if q)
            joint = sig(t for q, s, t in alts)
            pred, cause = (), ()
            if alarm:
                kind = ("both" if clean != "-" and errors != "-" else
                        "split_only" if clean != "-" else "error_only")
                tally[kind] += 1
                pred = audit(groups)
                cause = audit({q: ("error" if q else "split") for q in groups})
                repairs[len(pred), len(cause)] += 1
                closed["before_known"] += len(joint) == 1
                closed["after_all_branches_known"] += all(len(v) == 1 for v in groups.values())
                closed["after_some_branch_known"] += any(len(v) == 1 for v in groups.values())
                for name, result in (("only_split", clean), ("only_error", errors)):
                    baselines[name, compare(result, joint)] += 1
            else:
                tally["fits_old"] += 1
            # Score once for each actually clean, structural extension world.
            for q, side, t in alts:
                if q or side == "O":
                    continue
                check(LETTERS[t] in clean and LETTERS[t] in joint, (obs, t))
                opposite = obs | (1-t)
                wider_known = max(counts(opposite)) > 3
                old_status = ("alarm" if alarm else "uncertain" if len(ans["O"]) > 1
                              else "correct" if LETTERS[t] == ans["O"] else "wrong")
                shifts[old_status, len(joint) == 1, len(clean) == 1, wider_known] += 1
            writer.writerow((f"m{obs:04x}", ans["O"], ans["R"], ans["T"],
                             " ".join(cell(q)+v for q, v in groups.items() if q) or "-",
                             joint, " ".join(map(cell, pred)) or "-", " ".join(map(cell, cause)) or "-"))
    check(sum(tally.values()) == 32768 and sum(shifts.values()) == len(parents), "coverage")
    print("visible", sorted(tally.items()))
    print("alarm prediction checks, cause checks, records")
    for (p, c), n in sorted(repairs.items()):
        print(p, c, n)
    print("alarm answers", sorted(closed.items()))
    print("single-route controls", sorted(baselines.items()))
    print("clean novel worlds: initial, known before, known after, known with 3x3, count")
    for key, n in sorted(shifts.items()):
        print(*key, n)


if __name__ == "__main__":
    run()

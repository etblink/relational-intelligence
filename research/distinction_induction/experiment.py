"""External synthetic teachers and evaluation. Run as described in EVIDENCE.md."""
import csv
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from induce import small_order, acquire, boundary, expand, key, show, predict

ROOT = Path(__file__).resolve().parent.parent
VISIBLE = range(0, 65536, 2)


def check(test, detail):
    if not test:
        raise ValueError(detail)


def counts(p):
    return sorted((len(set(p)), len(set(zip(*p)))))


def teacher(p, extended):
    a, b = counts(p)
    return a <= 2 and b <= 2 + int(extended)


def word(w):
    return "".join("SA"[(w >> i) & 1] for i in range(16))


def panel(w):
    s = word(w)
    return tuple(s[i:i+4] for i in range(0, 16, 4))


def prior():
    # Read the actual frozen previous families rather than recomputing labels.
    old, novel, collisions = set(), set(), set()
    with (ROOT / "structure_discovery/observations.csv").open() as file:
        for r in csv.DictReader(file):
            if r["errors"] == "0":
                x = int(r["visible_mask"][1:], 16)
                old.update(x | int(k[0] == "A") for k in r["joint_options"].split("|"))
    with (ROOT / "explanation_repair/splits.csv").open() as file:
        for r in csv.DictReader(file):
            novel.add(int(r["table"][1:], 16))
    with (ROOT / "explanation_repair/collisions.csv").open() as file:
        for r in csv.DictReader(file):
            collisions.add(int(r["visible"][1:], 16))
    check((len(old), len(novel), len(collisions)) == (520, 2016, 96) and not old & novel, "pins")
    return old, novel, collisions


# Direct reference. For each full panel, determine the smallest positive
# template and the smallest forbidden literal subpanel without graph search.
def reference(tables, extended):
    subsets = [a for n in range(1, 5) for a in combinations(range(4), n)]
    cuts = sorted((len(i)*len(j), i, j) for i in subsets for j in subsets
                  if len(i)*len(j) <= 9 and max(len(i), len(j)) > 2 and min(len(i), len(j)) > 1)
    # Index each choice of columns by the four-bit row it acts on.
    patterns = {cols: [tuple((v >> j) & 1 for j in cols) for v in range(16)]
                for cols in subsets}
    answer = {}
    for w in range(65536):
        if w in tables:
            a, b = counts(panel(w))
            answer[w] = (True, a*b)
        else:
            rows = [(w >> (4*i)) & 15 for i in range(4)]
            for n, rr, cc in cuts:
                # Every binary panel narrower than two on one axis is legal.
                if extended and n < 8:
                    continue
                projected = [patterns[cc][rows[i]] for i in rr]
                a, b = counts(projected)
                if a > 2 or b > 2+int(extended):
                    answer[w] = (False, n)
                    break
            else:
                answer[w] = (False, 99)
    return answer


def analyze(order, extended, archive, writers):
    old, novel, collisions = archive
    allowed = old | novel if extended else old
    setting = "expanded" if extended else "original"
    runs, questions, examples, decisions = writers
    pos, neg = set(), set()
    sizes = range(1, 10)
    first_known = {}
    previous = {}
    for limit in sizes:
        def ask(p):
            check(key(p)[0] <= limit < 16, p)
            return teacher(p, extended)
        labels, trace = acquire(order, limit, ask)
        ordered, alt_trace = acquire(order, limit, ask, active=False)
        check(labels == ordered and all(teacher(p, extended) == y for p, y in labels.items()), limit)
        check(all(labels[p] == y for p, y in previous.items()), "unstable teacher")
        previous = labels
        core = boundary(order, labels)
        for policy in (trace, alt_trace):
            check(set(core) <= {p for p, y, n in policy}, "missing required example")
        for step, (p, y, n) in enumerate(trace, 1):
            questions.writerow((setting, limit, step, show(p), int(y), n))
        for p in sorted(core, key=key):
            examples.writerow((setting, limit, show(p), int(core[p])))
        expand(labels, limit, pos, neg)
        p4 = sum(len(p) == len(p[0]) == 4 for p in pos)
        n4 = sum(len(p) == len(p[0]) == 4 for p in neg)
        for w in range(65536):
            if w not in first_known:
                p = panel(w)
                if p in pos or p in neg:
                    first_known[w] = (p in pos, limit)
        check(len(first_known) == p4+n4, "missing consequence")
        # Score only after induction. One public transcript can occur twice.
        forecasts = {x: predict(word(x)[1:], neg) for x in VISIBLE}
        score = Counter()
        for name, test in (("old", old), ("novel", novel)):
            for w in test:
                possible = forecasts[w & 65534]
                result = ("blocked" if not possible else "uncertain" if len(possible) == 2
                          else "right" if "SA"[w & 1] in possible else "wrong")
                score[name, result] += 1
        row = (setting, limit, len(labels), len(trace), len(alt_trace), len(core), p4, n4,
               65536-p4-n4, *(score[group, result] for group in ("old", "novel")
                              for result in ("right", "wrong", "uncertain", "blocked")))
        runs.writerow(row)
        print(*row, flush=True)
    check(sizes[-1] == 9, sizes)
    ref = reference(allowed, extended)
    check(all(first_known.get(w, (False, 99)) == ref[w] for w in ref), "area or sign mismatch")
    check(all((panel(w) in pos) == (w in allowed) for w in range(65536)), "generation")
    check(len(first_known) == 65536, "incomplete at nine")
    for x in VISIBLE:
        correct = "".join(t for t in "AS" if x | int(t == "A") in allowed)
        check(forecasts[x] == correct, ("forecast", x))
        if correct:
            decisions.writerow((setting, f"m{x:04x}", correct, int(x in collisions)))
    return forecasts, labels


def run():
    order = small_order()
    print("labeled panel universe", order[0], "equivalence classes", len(order[1]))
    archive = prior()
    with (open("curve.csv", "w", newline="") as a, open("queries.csv", "w", newline="") as b,
          open("certificates.csv", "w", newline="") as c, open("predictions.csv", "w", newline="") as d):
        writers = [csv.writer(f, lineterminator="\n") for f in (a, b, c, d)]
        header = ("policy area classes asked scan minimum accepted rejected open "
                  "old_right old_wrong old_uncertain old_blocked "
                  "novel_right novel_wrong novel_uncertain novel_blocked")
        print(header)
        writers[0].writerow(header.split())
        writers[1].writerow(("policy", "area", "step", "panel", "permitted", "new_classes"))
        writers[2].writerow(("policy", "area", "panel", "permitted"))
        writers[3].writerow(("policy", "visible", "possible", "prior_collision"))
        before, first = analyze(order, False, archive, writers)
        after, second = analyze(order, True, archive, writers)
    changed = {x for x in VISIBLE if len(before[x]) == 1 and after[x] == "AS"}
    check(changed == archive[2], "wrong collision identities")
    print("lost certainties exactly matched", len(changed))
    diff = sorted((p for p in first if first[p] != second[p]), key=key)
    print("changed small classes", len(diff), "first", show(diff[0]))


if __name__ == "__main__":
    run()

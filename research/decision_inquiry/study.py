"""Generate training observations, fit, plan, then score. No policy labels."""
import csv
import random
from collections import Counter, defaultdict
from learn import least, rival
from inquire import solve, observe


def write(path, fields, rows):
    with open(path, "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(rows)


def code(w):
    return f"m{w:04x}"


def choices(family):
    options = defaultdict(set)
    for x in family:
        options[x & ~1].add("SA"[x & 1])
    return options


def fit():
    rng = random.Random(20261212)
    history = [(2+i%2, 3-i%2, rng.getrandbits(6)) for i in range(128)]
    p, curve = least(history)
    write("archive.csv", "project rows columns pass_bits generated",
          ((i, h, w, x, count) for i, ((h, w, x), count)
           in enumerate(zip(history, curve), 1)))
    q, raw = rival(p)
    before, after = choices(p), choices(q)
    if any(before[v] != after[v] for v in before):
        raise ValueError("new prediction on an old record")
    print("history", len(history), "last growth", curve.index(len(p))+1,
          "P", len(p), "Q", len(q), "extra", len(q-p), "without closure", raw)
    print("one-entry records", len(before), len(after), "identical on P", len(before))
    return p, q


def assess(p, q, tree):
    # Keys of each leaf are exactly the observations acquired.
    outcomes, options = {}, defaultdict(set)
    for x in sorted(q):
        mask, value, label = observe(tree, lambda j: (x >> j) & 1)
        if (label == "inside") != (x in p):
            raise ValueError(("incorrect decision", code(x)))
        key = mask, value, label
        outcomes[x] = key
        options[key].add("SA"[x & 1])
    counts = Counter()
    examples = {}
    for x in range(65536):
        mask, value, label = observe(tree, lambda j: (x >> j) & 1)
        key = mask, value, label
        ans = options[key]
        group = "P" if x in p else "extra" if x in q else "beyond"
        if not ans:
            result = "no_fit"
        elif len(ans) == 2:
            result = "ambiguous"
        else:
            result = "correct" if "SA"[x & 1] in ans else "wrong"
        counts[group, label, mask.bit_count(), result] += 1
        examples.setdefault((group, label, result), code(x))
    write("scores.csv", "group leaf replies target count",
          ((*k, v) for k, v in sorted(counts.items())))
    write("cases.csv", "table observed passes leaf possible",
          ((code(x), code(mask), code(value), label, "".join(sorted(options[key])))
           for x, key in sorted(outcomes.items()) for mask, value, label in [key]))
    for g in ("P", "extra", "beyond"):
        for label in ("inside", "outside"):
            results = Counter()
            for (g0, l0, d, r), n in counts.items():
                if g0 == g and label == l0:
                    results[r] += n
            print(g, label, dict(results))
    print("examples", sorted(examples.items()))


def run():
    p, q = fit()
    tree, fixed, private, trials = solve(p, q-p)
    print("adaptive depth feasible", trials, "nodes including leaves", len(tree))
    write("tree.csv", "observed passes next_or_leaf",
          ((code(m), code(v), step) for (m, v), step in tree.items()))
    write("budgets.csv", "replies row_major best_fixed example_mask individual",
          ((k, row, best, code(mask), private[k]) for k, row, best, mask in fixed))
    assess(p, q, tree)


if __name__ == "__main__":
    run()

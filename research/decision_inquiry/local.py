"""Test pattern placements even after their source hypothesis fails."""
import csv
from collections import Counter
from revise import read, check, observe, canonical, placements, complete_truth, least, rival


def follow(candidates, m, a, ask, mode, proposals):
    path = []
    while True:
        if mode == "guided":
            eligible = {k for x, keys in proposals.items() if x & m == a for k in keys}
        else:
            eligible = {k for k in candidates if (k[1] ^ a) & k[0] & m == 0}
        if not eligible:
            return 0, path, m, a
        key = min(eligible, key=lambda k: ((k[0] & ~m).bit_count(), k))
        remaining = key[0] & ~m
        if not remaining:
            return candidates[key], path, m, a
        if mode == "ordered_stop":
            remaining = 65534 & ~m
        bit = remaining & -remaining
        check(1 < bit < 65536 and not bit & m, "invalid question")
        j = bit.bit_length()-1
        passed = ask(j)
        path.append(f"{j//4}{j%4}{'SA'[passed]}")
        m |= bit
        if passed:
            a |= bit


def run():
    history = [(int(r["rows"]), int(r["columns"]), int(r["pass_bits"]))
               for r in read("archive.csv")]
    tree = {(int(r["observed"][1:], 16), int(r["passes"][1:], 16)):
            int(s) if s.isdigit() else s for r in read("tree.csv") for s in [r["next_or_leaf"]]}
    p, _ = least(history)
    extra = rival(p)[0]-p
    patterns = {canonical(x) for x in extra}
    candidates = {k: sum(t[0]) for t in patterns for k in placements(t)}
    proposals = {x: [k for k in candidates if x & k[0] == k[1]] for x in extra}
    truth = [complete_truth(w) for w in range(65536)]
    counts, totals, recovered = Counter(), Counter(), Counter()
    example = None
    for x in range(65536):
        def ask(j):
            return x >> j & 1
        m, a, leaf = observe(tree, ask)
        if leaf == "inside":
            continue
        group = "extra" if x in extra else "beyond"
        limit = truth[x] & truth[x ^ 1]
        outcomes = {}
        for mode in ("guided", "local", "ordered_stop"):
            t, path, mask, passed = follow(candidates, m, a, ask, mode, proposals)
            check(x & mask == passed and not mask & 1, "bad transcript")
            if t:
                free = 65535 ^ mask
                part = free
                while True:
                    check(truth[passed | part] & t, "unsupported")
                    if not part:
                        break
                    part = (part-1) & free
            outcomes[mode] = (t, path, mask)
            counts[group, mode, bool(limit), bool(t), len(path)] += 1
            totals[group, mode] += len(path)
        g, loc = outcomes["guided"], outcomes["local"]
        if loc[0] and not g[0]:
            recovered[group] += 1
            if example is None:
                example = (f"m{x:04x}", f"m{m:04x}", f"m{a:04x}", g, loc)
    prior = {(r["group"], "guided", r["forced_at_15"] == "True", r["retained"] == "True",
              int(r["more_replies"])): int(r["tables"]) for r in read("revision.csv")
             if r["method"] == "guided"}
    check(prior == {k: n for k, n in counts.items() if k[1] == "guided"}, "guided replay")
    with open("local.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow("group method forced_at_15 retained more_replies tables".split())
        for k in sorted(counts):
            writer.writerow((*k, counts[k]))
    print("group method cases forced_at_15 retained additional_replies")
    for group, mode in sorted(totals):
        rows = [(n, c, r) for (g, m, c, r, _), n in counts.items() if (g, m) == (group, mode)]
        print(group, mode, sum(n for n, _, _ in rows), sum(n*c for n, c, _ in rows),
              sum(n*r for n, _, r in rows), totals[group, mode])
    print("recovered", dict(recovered))
    print("example", example)


if __name__ == "__main__":
    run()

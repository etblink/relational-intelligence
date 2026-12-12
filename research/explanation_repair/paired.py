"""Post-run paired counts. Read only the original split witnesses and trace file."""
import csv
from collections import Counter, defaultdict

with open("splits.csv") as src:
    novel = {int(r["table"][1:], 16) for r in csv.DictReader(src)}


def matches(w, tokens):
    return all("SA"[(w >> int(t[:2], 4)) & 1] == t[2] for t in tokens)


def status(w, label):
    if label == "AS":
        return "open"
    if label not in ("A", "S"):
        raise ValueError(label)
    return "right" if label == "SA"[w & 1] else "wrong"


def run():
    grouped = defaultdict(list)
    with open("continuations.csv") as src:
        for r in csv.DictReader(src):
            grouped[r["prefix"]].append(r)
    seen, totals, steps = set(), Counter(), Counter()
    for prefix, branches in grouped.items():
        start = [w for w in novel if matches(w, prefix.split())]
        for r in branches:
            extra = [] if r["continuation"] == "-" else r["continuation"].split()
            for w in start:
                if not matches(w, extra):
                    continue
                if w in seen:
                    raise ValueError(("duplicate", w))
                seen.add(w)
                path = tuple(status(w, r[k]) for k in ("trigger", "proactive", "final"))
                totals[path] += 1
                if path[0] == "wrong" and path[2] == "right":
                    steps[len(extra)] += 1
    if seen != novel or len(seen) != 2016:
        raise ValueError("coverage")
    print("trigger proactive final clean_novel_tables")
    for key, count in sorted(totals.items()):
        print(*key, count)
    print("wrong to right by additional questions", sorted(steps.items()))


if __name__ == "__main__":
    run()

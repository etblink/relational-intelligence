"""Post-run comparison on the same original tables, including question counts."""
from collections import Counter
import csv

# Recover the initial scoring domain directly from complete rows and columns.
def admissible(w):
    m = [f"{w:016b}"[i:i+4] for i in range(0, 16, 4)]
    return len(set(m)) <= 2 and len(set(zip(*m))) <= 2


tables = {w for w in range(65536) if admissible(w)}


def replay(path, policy):
    decisions = {}
    with open(path) as file:
        for row in csv.DictReader(file):
            if row.get("priority") != policy:
                continue
            trace = (row.get("trace") or row["replies"]).split()
            mask = sum(1 << int(t[:2], 4) for t in trace)
            obs = sum(1 << int(t[:2], 4) for t in trace if t[2] == "A")
            for w in tables:
                if w & mask == obs:
                    if w in decisions:
                        raise ValueError("overlapping paths")
                    joint = row.get("joint_known") or row["narrow_joint_known"]
                    robust = row.get("target_robust") or row["wider_target_known"]
                    decisions[w] = int(joint), int(robust), len(trace)
    if set(decisions) != tables:
        raise ValueError("missing table")
    return decisions


first = replay("audit_optimal_9.csv", None)
second = replay("priorities.csv", "joint")
print("joint answer status changes", sum(first[w][0] != second[w][0] for w in tables))
for name, records in [("initial", first), ("revised", second)]:
    print(name, "joint, robust, total questions", [sum(col) for col in zip(*records.values())])
print("robustness changes by question count")
counts = Counter((first[w][2], second[w][2], second[w][1] - first[w][1]) for w in tables)
for (before, after, delta), n in sorted(counts.items()):
    if delta:
        print(before, "to", after, "gain" if delta > 0 else "loss", n)

"""Verify retained patterns by direct placements and actual check transcripts."""
from collections import Counter, defaultdict
from itertools import permutations
from pathlib import Path
from decide import evaluate, schedule
from panels import panels, opposites, COPY, CONVENTION
from replay import read, matching, check
from retain import licenses

PREVIOUS = Path(__file__).resolve().parents[1] / "distinction_induction" / "certificates.csv"


def prior_facts():
    catalog = sorted(r["panel"] for r in read(PREVIOUS)
                     if r["area"] == "9" and r["policy"] == "expanded" and r["permitted"] == "0")
    keys = read("templates.csv")
    check(catalog == [r["pattern"] for r in keys], "template identities")
    facts = [0]*65536
    for t, pattern in enumerate(catalog):
        a = pattern.split("/")
        for rows in permutations(range(4), len(a)):
            for cols in permutations(range(4), len(a[0])):
                word, rest = 0, 65535
                for i, row in enumerate(rows):
                    for j, col in enumerate(cols):
                        bit = 1 << (4*row+col)
                        rest ^= bit
                        if a[i][j] == "A":
                            word |= bit
                v = rest
                while True:
                    facts[v | word] |= 1 << t
                    if not v:
                        break
                    v = (v-1) & rest
    common = [facts[x] & facts[x ^ 1] for x in range(65536)]
    for i, r in enumerate(keys):
        check(sum(bool(v >> i & 1) for v in common[::2]) == int(r["visible_records"]), r)
    return catalog, common


def audit(path, diff, c, e):
    # Positive replies determine the entire deterministic transcript.
    # Zero in a channel means that no fault there was found, not that
    # the channel has been certified fault-free.
    yes = [0, 0]

    def copy(j):
        if j == e:
            yes[0] = j
            return True
        return False

    def convention(i):
        if i == c:
            yes[1] = i
            return True
        return False

    changed = evaluate(path, diff, copy, convention)
    return tuple(yes), changed


def run():
    names, facts = prior_facts()
    a, b = licenses()
    check(names == a and facts == b, "direct and generated licenses")
    print(len(names), "templates, all visible licenses match", flush=True)
    totals, clean_costs = Counter(), Counter()
    for y, board in panels():
        diff = opposites(board)
        path = schedule(diff)
        groups = defaultdict(list)
        all_shared = (1 << len(names))-1
        for i, r in enumerate(CONVENTION):
            for j, t in enumerate(COPY):
                f = facts[y ^ r ^ t]
                all_shared &= f
                signature, changed = audit(path, diff, i, j)
                if changed == (board[0] & 1):
                    groups[signature].append(f)
        for values in groups.values():
            shared = values[0]
            for f in values[1:]:
                shared &= f
            for f in values:
                stage = "initial" if all_shared else "diagnosed" if shared else "more" if f else "hidden"
                totals[stage] += 1
        if board[0] & 1:
            continue
        minimum = []
        for k in range(len(names)):
            if facts[y] >> k & 1:
                # Edges identify worlds that lose the pattern. A matching
                # bounds the checks needed even for a targeted proof.
                threat = [sum(1 << j for j, t in enumerate(COPY) if not facts[y ^ r ^ t] >> k & 1)
                          for r in CONVENTION]
                minimum.append(matching(threat))
        clean_costs[matching(diff), min(minimum, default=-1)] += 1
    check(totals == {r["first_sufficient_stage"]: int(r["worlds"])
                     for r in read("retention.csv")}, "retention mismatch")
    check(clean_costs == {(int(r["minimum_diagnosis"]), int(r["minimum_pattern"])): int(r["panels"])
                          for r in read("clean_proofs.csv")}, "proof mismatch")
    print("verified", sum(totals.values()), "conflict worlds and", sum(clean_costs.values()),
          "clean conflict costs")


if __name__ == "__main__":
    run()

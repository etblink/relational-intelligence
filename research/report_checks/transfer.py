"""Four topics, any number of reviewers. '?' means unobserved."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def minimum_damage(rows):
    """Fewest reviewers whose reports could be changed to erase all witnesses."""
    counts = [0, 0, 0]
    for row in rows:
        if len(row) != 4 or any(x not in "AS?" for x in row):
            raise ValueError(row)
        if "?" not in row and row.count("A") == 2:
            # The topic paired with topic zero identifies the partition.
            counts[row.index(row[0], 1)-1] += 1
    return sum(counts)-max(counts)


def direct(rows):
    # Independent check on fully observed rows. Delete actual individuals
    # until no remaining pair produces all four joint outcomes.
    edges = [(i, j) for i, j in combinations(range(len(rows)), 2)
             if len(set(zip(rows[i], rows[j]))) == 4]
    for n in range(len(rows)+1):
        for removed in combinations(range(len(rows)), n):
            if all(i in removed or j in removed for i, j in edges):
                # Flipping one cell breaks each damaged row's balance.
                changed = [("AS"[row[0] == "A"] + row[1:]) if i in removed else row
                           for i, row in enumerate(rows)]
                if any(len(set(zip(a, b))) == 4 for a, b in combinations(changed, 2)):
                    raise ValueError("single-change failure")
                return n
    raise ValueError("no deletion found")


def run():
    # One representative per whole-row polarity class.
    types = ["".join("AS"[i >> j & 1] for j in range(4)) for i in range(8)]
    total = 0
    for n in range(9):
        hist = Counter()
        for rows in combinations_with_replacement(types, n):
            k = minimum_damage(rows)
            if direct(rows) != k:
                raise ValueError(rows)
            hist[k] += 1
        total += sum(hist.values())
        print("reviewers", n, "damage threshold counts", sorted(hist.items()))
    print("multisets", total)
    all_rows = ["".join(row) for row in product("AS", repeat=4)]
    recorded = sum(minimum_damage(("?"+"".join(r), *rows)) >= 2
                   for r in product("AS", repeat=3) for rows in product(all_rows, repeat=3))
    if recorded != 384:
        raise ValueError(recorded)
    print("old visible records surviving one damaged reviewer", recorded)
    large = ["AASS"]*3 + ["ASAS"]*3 + ["ASSA"]*3 + ["AAAS", "SSSS", "?AAA"]
    print("twelve reviewers, minimum damage", minimum_damage(large))
    if min(direct(large[:-1]+[v+"AAA"]) for v in "AS") != minimum_damage(large):
        raise ValueError("larger example")


if __name__ == "__main__":
    run()

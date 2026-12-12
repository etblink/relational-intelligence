"""Transfer with a held-out reviewer/topic pair. No files read. See PLAN.md."""
import csv
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product

# Bit 4*r+c represents reviewer r and topic c. Cell 00 is never observed.
TARGET, SOURCE = 0, 5
CELLS = tuple(range(16))
FREE = tuple(i for i in CELLS if i not in (SOURCE, TARGET))
LAYOUTS = {
    "shared": ("01 10 11 12 20 21 23 30 31", "11 21 31"),
    "separate": ("01 02 03 10 11 20 22 30 33", "11 22 33"),
    "crossed": ("01 02 03 10 11 12 20 21 30 33", "12 21 33"),
}


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def bit(word, i):
    return (word >> i) & 1


def ends(i):
    return i // 4, 4 + i % 4


# Build all tables directly from the hidden reviewer and topic labels.
# Complementing all eight labels produces the same table.
TABLES = sorted({sum((row[r] != col[c]) << (4*r + c)
                     for r in range(4) for c in range(4))
                 for row in product((0, 1), repeat=4)
                 for col in product((0, 1), repeat=4)})


@cache
def identifiable(mask):
    """An XOR of vertex bits is known iff it touches each component evenly."""
    groups = [1 << k for k in range(8)]
    for i in CELLS:
        if bit(mask, i):
            r, c = ends(i)
            joined = groups[r] | groups[c]
            for j in range(8):
                if joined & (1 << j):
                    groups[j] = joined
    same = groups[0] == groups[4]
    marked = sum(1 << v for v in (0, 4, 1, 5))
    even = all((g & marked).bit_count() % 2 == 0 for g in set(groups))
    return int(same) | (int(even) << 1)


def survey():
    # Pairwise differences of permitted tables are exactly the permitted tables.
    changes_target = [w for w in TABLES if bit(w, TARGET)]
    changes_agreement = [w for w in TABLES if bit(w, TARGET) != bit(w, SOURCE)]
    counts = defaultdict(Counter)
    with open("distances.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("mask_hex", "target_distance", "agreement_distance"))
        for choice in range(1 << len(FREE)):
            mask = (1 << SOURCE) | sum(bit(choice, k) << i for k, i in enumerate(FREE))
            dt = min((mask & w).bit_count() for w in changes_target)
            da = min((mask & w).bit_count() for w in changes_agreement)
            writer.writerow((f"m{mask:04x}", dt, da))

            # For one wrong report, two possible worlds can differ in at most
            # two visible cells. Check all erasures up to that size independently.
            cells = [i for i in CELLS if bit(mask, i)]
            clean = identifiable(mask)
            robust = clean
            for i in cells:
                robust &= identifiable(mask ^ (1 << i))
            for i, j in combinations(cells, 2):
                robust &= identifiable(mask ^ (1 << i) ^ (1 << j))
            tally = counts[len(cells)]
            tally["layouts"] += 1
            for errors, flags in enumerate((clean, robust)):
                expected = int(dt > 2*errors) | (int(da > 2*errors) << 1)
                check(flags == expected, (mask, errors, flags, dt, da))
                for test in (1, 2, 3):
                    tally[errors, test] += int((flags & test) == test)
    check(sum(t["layouts"] for t in counts.values()) == 16384, "missing layout")
    print("cells layouts  clean_T clean_E clean_both  one_T one_E one_both")
    for n, tally in sorted(counts.items()):
        print(n, tally["layouts"], *(tally[e, k] for e in (0, 1) for k in (1, 2, 3)))


def consistent(equations):
    """Can the graph edges all equal the XOR of their endpoint colors?"""
    graph = [[] for _ in range(8)]
    for cell, value in equations:
        a, b = ends(cell)
        graph[a].append((b, value))
        graph[b].append((a, value))
    color = {}
    for root in range(8):
        if root in color:
            continue
        color[root] = 0
        stack = [root]
        while stack:
            node = stack.pop()
            for nxt, value in graph[node]:
                want = color[node] ^ value
                if nxt in color and color[nxt] != want:
                    return False
                if nxt not in color:
                    color[nxt] = want
                    stack.append(nxt)
    return True


def graph_answers(observed, errors):
    """Try omitting each potentially bad reading, never the latent constraint."""
    possible = set()
    for skip in ([None, *observed] if errors else [None]):
        edges = [(i, v) for i, v in observed.items() if i != skip]
        for s, t in product((0, 1), repeat=2):
            if consistent(edges + [(SOURCE, s), (TARGET, t)]):
                possible.add((s, t))
    return possible


def enumerate_answers(observed, errors):
    """Same observations, direct full-table enumeration by Hamming distance."""
    positions = sum(1 << i for i in observed)
    recorded = sum(value << i for i, value in observed.items())
    return {(bit(w, SOURCE), bit(w, TARGET)) for w in TABLES
            if ((w ^ recorded) & positions).bit_count() <= errors}


def majority(observed, middles):
    votes = []
    for middle in middles:
        r, c = divmod(middle, 4)
        votes.append(observed[c] ^ observed[middle] ^ observed[4*r])
    return int(sum(votes) >= 2)


def encode(pairs):
    return "|".join("SA"[a] + "SA"[b] for a, b in sorted(pairs)) or "invalid"


def trials():
    fields = ("valid", "invalid", "T_known", "E_known", "both", "T_only",
              "copy_wrong", "copy_overconfident", "vote_wrong", "vote_overconfident")
    print("\nlayout errors", *fields)
    total = 0
    with open("answers.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("layout", "observations", "clean", "one_error_allowed",
                         "copy_rule", "vote_rule"))
        for name, (positions, routes) in LAYOUTS.items():
            cells = [int(p, 4) for p in positions.split()]
            middles = [int(p, 4) for p in routes.split()]
            check(SOURCE in cells and TARGET not in cells and len(cells) == len(set(cells)), name)
            counts = [Counter(), Counter()]
            for replies in product((0, 1), repeat=len(cells)):
                observed = dict(zip(cells, replies))
                copy = observed[SOURCE]
                vote = majority(observed, middles)
                results = []
                for errors, tally in enumerate(counts):
                    possible = graph_answers(observed, errors)
                    oracle = enumerate_answers(observed, errors)
                    check(possible == oracle, (name, replies, errors, possible, oracle))
                    results.append(encode(possible))
                    total += 1
                    if not possible:
                        tally["invalid"] += 1
                        continue
                    support = {not t for s, t in possible}
                    reuse = {s == t for s, t in possible}
                    tally["valid"] += 1
                    tally["T_known"] += len(support) == 1
                    tally["E_known"] += len(reuse) == 1
                    tally["both"] += len(possible) == 1
                    tally["T_only"] += len(support) == 1 and len(reuse) > 1
                    for label, rule in (("copy", copy), ("vote", vote)):
                        tally[label + "_wrong"] += (not rule) not in support
                        tally[label + "_overconfident"] += len(support) > 1
                    # An arbitrary target exception preserves every observation.
                    # Check by changing only the held-out entry of a fitting table.
                    witness = next(w for w in TABLES if sum(bit(w, i) != v for i, v in
                                   observed.items()) <= errors)
                    other = witness ^ (1 << TARGET)
                    check(all(bit(witness, i) == bit(other, i) for i in observed)
                          and bit(witness, SOURCE) == bit(other, SOURCE)
                          and bit(witness, TARGET) != bit(other, TARGET), (name, replies))
                writer.writerow((name, "".join("SA"[v] for v in replies),
                                 *results, "SA"[copy], "SA"[vote]))
            for errors, tally in enumerate(counts):
                print(name, errors, *(tally[k] for k in fields))
    check(total == 4096, total)
    print("\nChecked", total, "transcript/error pairs against enumeration.")


if __name__ == "__main__":
    check(len(TABLES) == 128, "table count")
    survey()
    trials()

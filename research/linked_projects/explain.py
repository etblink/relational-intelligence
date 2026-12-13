"""Remove the specific source restriction. Test all binary four-by-four parents."""
from collections import Counter
from itertools import combinations, permutations, product
from reference import bits, render, read, ARCHIVE, maps, join, location


def reorder(rows):
    return {render(rows, rr, cc) for rr in permutations(range(3))
            for cc in permutations(range(len(rows[0])))}


def run():
    reports = [351, 95, 143]
    targets = (54, 55)
    history = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    for n, examples in ((3, reports), (4, targets)):
        old = join(maps(t, n) for t in history)
        if any(old >> y & 1 for y in examples):
            raise ValueError("historical exception")
    patterns = [reorder(bits(b, 3, 3)) for b in reports]
    # Remove repeated profiles from each proposed completion.
    yes = reorder([[1, 1, 0], [1, 0, 0], [0, 0, 0]])
    no = reorder(bits(54, 4, 4)[:3])
    choose = list(combinations(range(4), 3))
    tally, example = Counter(), {}
    for x in range(65536):
        r = bits(x, 4, 4)
        sums = set(map(sum, r))
        opposite = {0, 4} <= sums
        witness = any(len(set(zip(a, b))) == 4 for a, b in combinations(r, 2))
        cuts = {render(r, a, b) for a, b in product(choose, repeat=2)}
        matched = sum(bool(cuts & p) for p in patterns)
        s = matched >= 2 and any(render(r, a, range(4)) in no for a in choose)
        a = matched >= 2 and bool(cuts & yes)
        if s != (opposite and witness) or (s and matched != 3):
            raise ValueError((x, matched, opposite, witness, s))
        for case, enabled in (("all", True), ("no_opposites", not opposite),
                              ("coverage", witness), ("coverage_no_opposites", witness and not opposite)):
            if enabled:
                tally[case, "population"] += 1
                tally[case, "S"] += s
                tally[case, "A"] += a
                tally[case, "both"] += s and a
        if s:
            example.setdefault("S", x)
        if a and not opposite and witness and matched == 3:
            example.setdefault("A", x)
    print("tested every parent", sorted(tally.items()))
    for label, x in sorted(example.items()):
        print(label, f"m{x:04x}", "maps for the three reports and target")
        for n, y in ((3, 351), (3, 95), (3, 143), (4, 54 + (label == "A"))):
            print(y, location(bits(x, 4, 4), n, y))

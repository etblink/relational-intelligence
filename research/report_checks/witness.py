"""A specific relationship can be invariant while the named pair varies."""
from itertools import combinations
from check_retention import prior_facts
from panels import COPY, CONVENTION, check, code
from replay import regular

PAIRS = list(combinations(range(4), 2))


def witnesses(word):
    mask = 0
    for k, (i, j) in enumerate(PAIRS):
        pairs = {((word >> (4*i+t)) & 1, (word >> (4*j+t)) & 1) for t in range(4)}
        if len(pairs) == 4:
            mask |= 1 << k
    return mask


def run():
    names, licenses = prior_facts()
    target = 1 << names.index("AASS/ASAS")
    pairmask = [witnesses(x) for x in range(65536)]
    complete_pairs = sum(1 << k for k, (i, j) in enumerate(PAIRS) if i and j)
    recorded = set()
    fixed = 0
    for y in range(0, 65536, 2):
        claim = licenses[y]
        shared = pairmask[y] & pairmask[y | 1]
        for r in CONVENTION:
            for t in COPY:
                x = y ^ r ^ t
                claim &= licenses[x]
                shared &= pairmask[x] & pairmask[x | 1]
        prediction = (pairmask[y] & complete_pairs) == complete_pairs
        check(claim == (target if prediction else 0), ("characterization", code(y)))
        if prediction:
            recorded.add(y)
            fixed += bool(shared)
    print("panels", len(recorded), "fixed pair guaranteed", fixed, flush=True)

    codes = [sum(CONVENTION[i+1] for i in range(4) if m >> i & 1) for m in range(16)]
    one_row = {0}
    for r in CONVENTION[1:]:
        s = r
        while s:
            one_row.add(s)
            s = (s-1) & r
    two_rows = [a+b for a, b in combinations(COPY[1:], 2)
                if (a.bit_length()-1)//4 != (b.bit_length()-1)//4]
    print("allowed within-row masks", len(one_row), "split masks", len(two_rows))
    verified = 0
    for y in recorded:
        for c in codes:
            for flip in one_row:
                for h in (0, 1):
                    x = y ^ c ^ flip ^ h
                    check(pairmask[x] & complete_pairs, ("lost pair", code(x)))
                    verified += 1
    print("one-row stress settings with a surviving pair", verified)

    for label, channel in (("none", [0]), ("single_or_none", CONVENTION), ("any", codes)):
        lost, fits = set(), set()
        witness = {}
        for y in sorted(recorded):
            for c in channel:
                for flip in two_rows:
                    for h in (0, 1):
                        x = y ^ c ^ flip ^ h
                        if not pairmask[x]:
                            lost.add(y)
                            case = (code(y), code(c), code(flip), h, code(x))
                            witness.setdefault("lost", case)
                            if regular(x):
                                fits.add(y)
                                witness.setdefault("fits", case)
        print("conventions", label, "lost on some completion", len(lost),
              "can fit P", len(fits), witness)


if __name__ == "__main__":
    run()

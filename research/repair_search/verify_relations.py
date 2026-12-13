"""Construct unrestricted worlds and check a sharp size example."""
from itertools import product
from enumerate_repairs import bits, read, require
from reference import parents, render

B, C, D = 10, 84, 239
Y = 0x12de


def unrestricted(signature, answer):
    # Start with Y. Give every unrelated coordinate a new slot.
    axes = []
    for axis in range(2):
        ids = [list(range(4))]
        next_id = 4
        for k in signature[3*axis:3*axis+3]:
            seq = []
            for v in "012":
                if k == v:
                    seq.append(0)
                else:
                    seq.append(next_id)
                    next_id += 1
            ids.append(seq)
        ids.append(list(range(next_id, next_id+4)))
        axes.append(ids)
    rr, cc = axes
    shape = rr[-1][-1]+1, cc[-1][-1]+1
    p = [[None]*shape[1] for i in range(shape[0])]
    targets = (Y+answer, B, C, D, 0x3560)
    for r, c, x in zip(rr, cc, targets):
        for k, (i, j) in enumerate(product(r, c)):
            v = x >> k & 1
            if p[i][j] is not None and p[i][j] != v:
                return False
            p[i][j] = v
    # Give each original row and column a distinct identity pattern
    # outside the projects. New rows and columns are distinct too.
    h, w = shape
    result = [[int(v or 0) for v in row]+[int(i == j) for j in range(h)]
              for i, row in enumerate(p)]
    result.extend([int(i == j) for j in range(w)]+[1]*h for i in range(w))
    require(len(set(map(tuple, result))) == len(set(zip(*result))) == h+w, "profiles")
    require(all(render(result, r, c) == x for r, c, x in zip(rr, cc, targets)), "construction")
    return True


def run():
    panel = [bits(x, 3, 3) for x in (B, C, D)]
    counts = [0]*4
    for s in product("-012", repeat=6):
        valid = 0
        for a in range(2):
            ok = unrestricted(s, a)
            require(ok == all("-" in (r, c) or p[int(r)][int(c)] == a
                              for p, r, c in zip(panel, s[:3], s[3:])), "unbounded")
            valid += int(ok) << a
        counts[valid] += 1
    print("unrestricted, neither S A both", counts)
    matches = read("matches.csv")
    require({r["answer"] for r in matches if r["matches"][0] == "2"
             and r["matches"][2] == "0"} == {"S"}, "double link")
    # Follow up the two row matches to B2 and D0 from the relation search.
    source = list(parents())[21]
    for a in range(2):
        rows = ("AAAASS", "AASSAS", "ASASSA", "ASSSAA")
        p = [[int(c == "A") for c in s] for s in rows]
        if a:
            for i, r in enumerate(p):
                r.append(r[1] ^ int(i == 3))
        for i, j, x in [("213", "123", B), ("012", "543", C), ("312", "054", D),
                        ("3120", "6544" if a else "1544", Y+a), ("1213", "4523",
                         render(source, range(4), range(4)))]:
            require(render(p, list(map(int, i)), list(map(int, j))) == x, (i, j))
        print("B2 = D0 = Y0", len(p), len(p[0]), "SA"[a], "/".join(
              "".join("SA"[x] for x in row) for row in p))
    # With four rows and six columns the three A columns of the shared
    # reviewer must be D's columns under answer A. Y uses each of them.
    # D needs two distinct rows with two As there.
    rows = bits(Y+1, 4, 4)
    require(len(set(map(tuple, rows))) == 4 and len(set(zip(*rows))) == 3, "Y profiles")
    reduced = list(zip(*dict.fromkeys(zip(*rows))))
    require(sum(sum(r) == 2 for r in reduced) == 1 and
            sum(sum(r) == 2 for r in panel[2]) == 2, "row counts")
    print("A impossible below 28 cells under the double link by row counts")

"""Reference by labelled maps, all partitions, and all 2^18 authoritative pairs."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linked_projects"))
from reference import parents, maps, join, ARCHIVE, read, bits
from images import write

PROJECTS = "BCDY"
WIDTH = 1 << 18
EVERY = (1 << WIDTH)-1
HIGH = [(EVERY // ((1 << (1 << j))+1)) << (1 << j) for j in range(18)]


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def partitions(names):
    if not names:
        yield ()
        return
    for p in partitions(names[1:]):
        yield (names[0], *p)
        for i, g in enumerate(p):
            yield tuple(sorted((names[0]+g, *p[:i], *p[i+1:])))


def domains():
    archive = [bits(int(row["pass_bits"]), int(row["rows"]), int(row["columns"]))
               for row in read(ARCHIVE)]
    p3, p4 = [join(maps(t, n) for t in archive) for n in (3, 4)]
    small, y = [], []
    for parent in parents():
        small.append(maps(parent, 3) | p3)
        y.append(((maps(parent, 4) | p4) >> 0x12de) & 3)
    return small, y


def build(small, y):
    # For each block, construct its actual pairs indexed by (C xor 84)
    # in low bits and (D xor 239) in high bits.
    columns = [sum(1 << dx for dx in range(512) if m >> (84 ^ dx) & 1) for m in small]
    matrices = {}
    for size in range(1, 5):
        for group in combinations(PROJECTS, size):
            for label in (0, 1):
                possible = [i for i, m in enumerate(small) if ("B" not in group or m >> 10 & 1)
                            and ("Y" not in group or y[i] >> label & 1)]
                data = bytearray()
                for dy in range(512):
                    mask = 0
                    for i in possible:
                        if "D" not in group or small[i] >> (dy ^ 239) & 1:
                            mask |= columns[i] if "C" in group else (1 << 512)-1
                    data.extend(mask.to_bytes(64, "little"))
                matrices["".join(group), label] = int.from_bytes(data, "little")
    return matrices


def word(v):
    return {j for j in range(18) if v >> j & 1}


def verify(group, scope, label, assignment, small, y, c, d):
    if assignment == "-":
        return
    slots = list(map(int, assignment.split()))
    require(len(group) == len(slots), "witness size")
    for g, i in zip(group, slots):
        for k, x in (("B", 10), ("C", c), ("D", d)):
            if k in g:
                require((small[i] >> x) & 1, (scope, g, k, x))
        if "Y" in g:
            require((y[i] >> label) & 1, "target witness")


def run():
    small, y = domains()
    block = build(small, y)
    raw = {}
    for p in sorted(partitions(PROJECTS), key=len):
        panels = []
        for a in (0, 1):
            m = EVERY
            for g in p:
                m &= block[g, a]
            panels.append(m)
        raw[p] = panels
    require(len(raw) == 15, "partitions")
    published = {}
    for r in read("repairs.csv"):
        p, scope = tuple(r["groups"].split("/")), r["scope"]
        c, d = int(r["C"]), int(r["D"])
        x = (c ^ 84) | (d ^ 239) << 9
        pos = {9*"CD".index(k[0])+3*int(k[1])+int(k[2]) for k in r["positions"].split()}
        require(pos == word(x) and len(pos) == int(r["flips"]), r)
        for a, key in enumerate(("S", "A")):
            verify(p, scope, a, r[key+"_parents"], small, y, c, d)
            can = bool(raw[p][a] >> x & 1) and scope in ("clean", "visible", key)
            require(can == (r[key+"_parents"] != "-"), "answer set")
        require((scope, p, x) not in published, "duplicate")
        published[scope, p, x] = True

    for scope in ("clean", "visible", "S", "A"):
        upwards, count = {}, 0
        minima = [19]*4
        for p, (s, a) in raw.items():
            data = {"clean": (s | a) & 1, "visible": s | a, "S": s, "A": a}[scope]
            up, strict = data, 0
            for j in range(18):
                added = (up << (1 << j)) & HIGH[j]
                strict |= added
                up |= added
            for q, sup in upwards.items():
                if all(any(set(g) <= set(h) for h in q) for g in p):
                    strict |= sup
            upwards[p] = up
            minimal = data & ~strict
            while minimal:
                v = (minimal & -minimal).bit_length()-1
                minimal &= minimal-1
                require((scope, p, v) in published, (scope, p, v))
                count += 1
                for k in range(len(p)-1, 4):
                    minima[k] = min(minima[k], v.bit_count())
        require(count == sum(k[0] == scope for k in published), scope)
        table = [int(r["least_flips"]) for r in read("frontier.csv") if r["scope"] == scope]
        require(table == [v if v < 19 else -1 for v in minima], "frontier")
        print(scope, "all repairs and witnesses agree", count, table, flush=True)

    frozen = {x for scope, _, x in published if scope == "visible"}
    frozen_one = {x for scope, p, x in published if scope == "visible" and len(p) == 1}
    one = (raw[("BCDY",)][0] | raw[("BCDY",)][1]).to_bytes(WIDTH//8, "little")
    outcomes = Counter()
    for x in range(WIDTH):
        ok = one[x//8] >> (x%8) & 1
        outcomes[x.bit_count(), "one" if ok else "split"] += 1
        outcomes[x.bit_count(), "frozen"] += int(x in frozen)
    write("copies.csv", "errors one_fits split_required any_frozen_match",
          ((k, *(outcomes[k, f] for f in ("one", "split", "frozen"))) for k in range(19)))
    print("copy masks with a listed repair", len(frozen), "including one-parent", len(frozen_one))
    print("one parent fits", sum(outcomes[k, "one"] for k in range(19)))
    print("smallest uncovered one-parent mask", min((x.bit_count(), x) for x in range(WIDTH)
          if one[x//8] >> (x%8) & 1 and x not in frozen))

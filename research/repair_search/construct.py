"""Build a common parent by extending the rows and columns forced by Y."""
from itertools import combinations, permutations, product
from repairs import core, table, check, supports, write
from images import catalog

PROJECTS = tuple(table(x, 3, 3) for x in (10, 84, 239))
TARGETS = (table(0x12de), table(0x12df))


def extend(seed, h, w):
    # Any embedding of Y gives us this rectangle after a relabelling.
    # Duplicate profiles in intermediate rectangles may diverge later.
    r, s = len(seed), len(seed[0])
    for extra in product(("".join(t) for t in product("SA", repeat=s)), repeat=h-r):
        for right in product(("".join(t) for t in product("SA", repeat=w-s)), repeat=h):
            yield tuple(a+b for a, b in zip(seed + extra, right))


def contains(rows, targets):
    left = set(targets)
    for rr in combinations(rows, 3):
        for cc in combinations(range(len(rows[0])), 3):
            part = tuple("".join(r[j] for j in cc) for r in rr)
            left.discard(core(part))
            if not left:
                return True
    return False


def build(y):
    seed = core(y)
    check((len(seed), len(seed[0])) == (4, 3), "target profiles")
    need = {core(p) for p in PROJECTS}
    check(all(len(t) == len(t[0]) == 3 for t in need), "small profiles")
    found = {}
    for h in range(4, 6):
        for w in range(3, 6):
            if any(r <= h and s <= w for r, s in found):
                continue
            success = set()
            total = 0
            for t in extend(seed, h, w):
                total += 1
                if contains(t, need):
                    success.add(core(t))
            print("/".join(seed), h, w, "extensions", total, "distinct fits", len(success))
            if success:
                found[h, w] = sorted(success)
    return found


def location(parent, requested):
    for cols in product(range(len(parent[0])), repeat=len(requested[0])):
        selected = ["".join(r[j] for j in cols) for r in parent]
        if all(row in selected for row in requested):
            rows = [selected.index(r) for r in requested]
            return "".join(map(str, rows)), "".join(map(str, cols))
    raise ValueError("no map")


def nearest(p):
    # Relabel both axes of a 4x4 candidate to best explain the external
    # source report. Allow its hidden bit and at most one row reversal.
    if len(p) != 4 or len(p[0]) != 4:
        return "-", "-", "-", "-"
    def scores():
        for rr, cc in product(permutations(range(4)), repeat=2):
            x = sum((p[i][j] == "A") << k for k, (i, j) in enumerate(product(rr, cc)))
            for r in range(5):
                reversal = 15 << (4*r) if r < 4 else 0
                d = (x ^ reversal ^ 0x3560) & 65534
                yield d.bit_count(), f"{x:04x}", r if r < 4 else "-", f"{d:04x}"
    return min(scores())


def pairs():
    small, y = supports()
    for i, j in combinations(range(160), 2):
        selected = 1 << i | 1 << j
        if all(selected & small[x] for x in (10, 84, 239)):
            for a, choices in enumerate(y):
                if choices & selected:
                    yield i, j, a


def run():
    past, _, _ = catalog()
    check(all(core(t) not in past for t in PROJECTS+TARGETS), "historical project")
    fits, maps = [], []
    for a, y in enumerate(TARGETS):
        for (h, w), parents in build(y).items():
            for p in parents:
                check(len(p) == h and len(p[0]) == w, "nonminimal")
                key = "/".join(p)
                fits.append(("SA"[a], h, w, key, *nearest(p)))
                for k, t in zip("BCDY", PROJECTS+(y,)):
                    maps.append(("SA"[a], key, k, *location(p, t)))
    write("tables.csv", "answer height width table errors relabelled reversed_row error_mask", fits)
    write("selections.csv", "answer table project rows columns", maps)
    old = list(pairs())
    write("pairs.csv", "first second answer", ((i, j, "SA"[a]) for i, j, a in old))
    print("minimal tables by answer", [sum(f[0] == a for f in fits) for a in "SA"])
    print("catalog pairs by answer", [sum(k == a for _, _, k in old) for a in range(2)])

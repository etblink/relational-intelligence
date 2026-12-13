"""Direct enumeration of pairs of candidate parents, grouped by history."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from reference import ARCHIVE, bits, join, maps, read, render, swap


def require(ok, where):
    if not ok:
        raise ValueError(where)


def reports():
    seen = {}
    for r in read("classes.csv"):
        z, x = (int(r[k][1:], 16) for k in ("representative", "report"))
        rows = bits(x, 4, 4)
        require(x not in seen and all(len(set(zip(rows[i], rows[j]))) == 4
                                     for i, j in ((1, 2), (1, 3), (2, 3))), x)
        rr = [(0,)+p for p in permutations((1, 2, 3))]
        flip = int(r["exchanged"])
        require(any(render(rows, a, b) ^ (65534*flip) == z for a, b in product(rr, repeat=2)), x)
        seen[x] = z, flip
    require(len(seen) == 384, "coverage")
    return Counter(seen.values())


@lru_cache(None)
def masks(rows):
    return maps(rows, 3), maps(rows, 4)


def catalogs(z, p3, p4, keys):
    for r, e, answer in product(range(5), range(16), range(2)):
        x = bits(z, 4, 4)
        if r:
            x[r-1] = [1-v for v in x[r-1]]
        if e:
            x[e//4][e%4] ^= 1
        x[0][0] = answer
        u, v = masks(tuple(sorted(map(tuple, x))))
        yield sum(1 << i for i, b in enumerate(keys) if (u | p3) >> b & 1), v | p4


def exact(items, label):
    result = [0]*4096
    for e, v in items:
        result[e] |= v
    if label:
        cover = None
        for i, j in combinations_with_replacement(range(160), 2):
            h = items[i][0] | items[j][0]
            result[h] |= items[i][1] | items[j][1]
            if h == 4095 and cover is None:
                cover = (i, j)
        require(cover, "full cover")
        print(label, "all twelve covered by", *cover)
    for j in range(12):
        for h in range(4096):
            if h & (1 << j):
                result[h ^ (1 << j)] |= result[h]
    return result


def loose(a):
    return [a[0]] + [join(a[h ^ (1 << i)] for i in range(12) if (h >> i) & 1) for h in range(1, 4096)]


def measure(one, two, r):
    initial = one[0] & swap(one[0])
    gains1 = gains2 = new = unresolved = 0
    sizes = []
    for h, (u, v) in enumerate(zip(one, two)):
        n = (initial & v & ~swap(v)).bit_count()
        gains1 += (initial & u & ~swap(u)).bit_count()
        gains2 += n
        if n:
            sizes.append(h.bit_count())
            require(not u, "spare slot")
        if v and not u:
            new += 1
            unresolved += bool(initial & v & swap(v))
    values = (initial.bit_count()//2, sum(map(bool, one)), new, two.count(0), gains1,
              gains2, len(sizes), unresolved, min(sizes, default=0))
    require(tuple(map(int, list(r.values())[3:])) == values, (r, values))


def run(batch):
    classes = reports()
    history = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    p3, p4 = [join(maps(t, n) for t in history) for n in (3, 4)]
    keys = [int(r["code"]) for r in read("patterns.csv")]
    rows = read("parents.csv")
    fixed = Counter()
    require(len(rows) == 20 and batch in (0, 1), "batch")
    for r in rows[batch*10:batch*10+10:2]:
        label = r["representative"]
        z = int(label[1:], 16)
        require(classes[z, 0]+classes[z, 1] == int(r["multiplicity"]), label)
        items = list(catalogs(z, p3, p4, keys))
        one, two = exact(items, None), exact(items, label)
        for t in range(2):
            if t:
                one, two = loose(one), loose(two)
            rec = next(v for v in rows if v["representative"] == label and int(v["budget"]) == t)
            measure(one, two, rec)
            for flip in range(2):
                for count, data in enumerate((one, two), 1):
                    # Complemented patterns 0, 1 and 2 up to independent reordering.
                    complement = [next(i for i, b in enumerate(keys)
                                  if maps(bits(b, 3, 3), 3) >> (511 ^ a) & 1) for a in keys[:3]]
                    h = sum(1 << i for i in complement) if flip else 7
                    val = sum(1 << k for k in (0, 1) if data[h] >> ((54+k) ^ (flip*65535)) & 1)
                    fixed[t, count, ("conflict", "S", "A", "ambiguous")[val]] += classes[z, flip]
            if z == 0x3560:
                ids, y = (([0, 10], 0x12e), ([0, 2, 10, 11], 0x136e))[t]
                h = sum(1 << j for j in ids)
                matches = [(a, b) for a, b in combinations_with_replacement(range(160), 2)
                           if (h & ~(items[a][0] | items[b][0])).bit_count() <= t]
                totals = [sum((items[a][1] | items[b][1]) >> k & 1 for a, b in matches)
                          for k in (y, y+1)]
                print("example", t, "pairs", len(matches), "S, A", totals)
        del one, two
    print("batch", batch, "all rows agree")
    print("fixed example", sorted(fixed.items()))

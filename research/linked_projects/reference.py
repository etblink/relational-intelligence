"""Separate calculation by labelled maps and bit sets of complete targets."""
import csv
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

EVEN = ((1 << 65536)-1)//3
ARCHIVE = Path(__file__).resolve().parents[1] / "decision_inquiry" / "archive.csv"


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def bits(x, h, w):
    return [[(x >> (i*w+j)) & 1 for j in range(w)] for i in range(h)]


def parents():
    for r in [-1, 0, 1, 2, 3]:
        for e in range(16):
            for answer in (0, 1):
                rows = bits(0x3560, 4, 4)
                for i, j in product(range(4), repeat=2):
                    rows[i][j] ^= int(i == r) ^ int(4*i+j == e)
                rows[0][0] = answer
                yield rows


def render(rows, rr, cc):
    return sum(rows[i][j] << k for k, (i, j) in enumerate(product(rr, cc)))


def maps(rows, n):
    # Each bit of the result names an entire labelled target.
    buf = bytearray(1 << (n*n-3))
    for cols in product(range(len(rows[0])), repeat=n):
        words = {sum(row[j] << k for k, j in enumerate(cols)) for row in rows}
        for seq in product(words, repeat=n):
            v = seq[0] | seq[1] << n | seq[2] << (2*n)
            if n == 4:
                v |= seq[3] << 12
            buf[v//8] |= 1 << (v % 8)
    return int.from_bytes(buf, "little")


def join(values):
    result = 0
    for v in values:
        result |= v
    return result


def swap(v):
    return ((v & EVEN) << 1) | ((v >> 1) & EVEN)


def score(actual, pred):
    alt = swap(pred)
    return [(actual & k).bit_count() for k in
            (pred & ~alt, alt & ~pred, pred & alt, ~(pred | alt))]


def location(parent, n, target):
    for rr in product(range(4), repeat=n):
        for cc in product(range(4), repeat=n):
            if render(parent, rr, cc) == target:
                return rr, cc
    raise ValueError("missing example")


def check_support(small, large, p3, p4, t3, t4):
    records = read("images.csv")
    for size, data, past, template in ((3, small, p3, t3), (4, large, p4, t4)):
        # Reorder the membership matrix by reading each target's column.
        n = 1 << (size*size)
        actual, reported = Counter(), Counter()
        masks = [0]*n
        for i, val in enumerate(data):
            flag = 1 << i
            for byte, v in enumerate(val.to_bytes(n//8, "little")):
                while v:
                    masks[8*byte+(v & -v).bit_length()-1] |= flag
                    v &= v-1
        for y, mask in enumerate(masks):
            actual[(past >> y & 1, template >> y & 1, mask)] += 1
        for row in records:
            reported[(int(row["past"]), int(row["template"]), int(row["sources_hex"], 16))] += int(row[f"size{size}"])
        if actual != reported:
            raise ValueError("image support")


def check_sizes():
    # A bridge making a difference has three distinct rows and columns.
    # To test containment in Y, delete one row and column in all 16 ways.
    reps = {}
    for b in range(512):
        if b not in reps:
            for rr, cc in product(permutations(range(3)), repeat=2):
                reps[render(bits(b, 3, 3), rr, cc)] = b
    has = {k: bytearray(8192) for k in set(reps.values())}
    smaller, narrow = bytearray(8192), bytearray(8192)
    choose = list(combinations(range(4), 3))
    for y in range(65536):
        rows = bits(y, 4, 4)
        fewer_cols = len(set(zip(*rows))) < 4
        if fewer_cols:
            narrow[y//8] |= 1 << (y % 8)
        if fewer_cols or len(set(map(tuple, rows))) < 4:
            smaller[y//8] |= 1 << (y % 8)
        for rr, cc in product(choose, repeat=2):
            has[reps[render(rows, rr, cc)]][y//8] |= 1 << (y % 8)
    return (reps, {b: int.from_bytes(v, "little") for b, v in has.items()},
            int.from_bytes(smaller, "little"), int.from_bytes(narrow, "little"))


def run():
    src = list(parents())
    history = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    p3, p4 = [join(maps(t, n) for t in history) for n in (3, 4)]
    t3, t4 = [maps([[1, 1, 0, 0], [1, 0, 1, 0]], n) for n in (3, 4)]
    small, large = [[maps(t, n) for t in src] for n in (3, 4)]
    check_support(small, large, p3, p4, t3, t4)
    print("membership counts for both dimensions agree", flush=True)
    pool = join(large) | p4
    reps, contains, smaller, narrow = check_sizes()
    totals, gains, updates, shift = {}, Counter(), Counter(), Counter()
    for b in range(512):
        cond = [(v | p4) if ((u | p3) >> b) & 1 else 0 for u, v in zip(small, large)]
        if not any(cond):
            continue
        linked = join(cond)
        controls = dict(archive=p4, template=p4 | t4, trust=cond[0] | cond[1], pool=pool, linked=linked)
        for name, pred in controls.items():
            prior = totals.get(name, [0]*4)
            totals[name] = [x+y for x, y in zip(prior, score(linked, pred))]
        gain = linked & ~swap(linked) & swap(pool)
        gains["total"] += gain.bit_count()
        gains["historical_target"] += (gain & p4).bit_count()
        if gain:
            if (p3 >> b) & 1:
                raise ValueError("informative historical bridge")
            new = gain & ~p4
            forward = new & maps(bits(b, 3, 3), 4)
            reverse = new & ~forward & contains[reps[b]]
            different = new & ~forward & ~reverse
            gains["target_from_bridge"] += forward.bit_count()
            gains["bridge_from_target"] += reverse.bit_count()
            gains["incomparable"] += different.bit_count()
            gains["smaller"] += (different & smaller).bit_count()
            gains["fewer_columns"] += (different & narrow).bit_count()
        for i in range(0, 160, 2):
            true = cond[i] | cond[i+1]
            if not true:
                continue
            c, w, a, f = score(true, linked)
            if w or f:
                raise ValueError("lost decision")
            amb = (true & swap(true)).bit_count()
            updates.update(preserved=c, resolved=a-amb, ambiguous=amb, triples=c+a)
        shift["full_pairs"] += pool.bit_count()
        outside = pool & ~linked
        silent = outside & swap(linked)
        detected = outside & ~swap(linked)
        if swap(gain) != silent:
            raise ValueError("unpaired loss")
        shift["wrong"] += silent.bit_count()
        shift["conflict"] += detected.bit_count()
        shift["visible_conflicts"] += ((detected | swap(detected)) & EVEN).bit_count()

    for row in read("scores.csv"):
        if totals[row["policy"]] != [int(row[k]) for k in ("correct", "wrong", "ambiguous", "conflict")]:
            raise ValueError(row)
    print("all five policies match")
    print("gains", sorted(gains.items()))
    print("correction", sorted(updates.items()))
    print("independent sources", sorted(shift.items()))
    for i, n, y in ((11, 3, 10), (11, 4, 0x12ee), (54, 4, 0x12ef)):
        print("map", i, n, f"{y:04x}", location(src[i], n, y))

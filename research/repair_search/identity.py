"""Literal labelled tests of the additional projects and a fixed-parent ambiguity."""
from collections import Counter
from itertools import combinations, product
from enumerate_repairs import ARCHIVE, bits, join, maps, parents, read, require, write
from reference import render


def location_match(p):
    # Keep the last three rows and all four column assignments identical.
    target = bits(0x12de, 4, 4)
    for cc in product(range(len(p[0])), repeat=4):
        rows = [[r[j] for j in cc] for r in p]
        if all(t in rows for t in target) and [1, 1, 1, 1] in rows:
            rr = [rows.index(t) for t in target]
            a = [rows.index([1, 1, 1, 1]), *rr[1:]]
            require(render(p, rr, cc) == 0x12de and render(p, a, cc) == 0x12df, "alignment")
            return tuple("".join(map(str, v)) for v in (rr, a, cc))


def combine(pool):
    return tuple(join(v[i] for v in pool) for i in (0, 1))


def run():
    archive = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    p3, p4 = [join(maps(x, n) for x in archive) for n in (3, 4)]
    original = list(parents())
    codes = [render(t, range(4), range(4)) for t in original]
    require(all(len(set(zip(*p))) == 4 for p in original), "three-column sample")
    catalog = [(p3 | maps(t, 3), p4 | maps(t, 4)) for t in original]
    pairs = set()
    for i, j in combinations(range(len(catalog)), 2):
        v, w = combine([catalog[i], catalog[j]])
        if all(v >> x & 1 for x in (10, 84, 239)):
            for a in range(2):
                if w >> (0x12de+a) & 1:
                    pairs.add((i, j, "SA"[a]))
    require(pairs == {(int(r["first"]), int(r["second"]), r["answer"]) for r in read("pairs.csv")}, "pairs")
    old = combine([catalog[i] for i, j, a in pairs] + [catalog[j] for i, j, a in pairs])
    records = read("minimal.csv")
    data = {}
    matched, sizes = [], Counter()
    samples = {(r["answer"], r["table"]): r for r in read("sample.csv")}
    groups = {g: set() for g in ("A", "S", "A20", "A_sample", "S_sample", "A20_sample", "shared7")}
    any_answer = {"A": set(), "S": set()}
    for r in records:
        key, a = r["table"], r["answer"]
        p = [[int(c == "A") for c in row] for row in key.split("/")]
        h, w = len(p), len(p[0])
        if key not in data:
            data[key] = (maps(p, 3) | p3, maps(p, 4) | p4)
        small, large = data[key]
        require(all(small >> x & 1 for x in [10, 84, 239]) and large >> (0x12de+(a == "A")) & 1, key)
        hits = [i for i, c in enumerate(codes) if large >> c & 1 and not p4 >> c & 1]
        require(all(not p4 >> c & 1 for c in codes), "archive overlaps samples")
        sample = samples[a, key]
        require(len(hits) == int(sample["choices"]), key)
        groups[a].add(key)
        if h*w == 20:
            groups["A20"].add(key)
        if hits:
            require(render(p, list(map(int, sample["rows"])), list(map(int, sample["columns"])))
                    == codes[int(sample["source"])], "sample witness")
            groups[a+"_sample"].add(key)
            if h*w == 20:
                groups["A20_sample"].add(key)
            for k in "SA":
                if large >> (0x12de+(k == "A")) & 1:
                    any_answer[k].add(key)
            if a == "S":
                sizes[h, w, "S"] += 1
                if large >> 0x12df & 1:
                    sizes[h, w, "both"] += 1
                    m = location_match(p)
                    if m:
                        sizes[h, w, "aligned"] += 1
                        matched.append((h*w, h, w, key, *m))
    for r in read("all_maps.csv"):
        p = [[int(c == "A") for c in row] for row in r["table"].split("/")]
        x = render(p, list(map(int, r["rows"])), list(map(int, r["columns"])))
        require(x == [10, 84, 239, 0x12de+(r["answer"] == "A")]["BCDY".index(r["project"])], "map")
    groups["shared7"] = groups["S"] & groups["A"]
    profiles = {k: combine([data[t] for t in group]) for k, group in groups.items()}
    profiles["pair"] = old
    for r in read("patterns.csv"):
        for k, v in profiles.items():
            for n, m in zip((3, 4), v):
                if r["min"+str(n)] != "-":
                    require(m >> int(r["min"+str(n)]) & 1 == int(r[k]), (k, r))
    for r in read("contrasts.csv"):
        l, z = (profiles[r[k]] for k in ("possible", "excluded"))
        for n, u, v in zip((3, 4), l, z):
            diff = u & ~v
            require(diff.bit_count() == int(r["n"+str(n)]), r)
            if diff:
                require((diff & -diff).bit_length()-1 == int(r["example"+str(n)]), r)
                if n == 3:
                    require(int(r["checks"]) == 9 and all(v >> (x ^ (1 << j)) & 1
                            for x in range(512) if diff >> x & 1 for j in range(9)), "partial separator")
    print("labelled maps agree for witnesses, samples, contrasts and minimum checks", flush=True)
    write("alignments.csv", "area height width table S_rows A_rows columns", sorted(matched))
    for h, w in sorted({(h, w) for h, w, _ in sizes}):
        print(h, w, "S, permits both, differs in one row", *(sizes[h, w, k] for k in ("S", "both", "aligned")))
    print("first matched parent", min(matched, default=None))
    counts = []
    for label, opts in (("per_answer", {k: groups[k+"_sample"] for k in "SA"}),
                        ("all_fits", any_answer)):
        for j, n in enumerate((3, 4)):
            s, a = [join(data[t][j] for t in opts[k]) for k in "SA"]
            a |= old[j]  # all compatible old pairs support A only
            values = ((s & ~a).bit_count(), (a & ~s).bit_count(), (s & a).bit_count(),
                      2**(n*n)-(s | a).bit_count())
            print(label, n, "S-only A-only both neither", *values)
            counts.append((label, n, len(opts["S"]), len(opts["A"]), *values))
    write("answers.csv", "rule size S_tables A_tables only_S only_A both neither", counts)

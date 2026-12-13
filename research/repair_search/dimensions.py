"""Cross-check by enumerating sets of binary row profiles at fixed width."""
from itertools import combinations, permutations, product
from enumerate_repairs import require, bits, read, write


def transpose(matrix):
    return tuple(zip(*matrix))


def required(matrix, width):
    # Remove equal columns. Each remaining column must have a different
    # location. Extend each observed row over all unused columns.
    cols = list(dict.fromkeys(transpose(matrix)))
    need = set(dict.fromkeys(transpose(cols)))
    options = set()
    for selected in permutations(range(width), len(cols)):
        extend = [[x for x in range(1 << width)
                   if tuple(x >> j & 1 for j in selected) == row] for row in need]
        options.update(tuple(sorted(t)) for t in product(*extend))
    return len(need), options


def as_rows(strings):
    return tuple(sorted(sum((c == "A") << i for i, c in enumerate(s)) for s in strings))


def decode(rows, width):
    return tuple("".join("SA"[r >> j & 1] for j in range(width)) for r in rows)


def orbits(fits, width):
    left = set(fits)
    result = set()
    while left:
        first = min(left)
        rows = decode(first, width)
        variants = set()
        for cc in permutations(range(width)):
            ordered = tuple(sorted("".join(r[j] for j in cc) for r in rows))
            variants.add(ordered)
            left.discard(as_rows(ordered))
        result.add(min(variants))
    return result


def smallest(matrices, width, limit, flipped=False):
    checks = [required(transpose(t) if flipped else t, width) for t in matrices]
    for h in range(max(k for k, _ in checks), limit+1):
        fit = set()
        for rows in combinations(range(1 << width), h):
            if all(any(t in options for t in combinations(rows, k)) for k, options in checks):
                fit.add(rows)
        if fit:
            print("transposed" if flipped else "direct", h, width, "labelled row sets", len(fit))
            representatives = orbits(fit, width)
            if flipped:
                transposed = {as_rows(transpose(t)) for t in representatives}
                representatives = orbits(transposed, h)
            return representatives
    return set()


def run():
    small = [bits(x, 3, 3) for x in (10, 84, 239)]
    results = []
    for i, ans in enumerate("SA"):
        matrices = [*small, bits(0x12de+i, 4, 4)]
        found = set()
        for w in (3, 4, 5):
            found.update(smallest(matrices, w, 5 if w == 5 else 2**w))
        found.update(smallest(matrices, 4, 16, True))
        def shape(p):
            return len(p), len(p[0])
        keep = {p for p in found if not any(shape(p) != shape(q) and len(q) <= len(p)
                                            and len(q[0]) <= len(p[0]) for q in found)}
        bounded = {p for p in keep if max(shape(p)) <= 5}
        records = [tuple(r["table"].split("/")) for r in read("tables.csv") if r["answer"] == ans]
        require(set(records) == bounded and len(records) == len(bounded), ans)
        print(ans, "all bounded optima agree")
        for h, w in sorted({shape(p) for p in keep}):
            cases = sorted(p for p in keep if shape(p) == (h, w))
            print(ans, h, w, "distinct", len(cases))
            results.extend((ans, h, w, "/".join(p)) for p in cases)
        seen = set()
        for r in read("selections.csv"):
            if r["answer"] != ans:
                continue
            p = tuple(r["table"].split("/"))
            k = "BCDY".index(r["project"])
            m = [[int(p[int(a)][int(b)] == "A") for b in r["columns"]] for a in r["rows"]]
            require(p in bounded and m == matrices[k], r)
            seen.add((p, k))
        require(len(seen) == 4*len(bounded), "map count")
    write("minimal.csv", "answer height width table", results)

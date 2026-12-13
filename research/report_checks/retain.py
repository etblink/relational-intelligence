"""Propose a specific minimal pattern only when every completion contains it."""
from collections import Counter
from itertools import permutations, product, combinations
from decide import schedule
from panels import CONVENTION, COPY, panels, history, covers, check, code, opposites, write


def word(x):
    return "".join("SA"[x >> i & 1] for i in range(16))


def reduced_examples():
    full = [word(x) for x in history(full=True)]
    possible, minimal = {}, {}
    for h, w in product(range(1, 5), repeat=2):
        known = {"".join(s[i*4:i*4+w] for i in range(h)) for s in full}
        possible[h, w] = known
        if len(known) == 1 << (h*w):
            continue
        check(min(h, w) >= 2, "unexpected unary exclusion")
        for v in product("SA", repeat=h*w):
            t = "".join(v)
            if t in known:
                continue
            if any(t[:i*w]+t[i*w+w:] not in possible[h-1, w] for i in range(h)):
                continue
            if any("".join(x for k, x in enumerate(t) if k % w != j) not in possible[h, w-1]
                   for j in range(w)):
                continue
            key = min("/".join(sorted("".join(t[i*w+j] for j in order) for i in range(h)))
                      for order in permutations(range(w)))
            minimal.setdefault((h, w), {})[t] = key
    return minimal


def licenses():
    minimal = reduced_examples()
    names = sorted({v for m in minimal.values() for v in m.values()})
    bits = {t: 1 << i for i, t in enumerate(names)}
    cuts = []
    for (h, w), patterns in minimal.items():
        lookup = {k: bits[v] for k, v in patterns.items()}
        for rows in combinations(range(4), h):
            for cols in combinations(range(4), w):
                cuts.append((tuple(4*i+j for i in rows for j in cols), lookup))
    labels = []
    for x in range(65536):
        s = word(x)
        found = 0
        for indices, lookup in cuts:
            found |= lookup.get("".join(s[i] for i in indices), 0)
        labels.append(found)
    check({x for x, k in enumerate(labels) if not k} == history(full=True), "full membership")
    shared = [labels[x & ~1] & labels[x | 1] for x in range(65536)]
    return names, shared


def leaves(path):
    # Each group is a complete set of settings still possible at a terminal.
    rows, cols = set(range(5)), set(range(16))
    for kind, loc, tail in path:
        if kind == "copy":
            cols.remove(loc)
            for i in tail:
                yield [(i, loc)]
            yield [(i, loc) for i in sorted(rows.difference(tail))]
        else:
            rows.remove(loc)
            for j in tail:
                yield [(loc, j)]
            yield [(loc, j) for j in sorted(cols.difference(tail))]
    yield list(product(sorted(rows), sorted(cols)))


def common(values):
    result = values[0]
    for x in values[1:]:
        result &= x
    return result


def lowest(t):
    return (t & -t).bit_length()-1


def proofs(matrix):
    # A candidate is lost under those corrections where at least one
    # hidden-bit choice omits it. Cover all such corrections.
    options = matrix[0][0]
    while options:
        bit = options & -options
        lost = [sum(1 << j for j, v in enumerate(row) if not bit & v) for row in matrix]
        cost, rows, cols = min(covers(lost))
        check(all((rows >> i) & 1 or not mask & ~cols for i, mask in enumerate(lost)), "proof")
        yield cost, lowest(bit), rows, cols
        options -= bit


def run():
    names, facts = licenses()
    print("templates", len(names), flush=True)
    frequencies = [sum(bool(x & (1 << i)) for x in facts[::2]) for i in range(len(names))]
    write("templates.csv", "id pattern visible_records", ((i, t, frequencies[i]) for i, t in enumerate(names)))
    outcomes, efforts = Counter(), Counter()
    examples = {}
    for y, raw in panels():
        diff = opposites(raw)
        matrix = [[facts[y ^ r ^ c] for c in COPY] for r in CONVENTION]
        flat = [v for row in matrix for v in row]
        before = common(flat)
        seen = set()
        path = schedule(diff)
        for leaf in leaves(path):
            seen.update(leaf)
            flags = {raw[i] >> j & 1 for i, j in leaf}
            check(len(flags) == 1, "unsettled")
            if 1 in flags:
                continue
            available = [matrix[i][j] for i, j in leaf]
            after = common(available)
            check(not before & ~after, "loss")
            if after and len(leaf) > 1 and not before:
                examples.setdefault("shared", (code(y), leaf[0], len(leaf), names[lowest(after)]))
            for (i, j), ideal in zip(leaf, available):
                stage = "initial" if before else "diagnosed" if after else "more" if ideal else "hidden"
                outcomes[stage] += 1
                if stage in ("more", "hidden"):
                    examples.setdefault(stage, (code(y), (i, j), len(leaf)))
        check(len(seen) == 80, "lost world")
        if raw[0] & 1:
            continue
        diagnosis = min(covers(diff))[0]
        if not facts[y]:
            efforts[diagnosis, -1] += 1
            continue
        k, t, rc, cc = min(proofs(matrix))
        check(k >= diagnosis, "proof too short")
        efforts[diagnosis, k] += 1
        if k > diagnosis:
            examples.setdefault("extra", (code(y), diagnosis, k, names[t], rc, cc))
        if k == 0:
            examples.setdefault("before", (code(y), names[t]))
    write("retention.csv", "first_sufficient_stage worlds", sorted(outcomes.items()))
    write("clean_proofs.csv", "minimum_diagnosis minimum_pattern panels",
          ((*k, n) for k, n in sorted(efforts.items())))
    print("conflicts by first sufficient stage", sorted(outcomes.items()))
    print("clean conflicts", sum(efforts.values()), "no shared template",
          sum(n for (d, k), n in efforts.items() if k < 0), "strictly more checks",
          sum(n for (d, k), n in efforts.items() if k > d))
    print("cost where possible", sum(n*d for (d, k), n in efforts.items() if k >= 0),
          sum(n*k for (d, k), n in efforts.items() if k >= 0))
    print("examples", sorted(examples.items()))


if __name__ == "__main__":
    run()

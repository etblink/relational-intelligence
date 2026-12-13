"""How many checked positions exclude the clean one-parent alternatives?"""
from functools import lru_cache
from repairs import COPIED, FULL, bits, cells, check, search, supports, write


def domain():
    three, targets = supports()
    candidates = list(bits(three[10] & (targets[0] | targets[1])))
    check(len(candidates) == 2, "initial common choices")
    profiles = {tuple(bool(m & s) for s in three) for m in candidates}
    check(len(profiles) == 1, "separate report tests unavailable")
    return profiles.pop()


def fixed():
    family, _, _ = search()
    masks = [f for groups, f in family if len(groups) == 1]
    answers = []
    for threshold in (1, 2):
        size, best = 19, []
        for selected in range(1 << 18):
            n = selected.bit_count()
            if n <= size and all((m & selected).bit_count() >= threshold for m in masks):
                if n < size:
                    size, best = n, []
                best.append(selected)
        check(best, threshold)
        answers.append(best)
    return answers


def run():
    choices = fixed()
    write("proofs.csv", "mismatches checks mask positions",
          ((i, m.bit_count(), m, cells(m)) for i, group in enumerate(choices) for m in group))
    print("fixed costs and numbers", [(g[0].bit_count(), len(g)) for g in choices], flush=True)
    fit = domain()

    @lru_cache(None)
    def left(report, selected, changed):
        # Cost to exclude this report assuming no further mismatches.
        if not any(ok and ((v ^ report) & selected) == changed for v, ok in enumerate(fit)):
            return 0
        if selected == 511:
            return 99
        return 1 + min(left(report, selected | q, changed) for q in bits(511 ^ selected))

    # Precompute no-more-mismatch costs for each report.
    def tables(report):
        return [{q: left(report, m, q) for q in [0, *bits(m)]} for m in range(512)]

    c, d = tables(COPIED & 511), tables(COPIED >> 9)

    def cost(m, x):
        return min(c[m & 511][x & 511], d[m >> 9][x >> 9])

    @lru_cache(None)
    def minimax(m):
        if cost(m, 0) == 0:
            return 0, 0, 0
        best = (100, 100, 0)
        for q in bits(FULL ^ m):
            worst, clean, _ = minimax(m | q)
            best = min(best, (1+max(worst, cost(m | q, q)), 1+clean, q))
        return best

    worst, clean, _ = minimax(0)
    print("adaptive worst on at most one mismatch, then clean cost", worst, clean, flush=True)
    paths = []
    for x in [0, *bits(FULL)]:
        m, seen, queries = 0, 0, []
        while cost(m, seen):
            if not seen:
                q = minimax(m)[2]
            else:
                q = min(bits(FULL ^ m), key=lambda v: cost(m | v, seen))
            check(q and not m & q, "repeated query")
            queries.append(cells(q))
            m |= q
            seen |= x & q
        # The original replies could be arbitrary outside the checked set.
        # Check by enumerating every matching report separately.
        ok_c = any(t and (i ^ COPIED ^ x) & m & 511 == 0 for i, t in enumerate(fit))
        ok_d = any(t and (i ^ ((COPIED ^ x) >> 9)) & (m >> 9) == 0 for i, t in enumerate(fit))
        check(not (ok_c and ok_d), "no proof")
        paths.append((cells(x) or "-", len(queries), " ".join(queries)))
    check(worst == max(v[1] for v in paths) and clean == paths[0][1], "bound")
    write("paths.csv", "mismatch checks order", paths)

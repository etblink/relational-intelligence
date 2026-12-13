"""Plan using possible replies only. Reveal actual matches through a callback."""
from collections import Counter, defaultdict
from itertools import permutations
from audit import cases, check, diagnose, layout, reason, write

METHODS = ("none", "balanced", "fixed", "adaptive", "all")


def scores(worlds):
    # Each index names a feasible world. No index is marked as actual.
    yes = sum(w.answer << i for i, w in enumerate(worlds))
    replies = [sum((w.replies >> q & 1) << i for i, w in enumerate(worlds)) for q in range(8)]
    full = (1 << len(worlds))-1

    def plan(mask, left, method, order=()):
        if mask & yes in (0, mask) or not left:
            solved = mask.bit_count() if mask & yes in (0, mask) else 0
            return solved, 0, None
        # Declining a question wins ties when no path improves coverage.
        best = (0, 0, None)
        options = [q for q, m in enumerate(replies) if mask & m not in (0, mask)]
        if method == "balanced":
            options = sorted(options, key=lambda q: abs(mask.bit_count()-2*(mask & replies[q]).bit_count()))[:1]
        if method == "fixed":
            options = [q for q in order if q in options][:1]
        for q in options:
            high = mask & replies[q]
            a, b, l = plan(mask ^ high, left-1, method, order)
            c, d, r = plan(high, left-1, method, order)
            value = (a+c, mask.bit_count()+b+d, (q, l, r))
            if method != "adaptive" or (value[0], -value[1]) > (best[0], -best[1]):
                best = value
        return best

    def fixed():
        best = (0, 0, None)
        for length in (1, 2):
            for order in permutations(range(8), length):
                p = plan(full, length, "fixed", order)
                if (p[0], -p[1]) > (best[0], -best[1]):
                    best = p
        return best

    return {
        "none": plan(full, 0, "adaptive"),
        "balanced": plan(full, 2, "balanced"),
        "fixed": fixed(),
        "adaptive": plan(full, 2, "adaptive"),
        "all": plan(full, 8, "fixed", tuple(range(8))),
    }


def ask(worlds, tree, reply):
    log = []
    while tree is not None:
        q, lo, hi = tree
        v = reply(q)
        check(q not in [t for t, _ in log] and 0 <= q < 8 and v in (0, 1), "query")
        worlds = [w for w in worlds if w.replies >> q & 1 == v]
        check(worlds, "impossible reply")
        log.append((q, v))
        tree = hi if v else lo
    active = {w.answer for w in worlds}
    return (next(iter(active)) if len(active) == 1 else "?"), tuple(log), worlds


def run():
    totals, detail, first = Counter(), Counter(), Counter()
    traces, ceiling, changed = [], [], []
    for key, worlds in cases():
        x, rival = diagnose(worlds)
        why = reason(x, rival)
        methods = scores(worlds)
        n = len(worlds)
        start, fixed, adaptive, maximum = [methods[k][0] for k in ("none", "fixed", "adaptive", "all")]
        check(start <= fixed <= adaptive <= maximum and methods["balanced"][0] <= adaptive, key)
        names = tuple(k+t for k, name in zip("AS", ("12345", key[0])) for t in layout(name)[1])
        for method, (coverage, cost, tree) in methods.items():
            hist = Counter()
            if method == "adaptive" and tree:
                first[names[tree[0]]] += 1
            for w in worlds:
                y, log, live = ask(worlds, tree, lambda q: w.replies >> q & 1)
                check(y == "?" or y == w.answer, "unwarranted")
                check(len(log) <= (8 if method == "all" else 2), "budget")
                if y != "?":
                    event = "new" if x == "?" else "kept" if x == y else "corrected"
                    hist[event] += 1
                    hist["settled"] += 1
                else:
                    hist["open"] += 1
                hist["checks"] += len(log)
                if key[:3] == ("12345", "00100", "00100") and method == "adaptive":
                    order = " ".join(names[q]+"="+str(v) for q, v in log) or "-"
                    traces.append((*key[:3], w.author, w.source, w.answer, order, len(live), y))
                if method == "all" and y == "?" and not ceiling:
                    z = next(t for t in live if t.answer != w.answer)
                    check(z.replies == w.replies, "not a collision")
                    ceiling.append((*key[:3], w.author, w.source, z.author, z.source,
                                    "".join(str(w.replies >> j & 1) for j in range(8))))
            check(hist["settled"] == coverage and hist["checks"] == cost, key)
            hist["worlds"] = n
            hist["histories"] = 1
            for name, v in hist.items():
                totals[method, name] += v
                detail[why, method, name] += v
        if adaptive > fixed or adaptive > methods["balanced"][0]:
            changed.append((*key[:3], n, methods["balanced"][0], fixed, adaptive, maximum))
    cols = "histories worlds settled kept corrected new open checks"
    rows = [(m, *(totals[m, k] for k in cols.split())) for m in METHODS]
    write("strategies.csv", "method "+cols, rows)
    write("by_reason.csv", "reason method "+cols,
          ((r, m, *(detail[r, m, k] for k in cols.split()))
           for r in sorted({k[0] for k in detail}) for m in METHODS))
    write("trace.csv", "layout initialsA initialsS author source truth queries left prediction", traces)
    write("collision.csv", "layout initialsA initialsS a0 s0 a1 s1 replies", ceiling)
    write("advantage.csv", "layout initialsA initialsS worlds balanced fixed adaptive ceiling", changed)
    for row in rows:
        print(*row)
    print("adaptive beats fixed on", sum(r[6] > r[5] for r in changed), "histories")
    print("first checks", sorted(first.items()))

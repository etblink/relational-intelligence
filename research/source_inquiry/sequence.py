"""Learn which entry to read next in two additional labelled projects."""
from collections import Counter
from functools import lru_cache
from families import check, core, domain, positions, table, write
from observe import transformations


def classify(problem, available):
    h, o, r = problem
    return 4*bool(available & h) + bool(available & o) + 2*bool(available & r)


def plan():
    keys, _, yes, _, examples = domain()
    problem = next(k for k, (_, b, y, bit) in examples.items() if (b, y, bit) == (10, 4830, 0))
    h, old, other = problem
    capability = yes + [old | other]
    labels = [keys.index(k) if k in keys else 12 for k in
              (core(table(c, 3, 3)) for c in range(512))]
    # One bit per possible final status. A singleton is a stopping condition.
    labels2 = [[1 << classify(problem, a & b) for a in capability] for b in capability]
    perm = list(transformations())
    classes, ids = {}, {}
    families, size, children = [], [], []
    fixed_groups = {}
    for m in range(512):
        for v in range(512):
            if v & ~m:
                continue
            k = min((p[m], p[v]) for p in perm)
            if k not in classes:
                classes[k] = len(classes)
                families.append(frozenset(labels[y] for y in range(512) if y & m == v))
                size.append(9-m.bit_count())
            ids[m, v] = classes[k]
        shape = ids[m, 0]
        if shape not in fixed_groups:
            fixed_groups[shape] = Counter(ids[m, v] for v in range(512) if not v & ~m)
    for m, v in classes:
        children.append(sorted({(ids[m | 1 << k, v], ids[m | 1 << k, v | 1 << k])
                                for k in positions(511 ^ m)}))

    @lru_cache(None)
    def statuses(a, b):
        out = 0
        for i in a:
            for j in b:
                out |= labels2[i][j]
        return out

    def final(i, j):
        s = statuses(families[i], families[j])
        return None if s & (s-1) else s.bit_length()-1

    def adaptive(i, j):
        return value(i, j) if i <= j else value(j, i)

    @lru_cache(None)
    def value(i, j):
        if final(i, j) is not None:
            return 0
        best = 19 << 18
        for u, v in children[i]:
            best = min(best, adaptive(u, j)+adaptive(v, j))
        for u, v in children[j]:
            best = min(best, adaptive(u, i)+adaptive(v, i))
        return best + (1 << (size[i]+size[j]))

    @lru_cache(None)
    def charge(i, j):
        # For a globally fixed prefix count all report pairs that still
        # require a question. Every unseen completion has equal weight.
        active = sum(u*v for left, u in fixed_groups[i].items()
                     for right, v in fixed_groups[j].items() if final(left, right) is None)
        return active << (size[i]+size[j])

    @lru_cache(None)
    def fixed(i, j):
        now = charge(i, j)
        if not now:
            return 0
        return now + min([fixed(a, j) for a, _ in children[i]] +
                         [fixed(i, a) for a, _ in children[j]])

    def choose(state, method):
        m, v = state
        if method == "row":
            return next(positions(((1 << 18)-1) ^ m))
        best = (1 << 30, None)
        for axis in (0, 9):
            keep = 9-axis
            other = ids[m >> keep & 511, (v >> keep & 511) if method == "adaptive" else 0]
            a, b = m >> axis & 511, v >> axis & 511
            for k in positions(511 ^ a):
                after = a | 1 << k
                if method == "adaptive":
                    score = adaptive(ids[after, b], other)+adaptive(ids[after, b | 1 << k], other)
                else:
                    score = fixed(ids[after, 0], other)
                best = min(best, (score, axis+k))
        return best[1]

    def end(m, v):
        return final(ids[m & 511, v & 511], ids[m >> 9, v >> 9])

    def live(m, v):
        f = families[ids[m & 511, v & 511]]
        g = families[ids[m >> 9, v >> 9]]
        t = 0
        for i in f:
            for j in g:
                t |= capability[i] & capability[j]
        return classify(problem, t)

    expected = {"fixed": fixed(0, 0), "adaptive": adaptive(0, 0)}
    return end, choose, live, expected, len(classes)


def run():
    end, choose, live, expected, count = plan()
    print("partial project classes", count, "minimum totals", expected, flush=True)
    rows, paths = [], []
    for method in ("row", "fixed", "adaptive"):
        counts = Counter()

        def visit(m, v):
            status = end(m, v)
            if status is not None:
                counts[m.bit_count(), status] += 1 << (18-m.bit_count())
                return
            q = choose((m, v), method)
            check(not m >> q & 1, "repeated test")
            visit(m | (1 << q), v)
            visit(m | (1 << q), v | (1 << q))

        visit(0, 0)
        total = sum(n*d for (d, _), n in counts.items())
        check(sum(counts.values()) == 1 << 18, "coverage")
        check(total == expected.get(method, total), "cost")
        print(method, total, "maximum", max(d for d, _ in counts))
        rows.extend((method, d, s, n) for (d, s), n in sorted(counts.items()))
        m, v = 0, 0
        while end(m, v) is None:
            q = choose((m, v), method)
            m |= 1 << q
            v |= (84 | 239 << 9) & (1 << q)
            paths.append((method, m.bit_count(), "CD"[q//9], q%9//3, q%3,
                          "SA"[v >> q & 1], live(m, v)))
        check(end(m, v) == 2, "example reversal")
    print("status counts", sorted(Counter({s:sum(n for (_, j), n in counts.items() if j == s)
                                           for _, s in counts}).items()))
    write("depths.csv", "strategy reads status pairs", rows)
    write("trace.csv", "strategy read project row column reply live", paths)

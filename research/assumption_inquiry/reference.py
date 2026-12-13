"""Label every position, erase the names, and compare with direct filtering."""
import csv
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import audit
import inquire


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def labelings():
    pairs = list(combinations(range(5), 2))
    unique = {}
    for a in product(range(5), repeat=5):
        fingerprint = tuple(a[i] == a[j] for i, j in pairs)
        unique.setdefault(fingerprint, "".join(map(str, a)))
    return list(unique.values())


def outcome(a, s):
    # Enumerate actual report selections, ignoring report 5 as support.
    edges = list(zip(a[:4], s[:4]))
    return int(any(x != u and u != v and v != x and y != r and r != t and t != y
                   for (x, y), (u, r), (v, t) in combinations(edges, 3)))


def readings(p, order):
    # Rewrite names into layout order before comparing.
    a, b, c, d, e = [p[int(x)-1] for x in order]
    seen = "".join("1" if x == y else "0" for x, y in [(a,b),(a,c),(b,c),(c,d),(d,e)])
    return seen, (a == e, b == d, b == e, c == e)


def direct(labels, name):
    values = defaultdict(dict)
    for p, q in product(labels, repeat=2):
        x, l = readings(p, "12345")
        y, r = readings(q, name)
        values[x, y][p, q] = outcome(p, q), l+r
    return values


def check_diagnosis(key, group, worlds):
    _, _, _, u, v = key
    require((u, v) == (min(len(set(p)) for p, q in group), min(len(set(q)) for p, q in group)), key)
    for w in worlds:
        value, bits = group[w.author, w.source]
        require(w.answer == value and tuple(bool(w.replies & 2**j) for j in range(8)) == bits, w)
    require(len(group) == len(worlds) == len({(w.author, w.source) for w in worlds}), key)

    def answers(fix_a, fix_s):
        return {y for (a, s), (y, _) in group.items()
                if (not fix_a or len(set(a)) <= u) and (not fix_s or len(set(s)) <= v)}
    start = answers(True, True)
    for h in range(4):
        x, rival = audit.diagnose(worlds, h)
        require(x == (next(iter(start)) if len(start) == 1 else "?"), key)
        expected = set()
        if len(start) == 1:
            if not h & 1 and len(answers(False, True)) > 1:
                expected.add(1)
            if not h & 2 and len(answers(True, False)) > 1:
                expected.add(2)
            if not h and not expected and len(answers(False, False)) > 1:
                expected.add(3)
        require(expected == set(rival), key)
        for release, w in rival.items():
            require(group[w.author, w.source][0] != x and
                    1*(len(set(w.author)) > u)+2*(len(set(w.source)) > v) == release, w)


def forced(records):
    return len({x for x, bits in records}) == 1


def separate(records, j):
    return [[t for t in records if t[1][j] == b] for b in (False, True)]


def score(records, j):
    if forced(records):
        return len(records), 0
    halves = separate(records, j)
    return (sum(len(h) for h in halves if forced(h)), -len(records) if all(halves) else 0)


def optimum(records):
    # For each possible first comparison make an explicit 2 x 8 matrix.
    # Fixed must use a common column, adaptive can take each row's best.
    if forced(records):
        return [(len(records), 0)]*2
    fixed = adaptive = (0, 0)
    for i in range(8):
        halves = separate(records, i)
        if not all(halves):
            continue
        l, r = [[score(h, j) for j in range(8)] for h in halves]
        def add(x, y):
            return x[0]+y[0], x[1]+y[1]-len(records)
        fixed = max(fixed, max(add(x, y) for x, y in zip(l, r)))
        adaptive = max(adaptive, add(max(l), max(r)))
    return fixed, adaptive


def run():
    labels = labelings()
    require(len(labels) == 52, "partition count")
    last, remaining, counts, history = None, {}, Counter(), 0
    for key, worlds in audit.cases():
        name, a, s, _, _ = key
        if name != last:
            require(not remaining, "incomplete layout")
            remaining = direct(labels, name)
            last = name
        group = remaining.pop((a, s))
        check_diagnosis(key, group, worlds)
        values = list(group.values())
        plans = inquire.scores(worlds)
        for method, optimum_pair in zip(("fixed", "adaptive"), optimum(values)):
            solved, cost, _ = plans[method]
            require((solved, -cost) == optimum_pair, (key, method))
        for method, (solved, cost, tree) in plans.items():
            leaves = {}
            for answer, bits in values:
                log, node = [], tree
                while node:
                    j, l, r = node
                    require(0 <= j < 8 and j not in [q for q, _ in log], "observable")
                    log.append((j, bits[j]))
                    node = r if bits[j] else l
                log = tuple(log)
                if log not in leaves:
                    peers = [(y, b) for y, b in values if all(b[j] == v for j, v in log)]
                    leaves[log] = forced(peers)
                if method == "all":
                    require(leaves[log] == forced([t for t in values if t[1] == bits]), "ceiling")
                counts[method, "settled"] += int(leaves[log])
                counts[method, "checks"] += len(log)
            require(len({tuple(j for j, _ in path) for path in leaves if len(path) == 2}) <= 1
                    or method != "fixed", "fixed order")
        history += 1
    require(history == 24*400 and not remaining, "missing histories")
    for r in rows("strategies.csv"):
        for field in ("settled", "checks"):
            require(counts[r["method"], field] == int(r[field]), r)
    print("52 partitions from 3125 labelled maps, 9600 histories checked")
    print("All exclusions, minimal withdrawals and returned witnesses agree in four provenance settings")
    print("Both two-question optima, all decision and effort totals and the maximum coverage agree")

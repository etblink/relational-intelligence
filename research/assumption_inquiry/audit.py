"""Record why feasible worlds were dropped and which decisions depend on it."""
import csv
from collections import Counter, defaultdict, namedtuple
from itertools import combinations, permutations, product

KNOWN = ("12", "13", "23", "34", "45")
ASK = ("15", "24", "25", "35")
World = namedtuple("World", "author source dropped answer replies")


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header.split())
        out.writerows(rows)


def partitions(s="0"):
    if len(s) == 5:
        yield s
    else:
        for k in range(int(max(s))+2):
            yield from partitions(s+str(k))


def layout(order):
    def translate(pair):
        return "".join(sorted(order[int(i)-1] for i in pair))
    return tuple(map(translate, KNOWN)), tuple(map(translate, ASK))


def equal(p, pair):
    i, j = map(int, pair)
    return p[i-1] == p[j-1]


def marginal(order):
    seen, ask = layout(order)
    pools = defaultdict(list)
    for p in partitions():
        observations = "".join(str(int(equal(p, q))) for q in seen)
        replies = sum(int(equal(p, q)) << j for j, q in enumerate(ask))
        triples = sum(1 << j for j, t in enumerate(combinations(range(4), 3))
                      if len({p[i] for i in t}) == 3)
        pools[observations].append((p, replies, triples, len(set(p))))
    return pools


def cases():
    authors = marginal("12345")
    for perm in permutations("1234"):
        name = "".join(perm)+"5"
        sources = marginal(name)
        for a, s in product(sorted(authors), sorted(sources)):
            left, right = authors[a], sources[s]
            u, v = min(x[3] for x in left), min(x[3] for x in right)
            worlds = []
            for (p, x, t, r), (q, y, z, c) in product(left, right):
                dropped = int(r > u) | (int(c > v) << 1)
                worlds.append(World(p, q, dropped, int(bool(t & z)), x | (y << 4)))
            yield (name, a, s, u, v), worlds


def decide(values):
    values = set(values)
    check(values, "no feasible explanation")
    return next(iter(values)) if len(values) == 1 else "?"


def diagnose(worlds, hard=0):
    # The monitor sees the decision and the exclusion trail of each candidate.
    # A hard exclusion may never be revoked. Bits group alternatives discarded
    # by the same preference, even if several preferences excluded them.
    initial = decide(w.answer for w in worlds if not w.dropped)
    if initial == "?":
        return initial, {}
    rival = {}
    for w in worlds:
        if w.answer != initial and not w.dropped & hard:
            rival.setdefault(w.dropped, w)
    return initial, {k: w for k, w in rival.items() if not any(
        j != k and j & k == j for j in rival)}


def reason(initial, repairs):
    if initial == "?":
        return "open"
    return "|".join(["-", "A", "S", "AS"][m] for m in sorted(repairs)) or "forced"


def run():
    scores, effects, examples, panels = Counter(), Counter(), {}, Counter()
    for key, worlds in cases():
        for hard in range(4):
            initial, rival = diagnose(worlds, hard)
            why = reason(initial, rival)
            allowed = [w for w in worlds if not w.dropped & hard]
            once = "?" if any(m.bit_count() == 1 for m in rival) else initial
            result = "?" if rival else initial
            check(result == decide(w.answer for w in allowed), (key, hard))
            stats = (1, len(allowed), sum(w.answer for w in allowed))
            for k, v in zip(("histories", "worlds", "yes"), stats):
                effects[hard, why, initial, k] += v
                if not hard:
                    panels[key[0], why, k] += v
            for method, answer in (("abstain", "?"), ("prefer", initial), ("single", once),
                                   ("joint", result)):
                scores[hard, method, "histories"] += 1
                scores[hard, method, "decided"] += int(answer != "?")
                for w in allowed:
                    outcome = "open" if answer == "?" else "correct" if answer == w.answer else "wrong"
                    scores[hard, method, outcome] += 1
            if not hard and rival:
                base = next(w for w in allowed if not w.dropped)
                for m, w in rival.items():
                    examples.setdefault((why, initial, m), (*key, base.author, base.source, w.author, w.source))
    records = []
    for hard, method in sorted({k[:2] for k in scores}):
        row = (hard, method, *(scores[hard, method, k] for k in
                             ("histories", "decided", "correct", "wrong", "open")))
        records.append(row)
        print(*row)
    write("audit.csv", "hard method histories decided correct wrong open", records)
    rows = [(h, r, i, *(effects[h, r, i, k] for k in ("histories", "worlds", "yes")))
            for h, r, i in sorted({k[:3] for k in effects}, key=str)]
    write("dependence.csv", "hard reason initial histories worlds yes", rows)
    for row in rows:
        if row[0] == 0:
            print(*row)
    write("examples.csv", "reason initial release layout author_bits source_bits u v a0 s0 a1 s1",
          ((*key, *v) for key, v in sorted(examples.items())))
    write("layouts.csv", "layout reason histories worlds yes",
          ((p, r, *(panels[p, r, k] for k in ("histories", "worlds", "yes")))
           for p, r in sorted({k[:2] for k in panels})))

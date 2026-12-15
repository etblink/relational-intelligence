"""Finite tables and two binary observations on the Aster archive."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "archive_revision"))
import prototype as aster

ARCHIVE = aster.load()
SLOTS = ("M1", "M2", "W1", "W2")
AXES = (("return", "even"), ("even", "mirror"))
DOMAIN = ((0, 0), (1, 0), (0, 1), (1, 1))
EVENTS = tuple(ARCHIVE["updates"])
TARGETS = tuple(product(EVENTS, ARCHIVE["proposals"]))
WORDS = ("M1", "M2", "W1", "W2", "Mdiff", "Wdiff")
LABELS = tuple(f"{w}.{s}" for w in WORDS for s in ("10", "01")) + ("origin",)
QUESTIONS = range(len(LABELS))
INDIVIDUAL = (*range(8), 12)
PACKETS = tuple(map("".join, product(".+-", repeat=4)))
WORLDS = tuple(product((0, 1), repeat=9))
ALL = (1 << len(WORLDS)) - 1


def mask(predicate):
    return sum(1 << i for i, w in enumerate(WORLDS) if predicate(w))


# Each table has two known endpoints and two unknown interior entries.
# The last bit is the survey-origin relation. One bit per world in a mask.
CELLS = tuple(mask(lambda w: w[i]) for i in range(9))
DIFF = tuple(CELLS[k] ^ CELLS[k + 2] for k in (0, 1, 4, 5))
YES = (*CELLS[:8], *DIFF, CELLS[-1])
SAME = tuple(ALL ^ (DIFF[k] | DIFF[k + 1]) for k in (0, 2))
ATOMIC = mask(lambda w: all(w[i] != w[i+1] for i in range(0, 8, 2)))


def split(pool, q):
    return pool & ~YES[q], pool & YES[q]


def describe(check):
    return " ".join(LABELS[q] for q in check) or "none"


def leaves(plan):
    if not plan:
        yield "", ALL
        return
    for a, sub in enumerate(split(ALL, plan[0])):
        if len(plan) == 1:
            yield str(a), sub
        else:
            for b, part in enumerate(split(sub, plan[1+a])):
                yield f"{a}{b}", part


@lru_cache(None)
def implies(slot, sign, term):
    pair = AXES[slot // 2]
    if term not in pair:
        return 0
    pos = pair.index(term)
    result = 0
    for u, v in product((0, 1), repeat=2):
        possible = [x[pos] for x, y in zip(DOMAIN, (0, u, v, 1)) if y == sign]
        if set(possible) == {sign}:
            first, second = CELLS[2*slot:2*slot+2]
            result |= (first if u else ALL ^ first) & (second if v else ALL ^ second)
    return result


def evidence(records, requirements):
    """Return the worlds with each of the two evidence bits."""
    positive = {t: [] for t in requirements}
    adverse = 0
    for rid, record in records.items():
        sign = int(record["sign"] == "+")
        for t in requirements:
            if rid in SLOTS:
                covers = implies(SLOTS.index(rid), sign, t)
            else:
                covers = ALL if t == record["term"] else 0
            if sign:
                positive[t].append((record["origin"], covers))
            else:
                adverse |= covers
    support = 0
    for (x, a), (y, b) in product(*positive.values()):
        if x != y:
            independent = ALL ^ YES[12] if {x, y} == {"music", "weaving"} else ALL
            support |= a & b & independent
    return support, adverse


def outcomes(packet):
    return tuple(evidence(aster.snapshot(ARCHIVE, packet, stage), ARCHIVE["proposals"][name])
                 for stage, name in TARGETS)


def classes(bits):
    a, b = bits
    return (ALL ^ (a | b), a & ~b, b & ~a, a & b)


def statuses(bits, pool):
    return "".join(c for c, part in zip("GSOC", classes(bits)) if pool & part)


def relations(pool):
    return "".join("D" if not m & pool else "S" if not pool & ~m else "?"
                   for m in SAME)


def constant(m, pool):
    return (m & pool) in (0, pool)


def score(bits, pool):
    weight = pool.bit_count()
    settled = sum(constant(a, pool) and constant(b, pool) for a, b in bits)
    known = sum(constant(m, pool) for m in SAME)
    return weight * settled, weight * known


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def policies(bits):
    """Exhaust all trees. First tuple component is the decision score."""
    totals = {(): score(bits, ALL)}
    for i in QUESTIONS:
        left, right = split(ALL, i)
        totals[i,] = add(score(bits, left), score(bits, right))
        def second(pool):
            return {j: add(*(score(bits, p) for p in split(pool, j))) for j in QUESTIONS if j != i}
        for (j, a), (k, b) in product(second(left).items(), second(right).items()):
            totals[i, j, k] = add(a, b)
    return totals


def select(totals):
    trees = [t for t in totals if len(t) == 3]
    def best(options):
        return max(options, key=totals.get)
    return {
        "none": (),
        "one": best(t for t in totals if len(t) == 1),
        "fixed": best(t for t in trees if t[1] == t[2]),
        "individual": best(t for t in trees if all(i in INDIVIDUAL for i in t)),
        "decision": best(trees),
        "relation": max(trees, key=lambda t: totals[t][::-1]),
    }


def frontier(totals):
    first = {}
    for t, pair in totals.items():
        if len(t) == 3:
            first.setdefault(pair, t)
    highest = -1
    for pair in sorted(first, reverse=True):
        if pair[1] > highest:
            yield pair, first[pair]
            highest = pair[1]

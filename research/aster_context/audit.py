"""Reconstruct the saved outcomes by literal mismatch counting."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parent
PROFILES = [format(n, "04b") for n in range(16)]
PAIRS = list(combinations_with_replacement(range(16), 2))


def rows(name):
    with (ROOT / "results" / name).open(newline="") as f:
        yield from csv.DictReader(f)


@lru_cache(None)
def costs(row):
    return tuple(sum(v != "?" and v != p for v, p in zip(row, profile))
                 for profile in PROFILES)


@lru_cache(maxsize=8192)
def fit(history):
    # Each row chooses its lower-cost profile. No case labels are provided.
    distances = [costs(r) for r in history]
    singles = sum(sum(d[j] for d in distances) <= 1 for j in range(16))
    candidates = []
    for a, b in PAIRS:
        spent = 0
        for d in distances:
            spent += d[a] if d[a] < d[b] else d[b]
            if spent > 1:
                break
        else:
            candidates.append((a, b, spent))
    return singles, tuple(candidates)


def replay(hist, target):
    singles, candidates = fit(tuple(sorted(hist)))
    options = {PROFILES[z][0] for a, b, spent in candidates for z in (a, b)
               if costs(target)[z] + spent <= 1}
    return singles, len(candidates), options


def thin(notes, method):
    if method == "full":
        return notes
    if method == "fixed":
        return [r[:i//2+1] + "?" + r[i//2+2:] for i, r in enumerate(notes)]
    seen = Counter()
    frequency = Counter(r[0] for r in notes)
    kept = []
    for r in notes:
        q = r[0]
        column = 1 + (seen[q] // 2 if frequency[q] == 4 else seen[q])
        seen[q] += 1
        kept.append(q + "".join(r[i] if i == column else "?" for i in (1, 2, 3)))
    return kept


def census():
    layouts = ["".join(bits) for bits in product("AB", repeat=6) if bits.count("B") == 3]
    expected = {(a, b, place, t) for a, b in combinations(PROFILES, 2)
                for place in layouts for t in (a, b)}
    expected.update((p, p, "AAAAAA", p) for p in PROFILES)
    tally = defaultdict(Counter)
    for row in rows("cases.csv"):
        a, b, place, t = key = tuple(row[k] for k in ("A", "B", "layout", "target"))
        expected.remove(key)
        kind = "constant" if a == b else "opposite" if a[0] != b[0] else "equal"
        distance = sum(a[i] != b[i] for i in (1, 2, 3))
        raw = "".join({"A": a, "B": b}[letter] for letter in place) + t[1:]
        for mode in ("full", "fixed", "guided"):
            if mode != "full" and not (distance == 3 and kind == "opposite"):
                assert not row[mode]
                continue
            assert len(row[mode]) == 28
            for flip, symbol in enumerate(row[mode], start=-1):
                stream = "".join(str(1-int(x)) if i == flip else x for i, x in enumerate(raw))
                hist = thin([stream[i:i+4] for i in range(0, 24, 4)], mode)
                assert sum(r.count("?") for r in hist) == {"full": 0, "fixed": 6, "guided": 12}[mode]
                singles, count, options = replay(hist, "?" + stream[24:])
                assert t[0] in options
                wanted = "U" if len(options) == 2 else ("G" if t[0] == "1" else "S")
                assert symbol == (wanted.lower() if singles else wanted)
                assert bool(singles) == (a == b)
                # A historical error spends the one flip. Otherwise the other
                # profile can still explain the target if within one cue of it.
                if kind == "constant":
                    definite = False
                elif kind == "equal":
                    definite = True
                else:
                    rival = b if t == a else a
                    remaining = 0 if 0 <= flip < 24 else 1
                    rival_cost = sum(x != y for x, y in zip(rival[1:], stream[24:]))
                    definite = rival_cost > remaining
                assert (len(options) == 1) == definite
                c = tally[kind, str(distance), mode]
                c.update(total=1, historical_split_forced=int(not singles),
                         unique_history=int(count == 1))
                c[wanted] += 1
    assert not expected
    for row in rows("totals.csv"):
        key = row.pop("Q"), row.pop("distance"), row.pop("mode")
        assert Counter({k: int(v) for k, v in row.items()}) == tally.pop(key)
    assert not tally
    print("Literal replay matched all 134400 two-profile and 448 constant cases,")
    print("plus 8960 cases per reduced schedule and every summary count.")


def bounds():
    # Any <=4 visible positions can be realized on four or more contexts.
    for n in range(1, 5):
        worst = 0
        for observations in combinations_with_replacement(product(range(4), "01"), n):
            best = min(sum(p[i] != v for i, v in observations) for p in PROFILES)
            worst = max(worst, best)
        assert worst == n // 2
    slots = set(range(6))
    groups = [set(x) for x in combinations(slots, 3)]
    for layouts, expected in ((groups, 4), ([groups[0]], 2)):
        best = min(len(probes) for size in range(7) for probes in combinations(slots, size)
                   if all(g.intersection(probes) and (slots-g).intersection(probes) for g in layouts))
        assert best == expected
    # A companion column missed in one class permits two opposite-Q targets
    # at distance two, hence a common received string within one flip of each.
    for missed in range(1, 4):
        rival = "1"*missed + "0" + "1"*(3-missed)
        y = next(w for w in PROFILES if w[0] == "0" and
                 sum(map(int, w[1:])) == 1 and w[missed] == "0")
        assert sum(x != z for x, z in zip(y[1:], rival[1:])) == 1
    for row in rows("collisions.csv"):
        a, b = row["true_if_support"], row["true_if_gap"]
        assert (a, b) == (row["A"], row["B"]) and a[0] == "0" and b[0] == "1"
        assert sum(x != y for x, y in zip(a[1:], b[1:])) == int(row["distance"])
        assert replay([a]*3 + [b]*3, row["target"])[2] == {"0", "1"}
    print("Smallest refutation, both coverage bounds and ambiguity witnesses verified.")


def challenge():
    hist = ["0000"]*3 + ["1111"]*3
    assert replay(hist, "?000") == (0, 1, {"0"})
    # One new profile can agree on all three probes and reverse the decision.
    assert costs("?000")[PROFILES.index("1000")] == 0
    # With separate term assignments, selvedge can use 00, pleat 11.
    # QXYZ then reads 1001 and only Z conflicts.
    assert costs("?000")[PROFILES.index("1001")] == 1
    print("Third-profile and independent-term reversals checked.")


def bridge():
    sys.path.insert(0, str(ROOT.parent / "aster_meaning"))
    import meaning
    column = meaning.TARGETS.index(("withdraw_scan", "Fold"))
    support, opposition = meaning.outcomes("...+")[column]
    assert not opposition and len(meaning.WORLDS) == 512
    for i, world in enumerate(meaning.WORLDS):
        assert (support >> i) & 1 == 1 - world[6]
    print("Withheld Q agrees with the original Fold status in all 512 readings.")


if __name__ == "__main__":
    bounds()
    challenge()
    bridge()
    census()

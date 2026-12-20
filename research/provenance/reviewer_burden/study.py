"""Exact worst-case inquiry under a total burden and a per-reviewer cap."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parents[2] / 'rule_transfer'
assert sha256((HERE/'adaptive.py').read_bytes()).hexdigest() == (
    'a15fb52f8e63982c8f4f6c0ae8cd343b4a498490d12ae4abcfe48691b3ee7cd2')
sys.path.insert(0, str(HERE))
import adaptive as prior

Q = tuple(range(1, 16))
FIRST = 5
MASK = 1 << FIRST
PAID = sum(1 << q for q in Q if q % 4 < 2)
ROWS = [15 << (4*r) for r in range(4)]
INF = 16


def load(mask):
    return max((mask & row).bit_count() for row in ROWS)


def burden(mask):
    return (mask & PAID).bit_count()


def layouts():
    return [m for m in range(0, 1 << 16, 2) if m & MASK]


# Enumerate truths via boundary choices, independently of the prior integer ID.
def worlds():
    for boundary in product((0, 1), repeat=7):
        first = boundary[:4]
        col = (first[0], *boundary[4:])
        yield tuple(col[r] ^ first[t] ^ first[0] for r in range(4) for t in range(4))


TABLES = tuple(worlds())
assert len(set(TABLES)) == 128


def label(t, joint):
    return (t[0], t[5] == t[0]) if joint else (t[0],)


def fixed(joint):
    # Difference from the all-S table. One lie permits radius-one overlap.
    diffs = [sum(bit << i for i, bit in enumerate(t)) for t in TABLES
             if t[0] or (joint and t[5])]
    return [m for m in layouts() if all((m & d).bit_count() >= 3 for d in diffs)]


def choices(mask):
    return tuple(q for q in Q if (mask >> q) & 1)


def solve(joint, cap, limit, inspect=None):
    # Extend the pinned rule-transfer normalization. Minimize remaining
    # calls directly, without passing a depth bound to the subproblems.
    def done(live):
        return all(live & prior.YES[q] in (0, live)
                   for q in ((0, FIRST) if joint else (0,)))

    def available(mask):
        for q in Q:
            if mask >> q & 1:
                continue
            if q % 4 < 2 and burden(mask) == limit:
                continue
            if (mask & ROWS[q//4]).bit_count() < cap:
                yield q, mask | (1 << q)

    @cache
    def truthful(mask, live):
        if done(live):
            return 0, None
        best = INF, None
        for q, nxt in available(mask):
            yes = live & prior.YES[q]
            if not yes or yes == live:
                continue
            a = truthful(nxt, yes)[0]
            if a + 1 >= best[0]:
                continue
            cost = 1 + max(a, truthful(nxt, live ^ yes)[0])
            if cost < best[0]:
                best = cost, q
        return best

    @cache
    def fits(mask):
        good, used = prior.zero_history(mask)
        if done(good | used):
            return 0, None
        best = INF, None
        for q, nxt in available(mask):
            cost = 1 + fits(nxt)[0]
            if cost >= best[0]:
                continue
            if not (good & prior.YES[q]):
                _, live = prior.update(good, used, q, 1)
                cost = max(cost, 1 + truthful(nxt, live)[0])
            if cost < best[0]:
                best = cost, q
        return best

    def policy(ask):
        good, used, mask = prior.ALL, 0, 0
        while not done(good | used):
            if not mask:
                q = FIRST
            else:
                _, q = fits(mask) if good else truthful(mask, used)
            assert q is not None
            good, used = prior.update(good, used, q, ask(q))
            mask |= 1 << q
            assert good | used
        live = good | used
        t = int(bool(live & prior.YES[0]))
        s = int(bool(live & prior.YES[FIRST]))
        return (t, s == t) if joint else (t,)

    minimum = 1 + fits(MASK)[0] if limit else INF
    result = None if minimum >= INF else replay(policy, joint, cap, limit, minimum)
    if result and inspect is not None:
        inspect(policy)
    fits.cache_clear()
    truthful.cache_clear()
    return result


def replay(policy, joint, cap, limit, minimum):
    next_action, leaves = {}, {}
    hist = Counter()
    example = None
    for truth in TABLES:
        for fault in (None, *Q):
            path = []

            def ask(q):
                assert q in Q and q not in dict(path) and (path or q == FIRST)
                assert next_action.setdefault(tuple(path), q) == q
                path.append((q, truth[q] ^ int(q == fault)))
                return path[-1][1]

            answer = policy(ask)
            assert answer == label(truth, joint)
            assert next_action.setdefault(tuple(path), -1) == -1
            assert leaves.setdefault(tuple(path), answer) == answer
            counts = Counter(q//4 for q, _ in path)
            stats = len(path), sum(q % 4 < 2 for q, _ in path), max(counts.values())
            assert stats[0] <= minimum and stats[1] <= limit and stats[2] <= cap
            hist[stats] += 1
            if stats[0] == minimum and example is None:
                example = dict(path=path, answer=answer, fault=fault, truth=truth)
    assert sum(hist.values()) == 2048 and example
    return dict(calls=minimum, burden=max(k[1] for k in hist), peak=max(k[2] for k in hist),
                histogram=[[*k, n] for k, n in sorted(hist.items())],
                leaves=len(leaves), example=example)


def survey(joint):
    candidates = sorted(fixed(joint), key=lambda m: (m.bit_count(), burden(m), load(m), m))
    rows = []
    for cap in (2, 3, 4):
        for limit in range(8):
            m = next((m for m in candidates if burden(m) <= limit and load(m) <= cap), None)
            schedule = None if not m else dict(calls=m.bit_count(), cells=choices(m))
            rows.append(dict(cap=cap, limit=limit, fixed=schedule,
                             adaptive=solve(joint, cap, limit)))
    return rows


def main():
    def old(ask):
        s, t = prior.hand(ask, 9)
        return t, s == t

    assert prior.fitting(MASK, 7) == prior.FAIL and prior.fitting(MASK, 8) != prior.FAIL
    result = dict(hand=replay(old, True, 4, 7, 9), decision=survey(False), joint=survey(True))
    assert result['decision'][-1]['fixed']['calls'] == 9
    assert result['joint'][-1]['fixed']['calls'] == 10
    assert result['joint'][-1]['adaptive']['calls'] == 9
    return result


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

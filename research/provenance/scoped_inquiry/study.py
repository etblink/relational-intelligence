"""Prospective permission checks on frozen RI-WD-10 histories. No external calls."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Enable assertions')
base = Path(__file__).resolve().parents[1] / 'reviewer_burden'
pins = {
    'study.py': 'b1258e76b5c7eef3f7426288fbc78e094a26b2f21b07653f2fb969a968f52542',
    'check.py': '0d591d68de375e051da2ec55f656a8140bc1df007c6b03d78bc367eec34e887e',
    'results.json': '6735870833159518c12b46f51917e98637b1a0f17be8b8ced2dd07bd280ba62e'
}
for file, sha in pins.items():
    assert sha256((base / file).read_bytes()).hexdigest() == sha
sys.path.insert(0, str(base.parent))
from reviewer_burden import study as prior, check as old

# A path contains (cell index, observed bit). No grant is an observed bit.
def legal(path, q, grants):
    return (0 < q < 16 and len(path) < 11 and q not in dict(path)
            and sum(i//4 == q//4 for i, _ in path) < 3
            and sum(i%4 < 2 for i, _ in path) + int(q%4 < 2) <= 5
            and (q < 12 or (grants >> (q-12)) & 1))


@cache
def admissible(path):
    out = []
    for t in prior.TABLES:
        errors = sum(t[q] != r for q, r in path)
        if errors <= 1:
            out.append((t, errors))
    assert out
    return tuple(out)


@cache
def plan(path, grants):
    # Replies can be false if a compatible world has not spent its error yet.
    live = admissible(path)
    answers = {t[0] == t[5] for t, _ in live}
    if len(answers) == 1:
        return 0, None, next(iter(answers))
    best = None
    for q in range(1, 16):
        if not legal(path, q, grants):
            continue
        replies = {t[q] for t, _ in live}
        if any(e == 0 for _, e in live):
            replies = {0, 1}
        if len(replies) == 1:
            continue
        children = [plan(path + ((q, r),), grants) for r in replies]
        if all(c is not None for c in children):
            option = (1 + max(c[0] for c in children), q, None)
            if best is None or option < best:
                best = option
    return best


@cache
def legacy(path):
    # Compare offline to the prior solver ignoring permissions.
    mask = sum(1 << q for q, _ in path)
    ones = sum(1 << q for q, r in path if r)
    b = old_step(mask, ones)
    assert b > 0
    return b.bit_length() - 1


def run(path, requested, authorized, grants, reply, *, filter_only=False, revoke=False):
    if not requested:
        return 'unrequested', None, ()
    if not authorized:
        return 'unauthorized', None, ()
    extra = ()
    while True:
        now = path + extra
        option = plan(now, 15 if filter_only else grants)
        if option is None:
            return 'open', None, extra
        depth, q, result = option
        if not depth:
            return 'answered', result, extra
        if filter_only:
            q = legacy(now)
        if not legal(now, q, grants):
            assert filter_only
            return 'open', None, extra
        extra += ((q, reply(q)),)
        if revoke:
            grants = 0  # prior answers remain usable, remaining reviewer-3 grants end


old_step, clear = old.solver(11)


def records():
    paths = []
    prior.solve(False, 3, 4, lambda policy: paths.extend(old.initial_paths(policy)))
    assert len(paths) == 2048
    for t, error, qs in paths:
        path = tuple((b.bit_length()-1, int(bool(b & (t ^ error)))) for b in qs)
        assert {r[0] for r, _ in admissible(path)} == {t & 1}
        yield path, t, error


@cache
def certificates(path):
    # Independent reference over the old integer tables. With an exhausted
    # fault and two calls left, a fixed pair suffices here if it separates
    # every pair of rivals. Compare against the full tree for each grant set.
    mask = sum(1 << q for q, _ in path)
    ones = sum(1 << q for q, r in path if r)
    live = old.possible(mask, ones)
    assert live and len({t & 1 for t in live}) == 1
    if len({t & 32 for t in live}) == 1:
        return (0,)
    assert len(path) == 9 and all(((t & mask) ^ ones).bit_count() == 1 for t in live)
    assert all(sum(q//4 == row for q, _ in path) == 3 for row in range(3))
    assert (mask & old.paid).bit_count() == 4
    feasible = []
    for n in (1, 2):
        for subset in combinations(range(4), n):
            extra = sum(1 << (12+j) for j in subset)
            if (extra & old.paid).bit_count() > 1:
                continue
            if all((a ^ b) & extra for a, b in combinations(live, 2) if (a ^ b) & 32):
                feasible.append(extra >> 12)
    return tuple(feasible)


def main():
    rows = list(records())
    outcome = {}
    example = None
    initial = Counter()
    for path, t, error in rows:
        initial[certificates(path)] += 1

    def forbidden(*args):
        raise AssertionError('unexpected contact')

    # Check both restricted purposes before permitting any transfer planning.
    plan.cache_clear()
    for path, _, _ in rows:
        for grants in range(16):
            for req, auth, status in [(False, True, 'unrequested'),
                                      (True, False, 'unauthorized')]:
                assert run(path, req, auth, grants, forbidden) == (status, None, ())
    assert plan.cache_info().misses == 0

    for grants in range(16):
        stats = Counter()
        for path, t, error in rows:
            expected = (t & 1) == ((t >> 5) & 1)
            allowed = [s for s in certificates(path) if s & grants == s]
            allowed_length = min((s.bit_count() for s in allowed), default=None)
            for method in ('plan', 'filter', 'withdraw', 'legacy'):
                def answer(q):
                    return int(bool((t ^ error) & (1 << q)))

                state, value, extra = run(path, True, True, 15 if method == 'legacy' else grants,
                                          answer, filter_only=method in ('filter', 'legacy'),
                                          revoke=method == 'withdraw')
                violated = sum(q >= 12 and not (grants >> (q-12)) & 1 for q, _ in extra)
                if method == 'legacy':
                    stats['legacy_denied_calls'] += violated
                    stats['legacy_affected'] += int(violated > 0)
                    assert state == 'answered'
                    continue
                assert not violated
                assert (state == 'answered' and value == expected) or (state == 'open' and value is None)
                combined = path + extra
                assert len(combined) <= 11 and len(dict(combined)) == len(combined)
                assert 0 not in dict(combined)
                assert max(Counter(q//4 for q, _ in combined).values()) <= 3
                assert sum(q%4 < 2 for q, _ in combined) <= 5
                assert {a[0] for a, _ in admissible(combined)} == {t & 1}
                stats[method + '_open'] += int(state == 'open')
                stats[method + '_calls'] += len(extra)
                stats[method + '_calls_without_resolution'] += len(extra) if state == 'open' else 0
                if method == 'plan':
                    assert (state == 'answered') == bool(allowed)
                    assert len(extra) == (allowed_length or 0)
                    if grants == 15 and extra and example is None:
                        example = dict(prefix=path, decision=t & 1, added=extra,
                                       transfer=value, allowed_pairs=certificates(path))
                if method == 'withdraw':
                    assert len(extra) <= 1
                    assert (state == 'answered') == (allowed_length == 0)
        outcome[format(grants, '04b')[::-1]] = dict(stats)
    return dict(settings=len(rows), restricted_checks=2*16*len(rows),
                distinct_prefixes=len({p for p, _, _ in rows}),
                pair_masks_and_counts=[[s, n] for s, n in sorted(initial.items())],
                grants_in_30_31_32_33_order=outcome, witness=example)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

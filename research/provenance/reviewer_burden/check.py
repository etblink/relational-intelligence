"""Graph audit and direct transcript search for the deferred second request."""
from collections import Counter
from functools import cache, lru_cache
from itertools import combinations, product
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions required")
primary = json.loads(Path(__file__).with_name('results.json').read_text())
bits = tuple(1 << i for i in range(16))
first = bits[5]
paid = sum(bits[i] for i in range(16) if i % 4 < 2)
rows = [15 << j for j in range(0, 16, 4)]
truths = tuple(sum(bits[i] for i in range(16) if r[i//4] != c[i % 4])
               for r in product((0, 1), repeat=4)
               for c in product((0, 1), repeat=4) if c[0] == 0)
assert len(set(truths)) == 128


@cache
def connected(mask):
    # Endpoints are row i and column 4+i. No rule formula in this check.
    component = list(range(8))
    for i in range(1, 16):
        if bits[i] & mask:
            a, b = component[i//4], component[4+i % 4]
            component = [a if k == b else k for k in component]
    return component[0] == component[4], component[1] == component[5]


def graph():
    candidates = []
    for mask in range(first, 65536, 2):
        if not mask & first or mask.bit_count() < 3:
            continue
        edges = [b for b in bits if b & mask]
        ok = [connected(mask ^ a ^ b) for a, b in combinations(edges, 2)]
        if all(t for t, s in ok):
            candidates.append((len(edges), (mask & paid).bit_count(),
                               max((mask & r).bit_count() for r in rows), all(s for t, s in ok)))
    for name in ('decision', 'joint'):
        for rec in primary[name]:
            best = min((k for k, b, p, both in candidates if b <= rec['limit']
                        and p <= rec['cap'] and (both or name == 'decision')), default=None)
            assert best == (rec['fixed'] or {}).get('calls')
    return dict(decision=len(candidates), joint=sum(c[-1] for c in candidates))


@lru_cache(maxsize=180000)
def possible(mask, ones):
    return tuple(t for t in truths if ((t & mask) ^ ones).bit_count() <= 1)


def known(live, b):
    return all(t & b == live[0] & b for t in live)


def solver(total, deferred=True):
    # A fitting table can translate all recorded ones away. A contradiction
    # forces the single fault into the past, making future replies truthful.
    def step(mask, ones):
        live = possible(mask, ones)
        if not live:
            return -1
        if ones and any(t & mask == ones for t in live):
            ones = 0
        return choose(mask, ones)

    @lru_cache(maxsize=180000)
    def choose(mask, ones):
        live = possible(mask, ones)
        decided = known(live, 1)
        if decided and (not deferred or known(live, first)):
            return -1
        if mask.bit_count() >= (total if decided else min(9, total)):
            return 0
        contradictory = bool(ones)
        for i in range(1, 16):
            b = bits[i]
            if mask & b or (not mask and b != first):
                continue
            if deferred and ((mask & rows[i//4]).bit_count() >= 3 or
                             (b & paid and (mask & paid).bit_count() >= 4 + int(decided))):
                continue
            if contradictory and known(live, b):
                continue
            if step(mask | b, ones) and step(mask | b, ones | b):
                return b
        return 0

    return step, choose.cache_clear


def initial_paths(policy):
    paths = []
    for t in truths:
        for error in (0, *bits[1:]):
            path = []

            def ask(q):
                assert q and (path or q == 5) and bits[q] not in path
                path.append(bits[q])
                return int(bool((t ^ error) & bits[q]))

            assert policy(ask) == (t & 1,)
            paths.append((t, error, tuple(path)))
    return paths


def replay(step, total, paths):
    actions, histogram, fail = {}, Counter(), None
    for t, error, prefix in paths:
        mask = ones = 0
        trace = []
        checkpoint = None
        while True:
            live = possible(mask, ones)
            assert t in live
            if checkpoint is None and known(live, 1):
                checkpoint = len(trace), (mask & paid).bit_count()
                assert checkpoint[0] <= 9 and checkpoint[1] <= 4
                assert not prefix or len(trace) == len(prefix)
            b = prefix[len(trace)] if len(trace) < len(prefix) else step(mask, ones)
            assert actions.setdefault(tuple(trace), b) == b
            if b == 0:
                if fail is None:
                    fail = dict(trace=trace, checkpoint=checkpoint,
                                source_options=sorted({int(bool(v & first)) for v in live}))
                break
            if b == -1:
                assert checkpoint and known(live, first) and known(live, 1)
                assert (live[0] & (first | 1)) == (t & (first | 1))
                assert len(trace) <= total and (mask & paid).bit_count() <= 5
                histogram[(*checkpoint, len(trace), (mask & paid).bit_count())] += 1
                break
            assert b in bits[1:] and not (mask & b) and (trace or b == first)
            ones |= (t ^ error) & b
            mask |= b
            trace.append((b.bit_length()-1, int(bool(ones & b))))
            assert max((mask & row).bit_count() for row in rows) <= 3
    if fail:
        return dict(guaranteed=False, first_failed_prefix=fail)
    assert sum(histogram.values()) == 2048
    return dict(guaranteed=True, already_both=sum(v for (a, _, b, _), v in histogram.items() if a == b),
                need_fifth=sum(v for (_, _, _, b), v in histogram.items() if b == 5),
                histogram=[[*k, n] for k, n in sorted(histogram.items())])


def main():
    import study
    checks = graph()
    step, clear = solver(8, deferred=False)
    assert step(0, 0) == 0
    clear()
    frozen = []
    old = study.solve(False, 3, 4, lambda policy: frozen.extend(initial_paths(policy)))
    assert json.loads(json.dumps(old)) == next(r['adaptive'] for r in primary['decision']
                       if r['cap'] == 3 and r['limit'] == 4)
    assert len(frozen) == 2048
    fresh = [(t, error, ()) for t, error, _ in frozen]
    planned, extended = {}, {}
    for total in range(9, 13):
        step, clear = solver(total)
        planned[total] = (replay(step, total, fresh) if step(0, 0)
                          else dict(guaranteed=False))
        extended[total] = replay(step, total, frozen)
        clear()
    return dict(fixed_designs=checks, unrestricted_decision_in_eight=False,
                planned=planned, frozen_then_extend=extended)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

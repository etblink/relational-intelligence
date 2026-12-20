"""Closure on block-subset labels. All labels refer to original source spin blocks."""
from collections import Counter, deque
from itertools import combinations
import json

if not __debug__:
    raise SystemExit('Enable assertions')

N = 15
FULL = (1 << N) - 1
A = 1
PAIRS = tuple(sum(1 << i for i in s) for s in combinations(range(N), 2))
QUADS = tuple(sum(1 << i for i in s) for s in combinations(range(N), 4))
FIXED = QUADS[0]


def reachable(gates):
    distance = {A: 0}
    queue = deque([A])
    while queue:
        s = queue.popleft()
        for t in gates:
            if (s & t).bit_count() % 2:
                new = s ^ t
                if new not in distance:
                    distance[new] = distance[s] + 1
                    queue.append(new)
    return distance


def report(d):
    maxstep = max(d.values())
    hist = Counter(d.values())
    return dict(dimension=len(d), new_by_step=[hist[i] for i in range(maxstep+1)],
                maxstep=maxstep,
                odd_subset_sizes=dict(sorted(Counter(s.bit_count() for s in d).items())),
                degrees=dict(sorted(Counter(3*s.bit_count() + (-1 if s & A else 3)
                                            for s in d).items())))


def main():
    pair = reachable(PAIRS)
    fixed = reachable(PAIRS + (FIXED,))
    all4 = reachable(PAIRS + QUADS)
    domain = {s for s in range(1 << N) if s.bit_count() % 2}
    assert set(pair) == {1 << i for i in range(N)}
    assert set(fixed) == set(all4) == domain - {FULL}
    assert all((FULL & t).bit_count() % 2 == 0 for t in PAIRS + QUADS)
    assert fixed[A ^ FIXED] == all4[A ^ FIXED] == 1
    assert all(s.bit_count() <= 1+2*d for s,d in all4.items())
    return dict(blocks=N, embedded_majoranas=48, pair_gates=len(PAIRS),
                four_block_gates=len(QUADS), fixed_four_block=[i for i in range(N) if FIXED & (1<<i)],
                pairs_only=report(pair), pairs_plus_one=report(fixed),
                pairs_plus_all_four=report(all4), invariant_full_set=FULL)


if __name__ == '__main__':
    print(json.dumps(main(),indent=2))

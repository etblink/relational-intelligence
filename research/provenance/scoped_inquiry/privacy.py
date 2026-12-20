"""Check what the permitted method and its final answer reveal to two observers."""
from collections import Counter
from functools import cache
import json
from study import records, legal, old, certificates

if not __debug__:
    raise SystemExit("Enable assertions")


def bit(t, q):
    return (t >> q) & 1


def transfer(t):
    return bit(t, 0) == bit(t, 5)


def split(live, f):
    return {k: tuple(t for t in live if f(t) == k) for k in set(map(f, live))}


def unresolved(live, target):
    return len({bit(t, target) for t in live}) == 2


@cache
def inspect(path, target):
    seen = sum(1 << i for i, _ in path)
    ones = sum(v << i for i, v in path)
    live = old.possible(seen, ones)
    assert live
    if not unresolved(live, target):
        return 'already_known', None
    outputs = split(live, transfer)
    if len(outputs) == 1:
        return 'already_resolved', None
    assert all(((t & seen) ^ ones).bit_count() == 1 for t in live)
    # An observer with the prefix and the answer only.
    recipient = all(unresolved(group, target) for group in outputs.values())
    grants = 15 ^ (1 << (target-12))

    def feasible(prefix, states, protect):
        if protect and not unresolved(states, target):
            return False
        if len(set(map(transfer, states))) == 1:
            return True
        for q in range(1, 16):
            if not legal(prefix, q, grants):
                continue
            children = split(states, lambda t: bit(t, q))
            if len(children) == 2 and all(feasible(prefix + ((q, v),), group, protect)
                                          for v, group in children.items()):
                return True
        return False

    direct = feasible(path, live, False)
    safe = feasible(path, live, True)
    # Independent pair check. Every sufficient pair's four joint responses
    # can be tested without constructing the adaptive tree.
    candidates = [s for s in certificates(path) if s & grants == s]
    assert bool(candidates) == direct
    pair_safe = []
    for pair in candidates:
        groups = split(live, lambda t: (t >> 12) & pair)
        assert all(len(set(map(transfer, g))) == 1 for g in groups.values())
        pair_safe.append(all(unresolved(g, target) for g in groups.values()))
    assert any(pair_safe) == safe
    report = dict(recipient_ambiguous=recipient, contact_only=direct, protected_plan=safe)
    witness = [dict(row3=''.join(str(bit(t, q)) for q in range(12, 16)),
                    transfer=transfer(t)) for t in live]
    return tuple(sorted(report.items())), witness


def main():
    paths = Counter(path for path, _, _ in records())
    result = {}
    for target in range(12, 16):
        counts = Counter()
        example = None
        for path, n in paths.items():
            status, witness = inspect(path, target)
            if isinstance(status, str):
                counts[status] += n
                continue
            counts['both_unresolved'] += n
            for field, value in status:
                counts[field] += n * int(value)
            if example is None:
                example = dict(path=path, alternatives=witness)
        assert sum(counts[k] for k in ('already_known', 'already_resolved', 'both_unresolved')) == 2048
        result[str(30 + target - 12)] = dict(counts=dict(counts), example=example)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

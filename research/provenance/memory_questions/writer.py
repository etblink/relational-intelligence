"""Exact checks for a bounded memory writer. Python 3.12, assertions required."""
from collections import defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
BASE = Path(__file__).resolve().parents[1]


def read(name, digest):
    raw = (BASE / name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)


data = read('revision_memory/composed.json',
            '7c747dcaa92aacd3d693d56e7d76c1045c40e2fb8f8cf4a1c0c04be0534c4f27')
ref = read('selective_revision/key.json',
           'd1e32ce889e1cace324ec3915c78263cb0c449bfcc0f7169e38ed3d1c4c0f9ce')
worlds = data['worlds']
assert worlds == ref['worlds'] and data['order'] == ['M1', 'M2', 'W1', 'W2']
table = data['table']
cases = data['codes']
assert len(set(table)) == len(table) == 86
assert len(cases) == 324 and cases.keys() == ref['status_by_case'].keys()
representative = {}
for c, (index, _) in cases.items():
    row = ref['status_by_case'][c]
    for k in range(4):
        other = ref['status_by_case'][c[:k] + '.' + c[k+1:]]
        row += ''.join(other[i:i+3] for i in range(0, 60, 4))
    assert table[index] == row and len(row) == 240
    representative.setdefault(index, c)
assert len(representative) == 86
offset = 4 * worlds.index('0123')
names = [f'{drop}/{w}/{claim}/{flag}'
         for drop in ['keep'] + data['order'] for w in worlds
         for claim in ('RLFT' if drop == 'keep' else 'RLF') for flag in 'PO']
assert len(names) == 480
families = defaultdict(list)
for i, row in enumerate(table):
    families[row[offset:offset+4]].append(i)
pairs = [p for group in families.values() for p in combinations(group, 2)]
all_pairs = (1 << len(pairs)) - 1


def bit(i, q):
    return table[i][q//2] in ('SC', 'OC')[q % 2]


# Columns with identical cuts in every family are interchangeable.
cuts = {}
for q in range(len(names)):
    mask = sum(1 << k for k, (a, b) in enumerate(pairs) if bit(a, q) != bit(b, q))
    if mask:
        cuts.setdefault(mask, q)
masks = list(cuts)


def greedy():
    remaining = all_pairs
    while remaining:
        best = max(masks, key=lambda m: (remaining & m).bit_count())
        assert remaining & best
        yield cuts[best]
        remaining &= ~best


def score(indices):
    buckets = defaultdict(set)
    for initial, ids in families.items():
        for i in ids:
            buckets[initial, tuple(bit(i, q) for q in indices)].add(i)
    ambiguous = {}
    witness = None
    for ids in buckets.values():
        cols = list(zip(*(table[i] for i in sorted(ids)), strict=True))
        gaps = [k for k, col in enumerate(cols) if len(set(col)) > 1]
        for i in ids:
            ambiguous[i] = len(gaps)
        if gaps and witness is None:
            a, b = next((a, b) for a, b in combinations(sorted(ids), 2)
                        if table[a][gaps[0]] != table[b][gaps[0]])
            witness = dict(cases=[representative[a], representative[b]],
                           query=names[2*gaps[0]].rsplit('/', 1)[0],
                           answers=[table[t][gaps[0]] for t in (a, b)])
    lost = [ambiguous[i] for i, _ in cases.values()]
    return dict(questions=[names[q] for q in indices], groups=len(buckets),
                fully_recoverable=lost.count(0), open_cells=sum(lost), witness=witness)


def fixed():
    # Enumerate all 2^18 subsets of distinct nonempty cuts.
    best, counts = None, [0] * (len(masks) + 1)
    for n in range(len(masks)+1):
        for subset in combinations(masks, n):
            covered = 0
            for m in subset:
                covered |= m
            if covered == all_pairs:
                counts[n] += 1
                if best is None:
                    best = [cuts[m] for m in subset]
    assert best is not None and score(best)['open_cells'] == 0
    return best, counts


@cache
def tree(ids, depth):
    if len(ids) == 1:
        return ids[0]
    if len(ids) > 2**depth:
        return None
    options = {}
    for q in cuts.values():
        no = tuple(i for i in ids if not bit(i, q))
        yes = tuple(i for i in ids if bit(i, q))
        if no and yes:
            options.setdefault((no, yes), q)
    for no, yes in sorted(options, key=lambda p: abs(len(p[0])-len(p[1]))):
        left = tree(no, depth-1)
        if left is not None:
            right = tree(yes, depth-1)
            if right is not None:
                return [names[options[no, yes]], left, right]
    return None


def adaptive():
    policies, depths, visits = {}, {}, []
    for initial, ids in sorted(families.items()):
        for d in range(len(ids)):
            decision = tree(tuple(ids), d)
            if decision is not None:
                depths[initial] = d
                policies[initial] = decision
                break
    assert depths.keys() == families.keys()
    for i, _ in cases.values():
        original = table[i][offset:offset+4]
        node = policies[original]
        steps = 0
        while isinstance(node, list):
            q = names.index(node[0])
            node = node[1+int(bit(i, q))]
            steps += 1
        assert node == i and steps <= depths[original]
        visits.append(steps)
    assert max(visits) == max(depths.values())
    return dict(depths=depths, worst=max(visits), total_questions=sum(visits),
                histories=len(visits), policies=policies)


def diagnostic():
    best, counts = fixed()
    path = list(greedy())
    two = [names.index(n) for n in ('keep/0112/R/P', 'keep/0121/F/P')]
    assert score(two)['groups'] == 17
    assert score([])['groups'] == 8
    assert score(path)['open_cells'] == 0
    return dict(distinct_cuts=len(cuts), pairs=len(pairs),
                unrestricted_bits=(max(map(len, families.values()))-1).bit_length(),
                initial=score([]), merger_control=score(two), greedy_five=score(path[:5]),
                greedy=score(path), fixed=score(best), complete_by_size=counts,
                adaptive=adaptive())


def evaluate(filename, budget):
    # Require a single list chosen before any case is revealed.
    choices = json.loads(Path(filename).read_text(encoding='utf-8'))
    allowed = {names[q] for q in cuts.values()}
    if (type(choices) is not list or len(choices) > budget or
            any(type(s) is not str or s not in allowed for s in choices)
            or len(set(choices)) != len(choices)):
        raise ValueError('Expected a JSON array of distinct permitted questions within budget')
    return score([names.index(s) for s in choices])


if __name__ == '__main__':
    if len(sys.argv) == 1:
        report = diagnostic()
    elif len(sys.argv) == 2:
        report = evaluate(sys.argv[1], len(fixed()[0]))
    else:
        raise SystemExit('Usage: python3 writer.py [selection.json]')
    print(json.dumps(report, indent=2, sort_keys=True))

"""Second implementation. Group the independent key directly without writer.py."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")
HERE = Path(__file__).resolve().parent
key = json.loads((HERE.parent / 'selective_revision/key.json').read_text())
primary = json.loads((HERE / 'results.json').read_text())
worlds = key['worlds']
answer = key['status_by_case']
responses = {}
for case, text in answer.items():
    row = {}
    for j, label in enumerate(['keep', 'M1', 'M2', 'W1', 'W2']):
        changed = case if not j else case[:j-1] + '.' + case[j:]
        for k, status in enumerate(answer[changed]):
            if j and k % 4 == 3:
                continue
            cell = (label, worlds[k//4], 'RLFT'[k % 4])
            row[cell] = status
    responses[case] = ''.join(row.values())
    assert len(row) == 240
positions = {'/'.join(k): i for i, k in enumerate(row)}
rows = sorted(set(responses.values()))
counts = Counter(responses.values())
assert len(rows) == 86 and sum(counts.values()) == 324
families = defaultdict(list)
for i, s in enumerate(rows):
    families[s[56:60]].append(i)
assert worlds[14] == '0123'


def yes(i, q):
    label, test = q.rsplit('/', 1)
    return rows[i][positions[label]] in {'P': 'CS', 'O': 'CO'}[test]


def equivalent_columns(groups):
    # Normalize by the first entry of each group. Complementing a column
    # inside a known group does not affect which histories it separates.
    columns = {}
    for label in positions:
        for test in 'PO':
            q = label + '/' + test
            signature = tuple(yes(i, q) != yes(g[0], q) for g in groups for i in g)
            if any(signature):
                columns.setdefault(signature, q)
    return list(columns.values())


questions = equivalent_columns(list(families.values()))
assert len(questions) == 18
all_names = [label + "/" + flag for label in positions for flag in "PO"]
vectors = {q: [int(yes(i, q)) << j for i in range(len(rows))]
           for j, q in enumerate(all_names)}


def complete(group, qs):
    codes = set()
    for i in group:
        code = sum(vectors[q][i] for q in qs)
        if code in codes:
            return False
        codes.add(code)
    return True


def universal(qs):
    return all(complete(g, qs) for g in families.values())


def best_for_group(group):
    # Keep global representatives. Every locally useful cut is among them.
    for size in range((len(group)-1).bit_length(), len(questions)+1):
        for qs in combinations(questions, size):
            if complete(group, qs):
                return qs
    raise AssertionError("No separating list")


def losses(qs):
    grouped = defaultdict(list)
    for initial, ids in families.items():
        for i in ids:
            grouped[initial, sum(vectors[q][i] for q in qs)].append(i)
    recovered = unresolved = 0
    for group in grouped.values():
        if len(group) == 1:
            recovered += counts[rows[group[0]]]
        else:
            unresolved += missing(tuple(group))
    return recovered, unresolved


@cache
def missing(group):
    weight = sum(counts[rows[i]] for i in group)
    cells = zip(*(rows[i] for i in group), strict=True)
    return weight * sum(len(set(column)) > 1 for column in cells)


def main():
    ways = {n: sum(universal(qs) for qs in combinations(questions, n)) for n in (9, 10)}
    assert ways == {9: 0, 10: 9}
    assert universal(primary['fixed']['questions'])
    assert universal(primary['greedy']['questions'])
    for rule in ('initial', 'merger_control', 'greedy_five'):
        s = primary[rule]
        assert losses(s['questions']) == (s['fully_recoverable'], s['open_cells'])
    five = {qs: losses(qs) for qs in combinations(questions, 5)}
    most = min(five, key=lambda q: (-five[q][0], five[q][1]))
    fewest = min(five, key=lambda q: (five[q][1], -five[q][0]))
    lists = {}
    fixed_total = tree_total = 0
    depths = {}
    for status, group in families.items():
        qs = best_for_group(group)
        lists[status] = qs
        depths[status] = len(qs)
        for i in group:
            fixed_total += len(qs) * counts[rows[i]]
            node = primary['adaptive']['policies'][status]
            steps = 0
            while isinstance(node, list):
                q, no, positive = node
                node = positive if yes(i, q) else no
                steps += 1
            assert node == i and steps <= 5
            tree_total += steps * counts[rows[i]]
    assert max(map(len, families.values())) == 20
    assert tree_total == primary['adaptive']['total_questions']
    return dict(complete=ways, five_checked=len(five),
                most_complete=dict(questions=most, recovered=five[most][0], open_cells=five[most][1]),
                fewest_open=dict(questions=fewest, recovered=five[fewest][0], open_cells=five[fewest][1]),
                per_status=lists, per_status_widths=depths, per_status_worst=max(depths.values()),
                per_status_total=fixed_total, tree_total=tree_total)


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))

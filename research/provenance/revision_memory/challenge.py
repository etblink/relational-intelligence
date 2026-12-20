"""Post-primary challenge specified in FOLLOWUP.md. No training or sampling."""
from itertools import combinations
import json
from pathlib import Path

from study import ORDER, encode, groups, source
import score

HERE = Path(__file__).resolve().parent
NAMES = ORDER + ('later Ring',)
FINDINGS = ('M1', 'M2', 'W1', 'W2')


def probes(table, ids, worlds):
    start = worlds.index('0123')
    columns = list(range(4 * len(worlds)))

    def key(row, subset):
        return (row[start],) + tuple(row[q//4][q%4] in 'SC' for q in subset)

    # Within a status, opposition cannot change on a source merge.
    for row in table:
        assert all([s in 'OC' for s in after] == [s in 'OC' for s in row[start]]
                   for after in row)
    counts, solutions = {}, []
    for width in (1, 2):
        candidates = list(combinations(columns, width))
        valid = [qs for qs in candidates if len({key(r, qs) for r in table}) == len(table)]
        counts[width] = dict(tested=len(candidates), valid=len(valid))
        solutions.extend(valid)
    report = dict(counts=counts)
    if solutions:
        qs = solutions[0]
        decoder = {key(row, qs): i for i, row in enumerate(table)}
        for case, idx in ids.items():
            recovered = table[decoder[key(table[idx], qs)]]
            by_world = dict(zip(worlds, recovered, strict=True))
            assert ''.join(by_world[w] for w in score.PARTITIONS) == score.KEY['status_by_case'][case]
        report['example'] = [(worlds[q//4], NAMES[q%4]) for q in qs]
        report['verified_cases'] = len(ids)
    return report


def test(data, ids):
    readings = {r.code()[:-1]: r for r in source.readings(data) if not r.shared}
    i = 4 * score.PARTITIONS.index('0123')
    outcomes = {}
    for case in sorted(ids):
        packet, code = case.split('/')
        full = source.snapshot(data, packet, 'now')
        after = []
        for k, finding in enumerate(FINDINGS):
            rows = {label: r for label, r in full.items() if label != finding}
            assert (finding in full) == (packet[k] != '.')
            replay = source.evaluate(rows, readings[code], data['proposals'])
            status = ''.join(replay[n].status for n in ORDER)
            masked = packet[:k] + '.' + packet[k+1:] + '/' + code
            assert status == score.KEY['status_by_case'][masked][i:i+3]
            after.append(status)
        outcomes[case] = tuple(after)

    stats = {}
    for j, name in enumerate(FINDINGS + ('all_single_removal_answers',)):
        def target(c):
            return outcomes[c] if j == len(FINDINGS) else outcomes[c][j]

        grouped = groups((ids[c], target(c)) for c in ids)
        examples = []
        for a, b in combinations(sorted(ids), 2):
            if ids[a] != ids[b] or target(a) == target(b):
                continue
            if j < len(FINDINGS) and '.' in (a[j], b[j]):
                continue
            examples.append((a, b))
        # Prefer a collision even with the same packet and the same named record.
        if examples:
            a, b = min(examples, key=lambda pair: (pair[0][:4] != pair[1][:4], pair))
            witness = dict(cases=[a, b], merge_class=ids[a], after=[target(a), target(b)])
        else:
            witness = None
        states = sum(map(len, grouped.values()))
        stats[name] = dict(states=states, fixed_bits=(states-1).bit_length(),
                           split_classes=sum(len(s) > 1 for s in grouped.values()),
                           witness=witness)
    return dict(stats=stats, outcomes=outcomes, order=FINDINGS,
                actual_removals=sum(4 - c[:4].count('.') for c in ids))


def main():
    raw = json.loads((HERE / 'receipt.json').read_text())
    data = source.load()
    table, ids, _ = encode(data)
    assert ids == raw['case_to_index']
    assert [list(row) for row in table] == raw['response_table']
    return dict(questions=probes(table, ids, raw['world_order']), withdrawals=test(data, ids))


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))

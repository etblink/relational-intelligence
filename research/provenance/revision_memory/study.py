"""Finite revision memory test. Run with assertions, Python 3.12, no dependencies."""
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
BASE = Path(__file__).resolve().parents[1] / 'selective_revision'
PINS = {
    'key.json': 'd1e32ce889e1cace324ec3915c78263cb0c449bfcc0f7169e38ed3d1c4c0f9ce',
    'policy.py': 'd2a415cebaa6a8cf2c247a4318dbceaf947df9d68e0826f352aa11479896ae00',
    'observe.py': '0da826379cc570cd71768ebc7a92f7dd4064b4c03da894fe5112a19eaddbc5ae',
    'score.py': 'a1538a864d0ce9266c16134a40ee899f4f63d6d0bd472c34b50ce1ad6e33b0c3',
}
for name, digest in PINS.items():
    assert sha256((BASE / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(BASE))
from observe import observe, source
from policy import PAIRS, WORLDS, values

BLOCK = PAIRS.index((2, 3))
ORDER = ('Ring', 'Lake', 'Fold')


def root(rows, current):
    seen = set()
    while current not in seen:
        seen.add(current)
        matches = [r for r in rows if r['id'] == current]
        if len(matches) != 1:
            return None
        row = matches[0]
        if row['kind'] == 'finding' and 'of' not in row:
            return current
        if row['kind'] != 'copy' or not row.get('of'):
            return None
        current = row['of']
    return None


def ancestry(data):
    rows = data['old'] + data['imports'] + data['extras']

    def check(x, y, records=rows):
        a, b = root(records, x), root(records, y)
        if None in (a, b):
            return 'unusable'
        return 'shared' if a == b else 'open'

    def alter(**fields):
        return [dict(r, **fields) if r['id'] == 'D1' else r for r in rows]

    tests = {
        'catalogue': check('D1', 'G1'), 'newsletter': check('D2', 'G2'),
        'different_records': check('D1', 'D2'),
        'different_labels': check('D1', 'G1', alter(origin='weaving')),
        'same_label': check('M1', 'M2'),
        'lost_link': check('D1', 'G1', alter(of=None)),
        'absent_parent': check('D1', 'G1', alter(of='missing')),
        'cycle': check('D1', 'G1', alter(of='D1')),
        'conflict': check('D1', 'G1', rows + [dict(id='D1', kind='copy', of='G2')]),
    }
    for a, b in product(('M1', 'M2'), ('W1', 'W2')):
        tests[a + '/' + b] = check(a, b)
    for k, v in tests.items():
        expected = 'open'
        if k in ('catalogue', 'newsletter', 'different_labels'):
            expected = 'shared'
        elif k in ('lost_link', 'absent_parent', 'cycle', 'conflict'):
            expected = 'unusable'
        assert v == expected
    return tests


def encode(data):
    # Use no score data or true future partition. These rows form a public table.
    cases, responses, withdrawals = {}, set(), {}
    for reading in source.readings(data):
        if reading.shared:
            continue
        for signs in product('.+-', repeat=4):
            packet = ''.join(signs)
            case = packet + '/' + reading.code()[:-1]
            cache, old, _ = observe(data, packet, reading)
            row = tuple(values(cache, m) for m in WORLDS)
            assert row[WORLDS.index(0)] == old
            cases[case] = row
            responses.add(row)
            records = source.snapshot(data, packet, 'withdraw_count')
            new = source.evaluate(records, reading, data['proposals'])
            withdrawals[case] = ''.join(new[n].status for n in ORDER)
    table = sorted(responses)
    return table, {c: table.index(r) for c, r in cases.items()}, withdrawals


def groups(pairs):
    out = defaultdict(set)
    for k, v in pairs:
        out[k].add(v)
    return out


def consensus(rows):
    return ''.join(col[0] if len(set(col)) == 1 else '?' for col in zip(*rows, strict=True))


def visible(world, blocked):
    return tuple(world[i] == world[j] for i, j in PAIRS if not blocked or (i, j) != (2, 3))


def measure(table, ids, key, blocked, status_only):
    # Decoder sees the stored state and permitted replies only.
    start = WORLDS.index(0)
    states = [row[start] if status_only else k for k, row in enumerate(table)]
    mask = ~(1 << BLOCK) if blocked else -1
    buckets = groups(((states[k], m & mask), cell)
                     for k, row in enumerate(table)
                     for m, cell in zip(WORLDS, row, strict=True))
    decoder = {idx: consensus(cells) for idx, cells in buckets.items()}

    # Independent grouping from the earlier key, using strings instead of masks.
    worlds = key['worlds']
    baseline = worlds.index('0123')
    truth = key['status_by_case']
    def label(c):
        text = truth[c]
        return text[4*baseline:4*baseline+4] if status_only else text
    ref = groups(((label(c), visible(w, blocked)), text[4*i:4*i+4])
                 for c, text in truth.items() for i, w in enumerate(worlds))
    counts = [0] * 4
    histories = 0
    for case, k in ids.items():
        for i, w in enumerate(worlds):
            bits = sum(int(b) << t for t, b in enumerate(visible(w, False)))
            answer = decoder[states[k], bits & mask]
            choices = ref[label(case), visible(w, blocked)]
            actual = truth[case][4*i:4*i+4]
            assert choices == buckets[states[k], bits & mask]
            for j, a in enumerate(answer):
                variable = any(r[j] != actual[j] for r in choices)
                assert a == ('?' if variable else actual[j])
                counts[j] += int(a == '?')
            histories += int('?' in answer)
    return dict(open=sum(counts), by_decision=counts, cases_with_open=histories,
                settled=4*len(worlds)*len(ids)-sum(counts))


def main():
    data = source.load()
    copies = ancestry(data)
    table, ids, withdrawals = encode(data)
    # score.prepare checks each frozen outcome against full Aster replay.
    import score
    replay = score.prepare()
    assert ids.keys() == replay.keys() and len(ids) == 324
    assert len(WORLDS) == 15
    for case, idx in ids.items():
        assert tuple(table[idx][WORLDS.index(m)] for m in score.MASKS) == replay[case][3]

    orig = WORLDS.index(0)
    families = groups((r[orig], k) for k, r in enumerate(table))
    largest = max(map(len, families.values()))
    results = {}
    for blocked, short in product((False, True), repeat=2):
        name = ('blocked' if blocked else 'full') + ('_statuses' if short else '_responses')
        results[name] = measure(table, ids, score.KEY, blocked, short)
    assert results['full_responses']['open'] == 0
    assert results['blocked_responses']['open'] == 144

    def example(withdraw):
        for a, b in product(sorted(ids), repeat=2):
            x, y = table[ids[a]], table[ids[b]]
            if a >= b or x[orig] != y[orig]:
                continue
            if withdraw:
                if x == y and withdrawals[a] != withdrawals[b]:
                    return [a, b, x[orig], 'withdraw_count', withdrawals[a], withdrawals[b]]
            else:
                for s in ['0122'] + score.PARTITIONS:
                    j = WORLDS.index(score.mask(s))
                    if x[j] != y[j]:
                        return [a, b, x[orig], s, x[j], y[j]]
        return None

    extra = groups((ids[c], v) for c, v in withdrawals.items())
    compatible = groups((visible(w, True), w) for w in score.PARTITIONS)
    residual = sorted(sorted(s) for s in compatible.values() if len(s) > 1)
    determined = {kind: [w for w in score.PARTITIONS if
                  {a[2] == a[3] for a in compatible[visible(w, True)]} == {bit}]
                  for kind, bit in [('same', True), ('distinct', False)]}
    assert ['0122', '0123'] in residual
    return dict(
        ancestry=copies, unresolved_world_pairs=residual, indirect=determined,
        results=results, status_collision=example(False), withdrawal_collision=example(True),
        classes_split_by_withdrawal=sum(len(s) > 1 for s in extra.values()),
        states_for_both=sum(map(len, extra.values())),
        initial_states=len(families), response_states=len(table),
        largest_initial_family=largest, fixed_bits=(len(table)-1).bit_length(),
        extra_bits_given_status=(largest-1).bit_length(),
        table_bits=8*len(table)*len(WORLDS),
        world_order=[score.PARTITIONS[score.MASKS.index(m)] for m in WORLDS],
        response_table=table, case_to_index=ids,
        withdrawals=withdrawals,
    )


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

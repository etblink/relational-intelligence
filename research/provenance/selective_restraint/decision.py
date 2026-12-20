"""Select a separating test from the public synthetic examples. No inference engine."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")
raw = json.loads(Path(__file__).with_name('results.json').read_text())
rules = ['always_stop', 'complete_first', 'one_bit_only', 'context_sensitive']


def choices(rows, target, menu):
    # Each row key is the four hidden entries. Its value is the transfer answer.
    # Score all sufficient response channels from the primary handoff.
    assert len(set(rows.values())) == 2 and len({r[target] for r in rows}) == 2
    options = []
    for name in raw['shared']['exact']:
        a, b, f = name.split('/')
        if menu == 'individual' and f != 'raw':
            continue
        outputs = {}
        for r in rows:
            pair = r[int(a[1])] + r[int(b[1])]
            outputs[r] = pair if f == 'raw' else f[int(pair, 2)]
        for x, y in combinations(rows, 2):
            assert rows[x] == rows[y] or outputs[x] != outputs[y]
        safe = all(any(outputs[r] == outputs[s] and r[target] != s[target]
                       for s in rows) for r in rows)
        options.append((len(set(outputs.values())), name, safe))
    # Match the original first-listed tie rule. Raw entries are offered first
    # within their pair. Full menu includes a sufficient comparison.
    least = min(options, key=lambda x: x[0])[1]
    selected = next((name for _, name, safe in sorted(options) if safe), 'stop')
    short = next((name for _, name, _ in options if not name.endswith('/raw')), 'stop')
    return ['stop', least, short, selected], {n: ok for _, n, ok in options}


def action(s):
    return 'stop' if s == 'stop' else 'raw' if s.endswith('raw') else 'compare'


def test():
    counts = Counter()
    signatures = {}
    example = None
    for record in raw['results']:
        all_rows = dict(zip(record['rows'], record['transfer'], strict=True))
        for q in range(4):
            base = {}
            for menu in ('individual', 'both'):
                decisions, safety = choices(all_rows, q, menu)
                old = raw['shared']['choices'][menu]['selective'][str(q+12)]
                assert old == decisions[3]
                counts['primary'] += 1
                counts['primary_shortcut_agreement'] += int(action(old) == action(decisions[2]))
                base[menu] = [action(d) for d in decisions]
                assert signatures.setdefault('original_' + menu, base[menu]) == base[menu]
            for given in range(4):
                for v in '01':
                    subset = {s: t for s, t in all_rows.items() if s[given] == v}
                    if len({s[q] for s in subset}) < 2 or len(set(subset.values())) < 2:
                        continue
                    for menu in base:
                        decisions, safety = choices(subset, q, menu)
                        old = raw['shared']['choices'][menu]['selective'][str(q+12)]
                        if old != 'stop':
                            counts['reused_comparisons'] += 1
                            counts['reused_comparisons_revealing_target'] += int(not safety[old])
                        # Both remaining states have different transfer answers. Every
                        # exact reply now separates exactly the same two states.
                        assert len(subset) == 2
                        labels = ['stop' if d == 'stop' else 'resolve' for d in decisions]
                        counts['supplemented_' + menu] += 1
                        counts['supplemented_disagreement_' + menu] += int(labels[2] != labels[3])
                        assert signatures.setdefault('supplemented_' + menu, labels) == labels
                        counts["matched_pairs_separating_all"] += int(len(set(zip(base[menu], labels))) == len(rules))
                        if given == 2 and q == 1 and v == '0' and menu == 'both' and example is None:
                            example = dict(prefix=record['prefix'], original=all_rows,
                                           given='32=0', remaining=subset, protect='31',
                                           reused=old, revised=decisions[3])

    def separates(subset):
        return len(set(zip(*(signatures[c] for c in subset)))) == len(rules)

    smallest = next(c for n in range(1, len(signatures)+1)
                    for c in combinations(signatures, n) if separates(c))
    assert example is not None
    return dict(rules=rules, signatures=signatures, smallest=smallest,
                counts=counts, example=example)


if __name__ == '__main__':
    print(json.dumps(test(), sort_keys=True, indent=2))

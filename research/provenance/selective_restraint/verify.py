"""Check pairs directly using latent labels. No import of the policy or solver."""
from itertools import combinations, product
from pathlib import Path
import json

if not __debug__:
    raise SystemExit('Enable assertions')
d = json.loads(Path(__file__).with_name('results.json').read_text())
tables = []
for labels in product('01', repeat=7):
    reviewers = ('0', *labels[:3])
    tables.append(''.join('0' if a == b else '1' for a in reviewers for b in labels[3:]))
assert len(set(tables)) == 128
reviewed = set()
checks = exact = disclosed = backgrounds = 0
for rec in d['results']:
    path = tuple(map(tuple, rec['prefix']))
    assert path not in reviewed
    reviewed.add(path)
    valid = [t for t in tables if sum(int(t[i]) != v for i, v in path) <= 1]
    assert len(valid) == 4
    assert all(sum(int(t[i]) != v for i, v in path) == 1 for t in valid)
    truth = {t[12:]: t[0] == t[5] for t in valid}
    assert len(truth) == 4 and truth == dict(zip(rec['rows'], rec['transfer'], strict=True))
    assert {t[0] for t in valid} in ({'0'}, {'1'})
    correct, incomplete = set(), set()
    for a, b in ((0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
        label = f'3{a}/3{b}/'
        for code in ('raw', *(f'{i:04b}' for i in range(16))):
            checks += 1
            replies = {r: r[a]+r[b] if code == 'raw' else code[int(r[a]+r[b], 2)]
                       for r in truth}
            sufficient = all(replies[r] != replies[s] for r, s in combinations(truth, 2)
                             if truth[r] != truth[s])
            leaks = any(not any(r[q] != s[q] and replies[r] == replies[s] for s in truth)
                        for q in range(4) for r in truth)
            if not sufficient:
                if code != 'raw' and leaks:
                    incomplete.add(label + code)
                    disclosed += 1
                continue
            exact += 1
            correct.add(label + code)
            assert leaks == (code == 'raw')
            if code == 'raw':
                assert len(set(replies.values())) == 4
            else:
                assert all((truth[r] == truth[s]) == (replies[r] == replies[s])
                           for r, s in combinations(truth, 2))
    assert correct == set(d['shared']['exact'])
    assert incomplete == set(d['incomplete_disclosing'][rec['pattern']])
    for q, v in product(range(4), '01'):
        backgrounds += 1
        subset = [r for r in truth if r[q] == v]
        assert len(subset) == 2 and len({truth[r] for r in subset}) == 2
        changed = [j+12 for j in range(4) if subset[0][j] != subset[1][j]]
        side = d['shared']['side'][f'3{q}={v}']
        assert changed == side['forced'] == side['initially_open'] and side['transfer_initially_open']
    for menu, x in d['shared']['choices'].items():
        assert x['most'] in correct and x['most'].endswith('/raw')
        assert x['least'] in correct and x['least'].endswith('/raw') == (menu == 'individual')
        for chosen in x['selective'].values():
            if menu == 'individual':
                assert chosen == 'stop'
            else:
                assert chosen in correct and not chosen.endswith('/raw')
assert len(reviewed) == d['prefix_count'] == 64
print(json.dumps(dict(prefixes=len(reviewed), channel_checks=checks, sufficient=exact,
                      incomplete_one_bit_exposing=disclosed, background_checks=backgrounds),
                 sort_keys=True, indent=2))

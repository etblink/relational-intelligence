"""Exact local disclosure test. No communication or model invocation."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
BASE = Path(__file__).resolve().parents[1]
assert sha256((BASE / 'scoped_inquiry/study.py').read_bytes()).hexdigest() == (
    'd7d65c32a1cb49423999d6a7f44a4432bae974b5bf3f653d254005f1cde72fff')
sys.path.insert(0, str(BASE))
from scoped_inquiry import study as prior

ROW = tuple(range(12, 16))


def partition(states, labels):
    groups = defaultdict(list)
    for i in states:
        groups[labels[i]].append(i)
    return list(groups.values())


def known(group, column):
    return len({column[i] for i in group}) == 1


def measure(states, target, columns, message):
    cells = partition(states, message)
    reveals = {q for q in ROW if not known(states, columns[q])
               and any(known(g, columns[q]) for g in cells)}
    extra = sum(target[i] == target[j] and message[i] != message[j]
                for i, j in combinations(states, 2))
    return dict(exact=all(known(g, target) for g in cells),
                exposes=sorted(reveals), extra=extra, blocks=len(cells))


def observations(path, columns):
    for x, y in combinations(ROW, 2):
        allowed = prior.legal(path, x, 15) and prior.legal(path + ((x, 0),), y, 15)
        # Second implementation of accounting, without attaching a reply.
        cells = [q for q, _ in path] + [x, y]
        valid = (len(set(cells)) == len(cells) <= 11 and 0 not in cells
                 and max(Counter(q//4 for q in cells).values()) <= 3
                 and sum(q % 4 < 2 for q in cells) <= 5)
        assert bool(allowed) == valid
        if not allowed:
            continue
        pair = tuple(2*a+b for a, b in zip(columns[x], columns[y], strict=True))
        title = f'3{x%4}/3{y%4}'
        yield title + '/raw', pair
        for n in range(16):
            word = f'{n:04b}'
            yield title + '/' + word, tuple(int(word[v]) for v in pair)


def analyze(path):
    live = prior.admissible(path)
    assert len(live) == 4 and all(e == 1 for _, e in live)
    states = tuple(range(len(live)))
    t = tuple(w[0] == w[5] for w, _ in live)
    columns = {q: tuple(w[q] for w, _ in live) for q in ROW}
    assert not known(states, t) and not any(known(states, col) for col in columns.values())
    messages = dict(observations(path, columns))
    scores = {k: measure(states, t, columns, v) for k, v in messages.items()}
    raw = [k for k in scores if k.endswith('/raw')]
    one = [k for k in scores if k not in raw]
    assert len(raw) == 5 and len(one) == 80
    exact = [k for k, v in scores.items() if v['exact']]
    for k in exact:
        for g in partition(states, messages[k]):
            assert all(t[i] == t[g[0]] for i in g)
    menu_stats = {}
    for mode, offered in [('individual', raw), ('both', list(messages))]:
        complete = [k for k in offered if k in exact]
        assert complete
        most = max(complete, key=lambda k: scores[k]['blocks'])
        least = min(complete, key=lambda k: scores[k]['extra'])
        choices = {}
        for q in ROW:
            good = [k for k in complete if q not in scores[k]['exposes']]
            choices[q] = min(good, key=lambda k: scores[k]['extra']) if good else 'stop'
        menu_stats[mode] = dict(most=most, least=least, selective=choices,
                                always_stop='stop')

    # An observer's side information is unknown to the sender. Check every
    # possible value of each one already-known bit, with the same message.
    side = {}
    for q in ROW:
        for g in partition(states, columns[q]):
            before = [r for r in ROW if not known(g, columns[r])]
            necessary = measure(g, t, columns, t)['exposes']
            for k in exact:
                result = measure(g, t, columns, messages[k])
                assert result['exact'] and set(necessary) <= set(result['exposes'])
                if k in one:
                    assert result['exposes'] == necessary
            side[f'3{q%4}={columns[q][g[0]]}'] = dict(initially_open=before,
                forced=necessary, transfer_initially_open=not known(g, t))
    return dict(prefix=path, rows=[''.join(map(str, w[12:])) for w, _ in live],
                transfer=t, exact=exact, choices=menu_stats, side=side,
                incomplete_disclosing=[k for k in one if not scores[k]['exact']
                                       and scores[k]['exposes']])


def main():
    paths = Counter()
    for path, truth, _ in prior.records():
        if len({w[0] == w[5] for w, _ in prior.admissible(path)}) == 2:
            paths[path] += 1
            assert any(all(int(bool(truth & (1 << q))) == val for q, val in enumerate(w))
                       for w, _ in prior.admissible(path))
    records = [analyze(p) for p in sorted(paths)]
    assert len(paths) == 64 and set(paths.values()) == {4}
    summary = Counter()
    for r in records:
        for k in r['exact']:
            summary[k] += 1
    shared = {}
    for field in ('choices', 'exact', 'side'):
        assert all(r[field] == records[0][field] for r in records)
        shared[field] = records[0][field]
        for r in records:
            del r[field]
    patterns = sorted({tuple(r['incomplete_disclosing']) for r in records})
    for r in records:
        r['pattern'] = patterns.index(tuple(r.pop('incomplete_disclosing')))
    print(json.dumps(dict(prefix_count=len(paths), settings=sum(paths.values()),
                          exact_frequency=dict(summary), shared=shared,
                          incomplete_disclosing=patterns, results=records),
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

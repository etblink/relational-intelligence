"""Can a memory answering two separate questions answer their composition?"""
import json
from itertools import combinations
from pathlib import Path

from study import source, groups, ORDER
from challenge import FINDINGS
import score


def main():
    raw = json.loads(Path(__file__).with_name("challenge.json").read_text())
    data = source.load()
    readings = {r.code()[:-1]: r for r in source.readings(data) if not r.shared}
    key = score.KEY['status_by_case']
    worlds = score.PARTITIONS
    start = worlds.index('0123')
    separate, combined, before = {}, {}, {}
    for packet in sorted(raw['withdrawals']['outcomes']):
        signs, code = packet.split('/')
        original = source.snapshot(data, signs, 'now')
        initial = ''.join(score.full_replay(data, signs, score.Renamed(readings[code], w))
                          for w in worlds)
        assert initial == key[packet]
        before[packet] = initial[4*start:4*start+4]
        series = []
        for j, label in enumerate(FINDINGS):
            rows = {k: r for k, r in original.items() if k != label}
            masked = signs[:j] + '.' + signs[j+1:] + '/' + code
            for i, w in enumerate(worlds):
                result = source.evaluate(rows, score.Renamed(readings[code], w), data['proposals'])
                statuses = ''.join(result[n].status for n in ORDER)
                assert statuses == key[masked][4*i:4*i+3]
                assert initial[4*i+3] == key[masked][4*i+3]
                series.append(statuses)
        singles = series[start::len(worlds)]
        assert singles == raw['withdrawals']['outcomes'][packet]
        separate[packet] = initial + ''.join(singles)
        combined[packet] = initial + ''.join(series)

    classes = groups((separate[c], row) for c, row in combined.items())
    assert len(classes) == 76 and len(combined) == 324
    table = sorted(set(combined.values()))
    families = groups((before[c], row) for c, row in combined.items())
    by_status = {s: sorted(rows) for s, rows in families.items()}
    codes = {}
    for c, row in combined.items():
        i = table.index(row)
        j = by_status[before[c]].index(row)
        assert table[i] == by_status[before[c]][j] == row
        codes[c] = [i, j]

    def witness():
        for a, b in combinations(sorted(combined), 2):
            if separate[a] != separate[b] or combined[a] == combined[b]:
                continue
            for j, label in enumerate(FINDINGS):
                if "." in (a[j], b[j]):
                    continue
                for w in sorted(worlds, key=lambda w: -len(set(w))):
                    i = worlds.index(w)
                    p = 60 + 3*(15*j+i)
                    after = [combined[c][p:p+3] for c in (a, b)]
                    if after[0] != after[1]:
                        return dict(cases=[a, b], remove=label, world=w, after=after)
        return None

    widths = {s: len(rows) for s, rows in families.items()}
    return dict(states=len(table), fixed_bits=(len(table)-1).bit_length(),
                extra_bits_given_status=(max(widths.values())-1).bit_length(),
                family_sizes=widths, split_classes=sum(len(rows)>1 for rows in classes.values()),
                witness=witness(), table_bits=len(table)*len(table[0])*2,
                worlds=worlds, order=FINDINGS, table=table, codes=codes)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

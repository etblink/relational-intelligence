"""Check the learner's premises on exact degree interventions before reuse."""
from fractions import Fraction
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'withdrawal_discovery'))
from learner import learn


def test(rows):
    labels = sorted(rows)
    series = [[Fraction(x) for x in rows[k]] for k in labels]
    n = len(series[0])
    top = (1 << n) - 1
    denom = lcm(*(x.denominator for row in series for x in row))
    columns = [tuple(int(x * denom) for x in col) for col in zip(*series)]
    values = [(0,) * len(labels)]
    for mask in range(1, top+1):
        bit = mask & -mask
        prev = values[mask ^ bit]
        values.append(tuple(x+y for x,y in zip(prev, columns[bit.bit_length()-1])))

    equality = [tuple(x==y for x,y in zip(row,values[top])) for row in values]
    gross = []
    for row in values:
        gross.append([sum(x for k,x in zip(labels,row) if k.endswith('/'+name))
                      for name in ('mass','H','aux')])
    score = [400*m - 66*(16*a+h) for m,h,a in gross]
    positive = [v > 0 for v in score]
    guarded = [v and min(row) > 0 for row,v in zip(gross,positive)]
    edges = [(x, x | (1<<i)) for x in range(top+1) for i in range(n) if not x>>i & 1]
    assert all(all(not lo or hi for lo,hi in zip(equality[x],equality[y])) for x,y in edges)
    support = {label: [i for i,col in enumerate(columns) if col[j]]
               for j,label in enumerate(labels)}
    # Use the checked exact-recovery predicate. Validate the entire
    # learned extension against all masks, including never-queried labels.
    _, _, (trace, true, unknown), minimal = learn(n,len(labels),equality.__getitem__,True)
    assert not any(unknown)
    for j,label in enumerate(labels):
        assert minimal[j] == [sum(1<<i for i in support[label])]
        assert all(bool((true[j] >> x)&1)==row[j] for x,row in enumerate(equality))

    def describe(bits):
        violations = [(x,y) for x,y in edges if bits[x] and not bits[y]]
        chosen = max(violations, key=lambda pair: pair[1].bit_count(), default=None)
        return dict(passing=sum(bits), passing_incomplete=sum(bits[:-1]),
                    downward_flips=len(violations), witness=list(chosen) if chosen else None)

    # A cheap baseline treats all single-removal effects as necessary.
    single = [[i for i in range(n) if not equality[top ^ (1<<i)][j]]
              for j in range(len(labels))]
    assert single == [support[k] for k in labels]
    assert all(all(r[j] == all(mask>>i & 1 for i in single[j])
                   for j in range(len(labels))) for mask,r in enumerate(equality))
    return dict(single_removal_queries=n+1, guarded_pass_masks=[x for x in range(top+1) if guarded[x]],
                masks=top+1, cover_edges=len(edges), margin=describe(positive),
                margin_and_positive_totals=describe(guarded),
                exact_blocks=describe(list(map(all,equality))),
                exact_block_flips=[describe([r[j] for r in equality])['downward_flips']
                                   for j in range(len(labels))],
                minimal_retained_degrees=support, queries=list(trace), checked_labels=len(labels)*(top+1),
                cut_ratio=str(Fraction(score[top ^ (1 << 11)],score[top])))


def replay(receipt):
    """Recheck degree arithmetic from the derived receipt alone."""
    data = receipt["block_contributions_by_degree"]
    report = test(data)
    assert report == receipt["withdrawals"]
    checks = receipt["direct_checks"]
    assert set(map(int, checks)) == set(report["guarded_pass_masks"]) | set(report["margin"]["witness"])
    for key, record in checks.items():
        absent = [i for i in range(12) if not int(key)>>i & 1]
        assert absent == record["omitted"]
        totals = [sum(Fraction(v) for k,row in data.items() if k.endswith('/'+name)
                      for i,v in enumerate(row) if i not in absent) for name in ('mass','H','aux')]
        assert totals == list(map(Fraction,record["totals"]))
        m,h,a = totals
        assert 25*m - 66*(a+h/16) == Fraction(record["margin"])
        assert record["exact"] == (not absent)
    assert report["exact_blocks"]["passing"] == 1
    assert Fraction(checks["4095"]["margin"]) == Fraction(receipt["withdraw_11"]["full_margin"])
    assert Fraction(report["cut_ratio"]) == (Fraction(receipt["withdraw_11"]["cut_margin"])
                                            / Fraction(checks["4095"]["margin"]))
    print(f"Rechecked {report['checked_labels']} block labels and {len(checks)} direct records.")


if __name__ == "__main__":
    import json
    if not __debug__:
        raise SystemExit("Assertions required")
    replay(json.loads(Path(__file__).with_name("receipt.json").read_text()))

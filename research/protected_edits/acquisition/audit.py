"""Post-plan reconstruction of the decision file and effective-map control."""
import csv
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

import reference

HERE = Path(__file__).resolve().parent
# Separate transcription of the frozen menu. Each entry is x,y,price,radius.
DATA = dict(P=(1, 1, 0, F(1,20)), A=(1, 0, 1, F(1,20)), B=(0, 1, 4, F(1,100)),
            C=(0, F(1,4), 2, F(1,100)), D=(-1, 1, 3, F(1,20)),
            E=(0, 1, 1, F(1,5)), F=(2, 1, 2, F(1,100)))


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def evaluate(key, tol):
    rows = [tuple(map(F, DATA[i][:2])) for i in 'P'+key]
    radii = [DATA[i][3] for i in 'P'+key]
    w = reference.solve(rows, radii, tol)
    if w is None:
        return None
    check([sum(v*a for v, a in zip(w, col)) for col in zip(*rows)] == [0, 1], key)
    return sum(v*v for v in w), sum(abs(v)*e for v,e in zip(w, radii)), w


def main():
    menus = [''.join(p) for p in combinations('ABCDEF', 2)]
    tols = [F(x,100) for x in [1,2,3,5,10,20]]
    caps = [F(1,2), F(3,4), F(1), F(2), F(16)]
    counts = Counter()
    with (HERE/'decisions.csv').open(newline='') as f:
        records = list(csv.DictReader(f))
    check(len(records) == len(menus)*len(tols)*len(caps), 'length')
    for rec, (m,t,l) in zip(records, product(menus, tols, caps)):
        check((rec['menu'], F(rec['error_cap']), F(rec['norm_squared_cap'])) == (m,t,l), rec)
        keys = [m[0], m[1], m]
        price = {k: sum(DATA[i][2] for i in k) for k in keys}
        feasible = {k: evaluate(k,t) for k in keys}
        allowed = [k for k in keys if feasible[k] and feasible[k][0] <= l]
        ideal = [k for k in keys if feasible[k] and evaluate(k,None)[0] <= l]
        effective = [k for k in keys if feasible[k] and l >= 1]

        def choose(subset):
            return min(subset, key=lambda k: (price[k],len(k),k), default='')

        best, alt = choose(allowed), choose(effective)
        check((rec['nominal'], rec['best_single'], rec['separate_caps'], rec['joint']) ==
              (choose(keys), choose([k for k in allowed if len(k)==1]), choose(ideal), best), rec)
        check(int(rec['nominal_pass']) == (choose(keys) in allowed), rec)
        columns = [rec[k] for k in ('price','weights_P_then_joint','worst_error','norm_squared')]
        if best:
            n, e, w = feasible[best]
            check(columns == [str(price[best]), ' '.join(map(str,w)), str(e), str(n)], rec)
        else:
            check(not any(columns), rec)
        counts['reconstructed'] += 1
        counts['effective_feasible'] += bool(alt)
        counts['effective_pair_required'] += len(alt) == 2
        counts['coefficient_only'] += bool(best and not alt)
        counts['effective_only'] += bool(alt and not best)
        counts['both_feasible'] += bool(best and alt)
        counts['both_infeasible'] += not (best or alt)
        counts['both_feasible_different_choice'] += bool(best and alt and best != alt)
        counts['pair_with_duplicate_rows'] += best == 'BE'
        counts['separate_false_accept'] += bool(ideal and not best)
    print(json.dumps(counts, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

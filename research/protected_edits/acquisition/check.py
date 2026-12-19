"""RWSP-02. Run python3 check.py from any directory. See PLAN.md."""
import csv
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

from sympy import Matrix
import reference


def require(ok, where):
    if not ok:
        raise AssertionError(where)


def fixtures():
    root = Path(__file__).resolve().parent
    data = json.loads((root.parent / 'witness.json').read_text())
    base = data['separate']['rows_on_X_Y']
    require(base == [[1, 0], [0, 1]], "archived order")
    library = {}
    for line in (root / 'PLAN.md').read_text().splitlines():
        if not line.startswith('| '):
            continue
        key, *rest = [s.strip() for s in line.strip('|').split('|')]
        if key not in list('PABCDEF'):
            continue
        a, b, price, radius = map(F, rest)
        row = tuple(a*x + b*y for x, y in zip(*base))
        library[key] = (row, price, radius)
    require(list(library) == list('PABCDEF'), 'plan rows')
    require(list(library['P'][0]) == data['pooled']['rows_on_X_Y'][0], 'P')
    return library


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def norm2(w):
    return dot(w, w)


def error(w, radii):
    return sum(abs(a)*b for a, b in zip(w, radii))


def fit(rows, radii, tol):
    # On the nonzero support of the optimum the box bound is locally linear.
    # Project zero onto each candidate affine face and retain feasible points.
    n = len(rows)
    best = None
    for width in range(1, n+1):
        for ids in combinations(range(n), width):
            equations = Matrix([rows[i] for i in ids]).T
            target = Matrix([0, 1])
            plain = equations.pinv()*target
            if equations*plain != target:
                continue
            candidates = [plain]
            if tol is not None and equations.rank() < width:
                for signs in product((-1, 1), repeat=width):
                    face = equations.col_join(Matrix([[s*radii[i] for i, s in zip(ids, signs)]]))
                    rhs = Matrix([0, 1, tol])
                    sol = face.pinv()*rhs
                    if face*sol == rhs:
                        candidates.append(sol)
            for local in candidates:
                w = [F(0)]*n
                for i, a in zip(ids, local):
                    w[i] = F(a)
                if tol is not None and error(w, radii) > tol:
                    continue
                if best is None or norm2(w) < norm2(best):
                    best = tuple(w)
    return best


def verify(rows, radii, tol, w):
    require(w == reference.solve(rows, radii, tol), (rows, radii, tol, w))
    if w is None:
        return
    require(tuple(dot(w, col) for col in zip(*rows)) == (0, 1), 'nominal response')
    worst = max(abs(dot(w, corner)) for corner in product(*[(-r, r) for r in radii]))
    require(worst == error(w, radii) and (tol is None or worst <= tol), 'corner')


def main():
    library = fixtures()
    tolerances = list(map(F, ['1/100', '1/50', '3/100', '1/20', '1/10', '1/5']))
    limits = list(map(F, ['1/2', '3/4', '1', '2', '16']))
    menus = [''.join(pair) for pair in combinations('ABCDEF', 2)]
    opts = ['', *'ABCDEF', *menus]
    costs, fits, minimum_error = {}, {}, {}
    for opt in opts:
        rows, prices, radii = zip(*(library[k] for k in 'P'+opt))
        costs[opt] = sum(prices)
        minimum_error[opt] = reference.smallest_error(rows, radii)
        for tol in [None, *tolerances]:
            w = fit(rows, radii, tol)
            verify(rows, radii, tol, w)
            fits[opt, tol] = w
            if tol is not None:
                require((w is not None) == (bool(opt) and minimum_error[opt] <= tol),
                        ('minimum error', opt, tol))
    require(all(fits['', t] is None for t in [None, *tolerances]), 'pooled alone')
    require(fits['B', F('1/100')] == (0, 1) and fits['E', F('1/100')] is None,
            'different errors')
    require(fits['C', F('1/20')] == (0, 4) and minimum_error['C'] == F('1/25'),
            'scale')
    require(fits['AB', F('3/100')] == (F(2,9), F(-2,9), F(7,9)), 'tradeoff')
    counts = Counter()
    table = {}
    output = csv.writer(sys.stdout, lineterminator='\n')
    output.writerow(['menu', 'error_cap', 'norm_squared_cap', 'nominal', 'nominal_pass',
                     'best_single', 'separate_caps', 'joint', 'price', 'weights_P_then_joint',
                     'worst_error', 'norm_squared'])
    for menu, tol, cap in product(menus, tolerances, limits):
        order = sorted([*menu, menu], key=lambda k: (costs[k], len(k), k))
        def passes(k):
            w = fits[k, tol]
            return w is not None and norm2(w) <= cap

        nominal = order[0]
        single = next((k for k in order if len(k) == 1 and passes(k)), None)
        optimistic = next((k for k in order if minimum_error[k] <= tol
                           and norm2(fits[k, None]) <= cap), None)
        joint = next((k for k in order if passes(k)), None)
        table[menu, tol, cap] = costs[joint] if joint else float('inf')
        counts['decisions'] += 1
        counts['nominal_pass'] += int(passes(nominal))
        counts['single_feasible'] += int(bool(single))
        counts['separate_false_accept'] += int(bool(optimistic) and not joint)
        counts['separate_invalid_pick'] += int(bool(optimistic) and not passes(optimistic))
        if joint:
            counts['joint_feasible'] += 1
            counts['pair_required'] += int(not single)
            counts['higher_price'] += int(costs[joint] > costs[nominal])
            counts['tie_repair'] += int(joint != nominal and costs[joint] == costs[nominal])
            w = fits[joint, tol]
            radii = [library[k][2] for k in 'P'+joint]
            details = [costs[joint], ' '.join(map(str,w)), error(w, radii), norm2(w)]
        else:
            counts['infeasible'] += 1
            details = ['']*4
        output.writerow([menu, tol, cap, nominal, int(passes(nominal)), single, optimistic,
                         joint, *details])
    for m, t, l in table:
        price = table[m,t,l]
        require(all(table[m,u,v] <= price for u in tolerances for v in limits
                    if u >= t and v >= l), 'monotonicity')
    require(table['AB', F('3/100'), F('3/4')] == 5, 'pair')
    require(table['AB', F('1/50'), F('3/4')] == float('inf'), 'no shared solution')
    require(table['BE', F('1/5'), F(1)] == 1, 'inclusive caps')
    counts['solution_comparisons'] = len(fits)
    counts['nonempty_solutions_checked'] = sum(w is not None for w in fits.values())
    print(json.dumps(counts, indent=2, sort_keys=True), file=sys.stderr)


if __name__ == '__main__':
    main()

"""Learn an affine acceptance criterion from trusted membership answers."""
from itertools import combinations
from sympy import Matrix, eye, ones, zeros


def discover(anchor, ask, budget=None):
    """The valid affine set contains anchor and lies in sum(x) = 1."""
    n = len(anchor)
    assert sum(anchor) == 1
    basis = eye(n)
    yes = zeros(0, n)
    no = []
    trace = []
    ceiling = n - 1

    def result(status):
        return dict(status=status, lower=yes.rows, upper=ceiling, trace=trace,
                    span=yes, anchor=tuple(anchor))

    for i, j in combinations(range(n), 2):
        step = basis[i, :] - basis[j, :]
        trial = yes.col_join(step)
        if trial.rank() == yes.rows:
            continue
        if budget is not None and len(trace) >= budget:
            break
        point = tuple(a + int(d) for a, d in zip(anchor, step))
        answer = ask(point)
        if type(answer) is not bool:
            raise ValueError("Expected a trusted Boolean")
        trace.append([i, j, answer])
        if answer:
            yes = trial
        else:
            no.append(step)
            ceiling = n - 2
        if any(yes.col_join(v).rank() == yes.rows for v in no):
            return result("inconsistent")
        if yes.rows == ceiling:
            return result("identified")
    return result("unresolved")


def compile_test(result):
    """Find the cheapest exact test using the pool and additional pair sums."""
    if result["status"] != "identified":
        return None
    directions = result["span"]
    n = directions.cols
    target = Matrix.hstack(*directions.nullspace()).T
    anchor = Matrix(result["anchor"])
    menu = list(combinations(range(n), 2))
    units = eye(n)
    for size in range(len(menu) + 1):
        for pairs in combinations(menu, size):
            obs = ones(1, n)
            for i, j in pairs:
                obs = obs.col_join(units[i, :] + units[j, :])
            if obs.rank() != obs.rows:
                continue  # redundant rows cannot be in a cheapest menu
            factors = target * obs.T * (obs * obs.T).inv()
            if factors * obs == target:
                return dict(pairs=pairs, factor=factors, expected=target*anchor,
                            normals=target)
    return None


def accepts(rule, point):
    readings = [sum(point)] + [point[i]+point[j] for i,j in rule["pairs"]]
    return rule["factor"] * Matrix(readings) == rule["expected"]

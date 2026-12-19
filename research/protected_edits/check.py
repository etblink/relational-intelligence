"""RWSP-01. Exact small matrices only. Python 3.10+, tested with SymPy 1.14."""
from collections import Counter
from itertools import product
import json

from sympy import Matrix, Rational, eye, zeros


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def direct_fit(x, r, b):
    """Separate reference for two input dimensions. Solve original column equations."""
    constraints = [(tuple(x.col(i)), r.col(i)) for i in range(x.cols)]
    constraints += [(tuple(b.col(i)), zeros(r.rows, 1)) for i in range(b.cols)]
    pivot = next(((v, y) for v, y in constraints if any(v)), None)
    if pivot is None:
        return all(y.is_zero_matrix for _, y in constraints)
    (a, c), first = pivot
    for (f, g), second in constraints:
        det = a*g - c*f
        if det:
            left, right = (g*first - c*second)/det, (a*second - f*first)/det
            break
    else:
        left = first/a if a else zeros(r.rows, 1)
        right = zeros(r.rows, 1) if a else first/c
    return all(u*left + v*right == y for (u, v), y in constraints)


def prepare(x, b):
    p = eye(x.rows) - b*b.pinv()
    require(p == p.T and p*p == p and (p*b).is_zero_matrix, "projector")
    z = p*x
    return p, z, z.pinv()*p, z.nullspace()


def conflict(r, basis):
    images = [r*v for v in basis]
    if not images:
        return 0, None
    return Matrix.hstack(*images).rank(), next(
        (v for v, y in zip(basis, images) if not y.is_zero_matrix), None)


def classify(x, r, b, free, keep):
    _, z, decoder, basis = keep
    k0, w0 = conflict(r, free[3])
    k, w = conflict(r, basis)
    d0, d = r*free[2], r*decoder
    e0, e = r - d0*x, r - d*x
    require(d*b == zeros(r.rows, b.cols), "protection")
    require((e*z.T).is_zero_matrix and (e0*x.T).is_zero_matrix, "normal equations")
    require((k0 == 0) == bool(e0.is_zero_matrix) == direct_fit(x, r, zeros(x.rows, 0)),
            "unrestricted decision")
    require((k == 0) == bool(e.is_zero_matrix) == direct_fit(x, r, b), "joint decision")
    for mat, rank, witness in [(x, k0, w0), (z, k, w)]:
        if rank:
            require((mat*witness).is_zero_matrix and not (r*witness).is_zero_matrix,
                    "missing defect")
    extra = e - e0
    require(sum(v*v for v in e) == sum(v*v for v in e0) + sum(v*v for v in extra),
            "squared residual split")
    require(k >= k0, "kernel nesting")
    if k0 == 0:
        exact = d + e*free[2]
        require(exact*x == r and (exact*b).rank() == k, "attaining extension")
    if k0:
        return "both" if not extra.is_zero_matrix else "representation_only"
    return "protection_only" if k else "feasible"


def grid():
    empty = zeros(2, 0)
    spaces = {"zero": empty, "axis1": eye(2)[:, 0], "axis2": eye(2)[:, 1],
              "plus": Matrix([1, 1]), "minus": Matrix([1, -1]), "all": eye(2)}
    counts = Counter()
    breakdown = {}
    requests = [Matrix(2, 2, a) for a in product((-1, 0, 1), repeat=4)]
    for name, b in spaces.items():
        local = Counter()
        for a in product((0, 1), repeat=4):
            x = Matrix(2, 2, a)
            free, keep = prepare(x, empty), prepare(x, b)
            for r in requests:
                try:
                    local[classify(x, r, b, free, keep)] += 1
                except Exception as err:
                    raise AssertionError((name, x, r)) from err
        counts.update(local)
        breakdown[name] = dict(local)
    require(sum(counts.values()) == 7776 and len(counts) == 4, "grid")
    return {"counts": dict(counts), "by_space": breakdown,
            "rank_attainment_checks": counts["feasible"] + counts["protection_only"]}


def controls():
    e1, e2 = eye(2)[:, 0], eye(2)[:, 1]
    x, r = Matrix.hstack(e1 + e2, e2), Matrix([[1, 0]])
    p, z, decoder, basis = prepare(x, e1)
    v = Matrix([1, -1])
    require(all(direct_fit(x[:, i], r[:, i], e1) for i in range(2))
            and not direct_fit(x, r, e1) and direct_fit(x, r, zeros(2, 0))
            and x*v == e1 and (z*v).is_zero_matrix and (r*v)[0] == 1, "joint conflict")
    require(prepare(x, Matrix.hstack(2*e1, -3*e1))[:3] == (p, z, decoder),
            "redundant non-unit basis")
    d = r*decoder
    require(d == Matrix([[0, Rational(1, 2)]]) and sum(a*a for a in r-d*x) == Rational(1, 2),
            "least squares")
    require(not direct_fit(Matrix.hstack(e2, e2), r, zeros(2, 0)), "collision")
    # The same shift on both outputs preserves their difference.
    shift = Matrix([[1, 1]])
    require(direct_fit(eye(2), shift, e1-e2) and not direct_fit(eye(2), shift, eye(2)),
            "difference vs endpoints")
    sensitivity = {}
    for eps in [1, Rational(1, 10), Rational(1, 100), Rational(1, 1000), 0]:
        column = e1 + eps*e2
        possible = direct_fit(column, Matrix([[1]]), e1)
        require(possible == bool(eps), "alignment")
        solution = prepare(column, e1)[2]
        if eps:
            require(solution == Matrix([[0, Rational(1)/eps]]) and (solution*column)[0] == 1,
                    "required magnitude")
        sensitivity[str(eps)] = str(solution[1]) if eps else "infeasible"
    return {"joint_witness": [1, -1], "best_protected_fit": [str(a) for a in d*x],
            "joint_squared_residual": "1/2", "difference_only_change": [1, 1],
            "near_alignment_required_norm": sensitivity,
            "redundant_basis_unchanged": True, "collision_infeasible": True}


if __name__ == "__main__":
    print(json.dumps({"controls": controls(), "grid": grid()}, indent=2, sort_keys=True))

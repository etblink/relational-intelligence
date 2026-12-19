"""Follow-up on the original two observables. Uses the archived coefficient file."""
import json
from pathlib import Path

from sympy import Matrix, eye, zeros

from check import prepare, require


def read_vectors():
    path = Path(__file__).resolve().parents[1] / "quantum_information" / "bfss_witness_scrambling_results.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    columns = []
    for name, degree in [("originalTerms", 2), ("transformedTerms", 6)]:
        vec = zeros(512, 1)
        for mask, (real, imag) in data[name]:
            require(mask.bit_count() == degree and real == 0, "unexpected phase or grade")
            vec[mask] += imag
        columns.append(vec)
    pair = Matrix.hstack(*columns)
    require(pair.T*pair == 3*eye(2), "normalized trace Gram")
    return pair


def evaluate():
    pair = read_vectors()
    x, y = pair[:, 0], pair[:, 1]
    results = {}
    for name, probes, expected in [
        ("original", x, "representation_only"),
        ("pooled", x+y, "protection_only"),
        ("separate", pair, "feasible"),
        ("transported", y, "feasible"),
    ]:
        signals = probes.T*pair/3
        keep, target = signals[:, 0], signals[:, 1]
        _, z, solution, _ = prepare(target, keep)
        if target.is_zero_matrix:
            kind = "representation_only"
        elif z.is_zero_matrix:
            kind = "protection_only"
        else:
            kind = "feasible"
            require(solution*signals == Matrix([[0, 1]]), "target and protection")
        require(kind == expected, name)
        require(all(s in (0, 1) for s in signals), "binary signals")
        results[name] = {"rows_on_X_Y": signals.tolist(), "decision": kind}
    return results


if __name__ == "__main__":
    print(json.dumps(evaluate(), default=int, indent=2, sort_keys=True))

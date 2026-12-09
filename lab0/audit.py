"""Structural and trace checker preparation, not an independent authorship claim.

Does not import the compiler, candidate evaluator, reference, or worklist.
Checks a serialized artifact against the validated input graph and exact
unsimplified occurrence contract, rather than merely comparing final outputs.
"""
import json
from .wire import canonical, sha, read_compile, read_vector

class AuditFailure(RuntimeError):
    pass

def require(test, reason):
    if not test:
        raise AuditFailure(reason)

def exact(a, b, reason):
    # Compare canonical JSON bytes: Python's bool == int equality is not
    # sufficient for checking serialized integer indices and constants.
    require(canonical(a) == canonical(b), reason)

def inspect(raw_compile, artifact):
    g = read_compile(raw_compile)
    require(type(artifact) is bytes and len(artifact) <= 2 * 1024 * 1024,
            "artifact byte cap")
    try:
        p = json.loads(artifact)
    except (ValueError, UnicodeError) as exc:
        raise AuditFailure("artifact parse") from exc
    require(type(p) is dict, "artifact object")
    require(set(p) == set(("schema", "graph_sha256", "admission_sha256",
                            "facts", "rules", "inputs", "unit", "nodes",
                            "rounds", "outputs")), "artifact keys")
    require(canonical(p) == artifact, "canonical artifact bytes")
    require(p["schema"] == "ri-c0-dag-v1", "artifact schema")
    require(p["graph_sha256"] == sha(g.graph_bytes) and
            p["admission_sha256"] == sha(g.admission_bytes), "input binding")
    exact(p["facts"], list(g.facts), "fact order")
    exact(p["rules"], [r.id for r in g.rules], "rule order")
    require(type(p["nodes"]) is list, "node list")
    require(type(p["rounds"]) is list and len(p["rounds"]) == len(g.facts),
            "round count")
    cursor = 0
    counts = {"input": 0, "const": 0, "add": 0, "shift": 0, "relu": 0, "sub": 0}
    logical = {"and": 0, "or": 0}
    def consume(expected):
        nonlocal cursor
        require(cursor < len(p["nodes"]), "missing primitive occurrence")
        exact(p["nodes"][cursor], expected, "primitive mismatch at " + str(cursor))
        counts[expected[0]] += 1
        cursor += 1
        return cursor - 1

    n = len(g.facts)
    previous = [consume(["input", j]) for j in range(n)]
    exact(p["inputs"], previous, "input wires")
    unit = consume(["const", 1]) if any(len(r.premises) == 0 for r in g.rules) else None
    exact(p["unit"], unit, "unit wire")

    # Consume each contiguous balanced tree in postorder. Independent leaf
    # occurrences are required even when their input indices are identical.
    def verify_interval(leaves, lo, hi, kind):
        length = hi - lo
        if length == 0:
            require(kind == "and" and unit is not None, "empty tree")
            return unit
        if length == 1:
            return leaves[lo]
        mid = lo + length // 2
        left = verify_interval(leaves, lo, mid, kind)
        right = verify_interval(leaves, mid, hi, kind)
        summed = consume(["add", left, right])
        shifted = consume(["shift", summed, -1])
        activation = consume(["relu", shifted])
        logical[kind] += 1
        if kind == "or":
            return consume(["sub", summed, activation])
        return activation

    for k, record in enumerate(p["rounds"]):
        require(type(record) is dict and set(record) == {"edge_roots", "state"},
                "round record keys")
        roots = []
        for rule in g.rules:
            leaves = [previous[u] for u in rule.premises]
            roots.append(verify_interval(leaves, 0, len(leaves), "and"))
        exact(record["edge_roots"], roots, "round edge-instance roots " + str(k))
        following = []
        for v in range(n):
            leaves = [previous[v]]
            for j, rule in enumerate(g.rules):
                if rule.target == v:
                    leaves.append(roots[j])
            following.append(verify_interval(leaves, 0, len(leaves), "or"))
        exact(record["state"], following, "round state " + str(k))
        previous = following
    exact(p["outputs"], previous, "output wires")
    require(cursor == len(p["nodes"]), "unconsumed primitive occurrences")
    a = n * sum(max(len(r.premises)-1, 0) for r in g.rules)
    o = n * len(g.rules)
    require(logical == {"and": a, "or": o}, "logical join count")
    require(counts["add"] == counts["shift"] == counts["relu"] == a+o and
            counts["sub"] == o, "primitive join count")
    # Edges are operand occurrences, not deduplicated producer/consumer pairs.
    operand_count = sum({"input":0, "const":0, "add":2, "shift":1,
                         "relu":1, "sub":2}[node[0]] for node in p["nodes"])
    return {
        "program_sha256": sha(artifact), "logical": logical,
        "primitive_counts": counts, "nodes": cursor,
        "operand_occurrences": operand_count, "artifact_bytes": len(artifact),
        "affine_coefficient_occurrences": 2*counts["add"]+counts["shift"]+2*counts["sub"],
        "bias_occurrences": counts["shift"], "literal_constants": counts["const"],
        "round_state_slots": n*n, "rule_root_slots": n*len(g.rules),
        "input_slots": n, "output_slots": n,
        "graph_bytes": len(g.graph_bytes), "admission_bytes": len(g.admission_bytes)
    }

def check_trace(artifact, raw_vector, receipt, structural_report):
    """Check every reported primitive against integer arithmetic.

    The caller must have obtained structural_report by inspecting these exact
    bytes against the independently validated compile input. This verifies a
    reported trace and identity; it is not an attestation of unobserved execution.
    """
    require(sha(artifact) == structural_report["program_sha256"] ==
            receipt.program_sha256, "executed program identity")
    require(sha(raw_vector) == receipt.vector_sha256, "executed vector identity")
    p = json.loads(artifact)
    vector = tuple(int(x) for x in read_vector(len(p["facts"]), raw_vector))
    require(len(receipt.values) == len(p["nodes"]), "trace length")
    expected = []
    for index, node in enumerate(p["nodes"]):
        op = node[0]
        if op == "input":
            x = vector[node[1]]
        elif op == "const":
            x = 1
        elif op == "add":
            x = expected[node[1]] + expected[node[2]]
        elif op == "shift":
            x = expected[node[1]] - 1
        elif op == "relu":
            x = max(0, expected[node[1]])
        elif op == "sub":
            x = expected[node[1]] - expected[node[2]]
        else:
            raise AuditFailure("unknown inspected primitive")
        value = receipt.values[index]
        require(type(value) is float and -1 <= x <= 2 and value == x,
                "trace primitive mismatch at " + str(index))
        expected.append(x)
    out = tuple(expected[i] for i in p["outputs"])
    require(all(x in (0, 1) for x in out), "non-Boolean expected output")
    require(len(out) == len(receipt.outputs) and
            all(type(y) is float and x == y for x, y in zip(out, receipt.outputs)),
            "trace/output association")
    return {"status": "ok"}

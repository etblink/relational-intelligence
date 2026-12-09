"""Evaluator-only source preparation; no CLI or automatic execution.

External independent implementation is injected only after exact-source and
rights disposition. This module does not import it, and never falls back to
local A. Calling the evaluation routines requires separately authorized L2.
"""
from dataclasses import dataclass
from hashlib import sha256
from itertools import zip_longest
import json
from . import audit, circuit, controls, manifest, reference, transport, worklist
from .wire import canonical, sha, read_case, read_compile, guard

class EvaluationFailure(RuntimeError):
    pass

def require(test, message):
    if not test:
        raise EvaluationFailure(message)

@dataclass(frozen=True)
class Independent:
    infer: object
    validate_vector: object
    validate_transport: object

def _ok(response):
    require(type(response) is dict and response == {"status": "ok"},
            "invalid success response")

def _members(response, facts):
    require(type(response) is dict and set(response) == {"status", "membership"}
            and response["status"] == "ok", "invalid membership response")
    out = response["membership"]
    require(type(out) is list and all(type(v) is str for v in out),
            "invalid membership shape")
    require(out == sorted(set(out)) and set(out) <= set(facts),
            "invalid membership association")
    return out

def _reject(response, stage):
    require(type(response) is dict and set(response) == {"status", "stage", "reason"}
            and response["status"] == "error" and response["stage"] == stage
            and type(response["reason"]) is str and bool(response["reason"]),
            "wrong rejection class or malformed response")

def check_materialized(stream, other_rows, other_canonical_row, expected_rows, expected_compiles, expected_digest):
    """L1 manifest-only preflight: compare every byte to separately authored rows.

    The caller must use a closed/reopened file, an independently sourced
    generator and a pinned digest; no inference or candidate execution.
    """
    digest = sha256()
    seen = set()
    compile_labels = set()
    count = 0
    absent = object()
    # Limit every line before allocating arbitrary manifest input.
    def lines():
        while True:
            raw = stream.readline(2 * 1024 * 1024 + 1)
            if not raw:
                return
            require(len(raw) <= 2 * 1024 * 1024 and raw.endswith(b"\n"),
                    "manifest line cap or missing LF")
            yield raw
    for raw, other in zip_longest(lines(), other_rows, fillvalue=absent):
        require(raw is not absent and other is not absent, "manifest length disagreement")
        require(raw == other_canonical_row(other) == canonical(other),
                "independent manifest byte disagreement")
        row = json.loads(raw)
        require(type(row) is dict and type(row.get("key")) is str and row["key"] not in seen,
                "missing/duplicate manifest label")
        seen.add(row["key"])
        if "compile_key" in row:
            require(type(row["compile_key"]) is str, "invalid compile label")
            compile_labels.add(row["compile_key"])
        digest.update(raw)
        count += 1
    require(count == expected_rows and len(compile_labels) == expected_compiles
            and digest.hexdigest() == expected_digest,
            "manifest count, compile labels or digest mismatch")
    return {"rows": count, "compilation_labels": len(compile_labels),
            "sha256": digest.hexdigest()}

def _compile(raw_compile):
    artifact = circuit.compile_request(raw_compile)
    require(type(artifact) is bytes, "compile rejected valid graph")
    return artifact, audit.inspect(raw_compile, artifact)

def _compile_raw(case):
    return canonical({k: case[k] for k in ("graph", "admission")})

def evaluate_valid(rows, independent, record):
    """One row per frozen valid label. Stop on first failure; no PASS adjudication.

    The future runner must first verify the actual read-only manifest against
    independently generated rows and pins, ensure process/resource isolation,
    record failures and independently reconcile the completed receipt ledger.
    record(event) is a caller-owned durable receipt sink. Any sink failure
    propagates. This source is not an execution authorization.
    """
    seen, completed_groups, origins = set(), set(), {}
    active_key = active_raw = artifact = structural = graph = None
    for row in rows:
        key = row["key"]
        require(key not in seen, "duplicate valid row")
        seen.add(key)
        case = row["case"]
        raw_case, raw_compile = canonical(case), _compile_raw(case)
        record({"kind": "start_valid", "key": key, "case_sha256": sha(raw_case)})
        g, seed = read_case(raw_case)
        expected_facts = tuple(sorted(v["id"] for v in case["graph"]["vertices"]
                                      if v["kind"] in ("fact", "signed")))
        require(g.facts == expected_facts, "fact index disagrees with input records")
        # Compiler receives only graph/admission. No case key or answer.
        if row["compile_key"] != active_key:
            if active_key is not None:
                completed_groups.add(active_key)
            active_key = row["compile_key"]
            require(active_key not in completed_groups, "noncontiguous compile group")
            active_raw, graph = raw_compile, read_compile(raw_compile)
            record({"kind": "start_compile", "key": active_key,
                    "input_sha256": sha(raw_compile)})
            artifact, structural = _compile(raw_compile)
            record({"kind": "compile", "key": active_key,
                    "input_sha256": sha(raw_compile),
                    "program": artifact.decode("ascii"), "audit": structural})
        require(active_raw == raw_compile and graph == g, "compile group input drift")
        independent_answer = _members(independent.infer(raw_case), graph.facts)
        local_answer = _members(reference.infer(raw_case), graph.facts)
        baseline = _members(worklist.infer(raw_case), graph.facts)
        vector_raw = circuit.encode_request(graph, canonical(case["seed_ids"]))
        require(type(vector_raw) is bytes, "seed rejected valid input")
        seed_set = set(case["seed_ids"])
        expected_vector = canonical([int(v in seed_set) for v in expected_facts])
        require(vector_raw == expected_vector, "seed encoding association")
        _ok(independent.validate_vector(vector_raw, len(graph.facts)))
        response, receipt = circuit.evaluate(graph, artifact, vector_raw)
        _ok(audit.check_trace(artifact, vector_raw, receipt, structural))
        computed = _members(response, graph.facts)
        require(computed == [v for v, bit in zip(expected_facts, receipt.outputs)
                             if bit == 1.0], "output decoding association")
        require(computed == baseline == local_answer == independent_answer,
                "membership disagreement at " + key)
        if row["expected_membership"] is not None:
            require(computed == row["expected_membership"], "named design label disagreement")
        origin_key, maps = row["origin_key"], row["transport"]
        if row["kind"] == "named" or origin_key == key:
            origins[key] = (raw_case, independent_answer)
        if origin_key is not None:
            require(origin_key in origins and maps is not None, "missing origin or map")
            origin_raw, original = origins[origin_key]
            _ok(transport.check(origin_raw, raw_case, canonical(maps)))
            _ok(independent.validate_transport(origin_raw, raw_case,
                                               maps["vertex_map"], maps["edge_map"]))
            require(independent_answer == sorted(maps["vertex_map"][v] for v in original),
                    "transported membership disagreement")
        else:
            require(maps is None, "map without origin")
        record({"kind": "valid", "key": key, "compile_key": active_key,
                "case_sha256": sha(raw_case), "vector_sha256": receipt.vector_sha256,
                "program_sha256": receipt.program_sha256,
                "membership": computed, "primitive_values": list(receipt.values),
                "output_values": list(receipt.outputs)})
    if active_key is not None:
        completed_groups.add(active_key)
    require(len(seen) == 66045 and len(completed_groups) == 9314, "incomplete valid schedule")
    return {"valid_rows": len(seen), "valid_compilations": len(completed_groups)}

def evaluate_invalid(rows, fixtures, independent, record, expected=42):
    """Reject at the declared boundary; unexpected exceptions fail the run."""
    seen = set()
    auxiliary_compiles = 0
    for row in rows:
        key, definition = row["key"], row["definition"]
        require(key not in seen, "duplicate invalid label")
        seen.add(key)
        record({"kind": "start_invalid", "key": key})
        inputs = manifest.expand_invalid(definition, fixtures)
        stage = definition["stage"]
        record({"kind": "invalid_inputs", "key": key,
                "input_sha256": {k: sha(v) for k, v in inputs.items()}})
        if "case_raw" in inputs:
            raw = inputs["case_raw"]
            responses = {"independent": independent.infer(raw),
                         "local_A": reference.infer(raw), "B": worklist.infer(raw),
                         "C": circuit.infer(raw)}
        elif "vector_raw" in inputs:
            raw_compile, vector = inputs["compile_raw"], inputs["vector_raw"]
            graph = read_compile(raw_compile)
            artifact, report = _compile(raw_compile)
            auxiliary_compiles += 1
            record({"kind": "auxiliary_compile", "key": key,
                    "input_sha256": sha(raw_compile), "program": artifact.decode("ascii"),
                    "audit": report})
            def invalid_vector():
                result, _ = circuit.evaluate(graph, artifact, vector)
                return result
            responses = {"independent": independent.validate_vector(vector, len(graph.facts)),
                         "C": guard(invalid_vector)}
        elif "mapping_raw" in inputs:
            origin, target = inputs["origin_raw"], inputs["target_raw"]
            maps = json.loads(inputs["mapping_raw"])
            responses = {"independent": independent.validate_transport(
                            origin, target, maps["vertex_map"], maps["edge_map"]),
                         "local": transport.check(origin, target, inputs["mapping_raw"])}
        else:
            raise EvaluationFailure("unknown invalid expansion")
        for response in responses.values():
            _reject(response, stage)
        record({"kind": "invalid", "key": key,
                "input_sha256": {k: sha(v) for k, v in inputs.items()},
                "responses": responses})
    require(len(seen) == expected, "incomplete invalid schedule")
    return {"invalid_rows": len(seen), "auxiliary_compilations": auxiliary_compiles}


def evaluate_numeric(record):
    """Eight isolated primitive-lowering controls, not graph artifacts."""
    for gate in ("and", "or"):
        nodes = [["input", 0], ["input", 1], ["add", 0, 1],
                 ["shift", 2, -1], ["relu", 3]]
        if gate == "or":
            nodes.append(["sub", 2, 4])
        artifact = canonical({"schema": "ri-c0-dag-v1", "facts": ["a", "b"],
                              "nodes": nodes, "outputs": [len(nodes)-1]})
        for x in (0, 1):
            for y in (0, 1):
                vector = canonical([x, y])
                total = x+y
                expected = [x, y, total, total-1, int(x == 1 and y == 1)]
                if gate == "or":
                    expected.append(int(x == 1 or y == 1))
                record({"kind": "start_numeric", "key": f"T/{gate}/{x}/{y}"})
                receipt = circuit.execute(artifact, vector)
                require(receipt.program_sha256 == sha(artifact) and
                        receipt.vector_sha256 == sha(vector), "unit receipt identity")
                require(len(receipt.values) == len(expected) and
                        all(type(v) is float and -1 <= v <= 2 and v == e
                            for v, e in zip(receipt.values, expected)),
                        "unit primitive trace")
                require(len(receipt.outputs) == 1 and type(receipt.outputs[0]) is float
                        and receipt.outputs[0] == float(expected[-1]), "unit output")
                record({"kind": "numeric", "key": f"T/{gate}/{x}/{y}",
                        "program": artifact.decode("ascii"), "vector": [x, y],
                        "values": list(receipt.values), "outputs": list(receipt.outputs)})
    return {"truth_table_entries": 8}

def evaluate_structural_controls(fixtures, independent, record):
    """Explicitly isolated invalid-structure path, never normal evaluation."""
    named = {r["id"]: r for r in fixtures["valid"]}
    require(len(named) == len(fixtures["valid"]), "duplicate named id")
    cases = {k: named[k]["case"] for k in ("C07a", "C07b", "C03a")}
    compiled = {k: _compile(_compile_raw(case)) for k, case in cases.items()}
    mutants = {
        "C07a": controls.omit_parallel_occurrence(compiled["C07a"][0], compiled["C07b"][0]),
        "C03a": controls.inplace_chain(compiled["C03a"][0]),
    }
    for name, mutant in mutants.items():
        case = cases[name]
        raw_case, raw_compile = canonical(case), _compile_raw(case)
        record({"kind": "start_structural_negative", "key": "S/"+name,
                "case_sha256": sha(raw_case)})
        graph, _ = read_case(raw_case)
        normal, report = compiled[name]
        vector = circuit.encode_request(graph, canonical(case["seed_ids"]))
        require(type(vector) is bytes, "control seed rejected")
        expected = _members(independent.infer(raw_case), graph.facts)
        accepted, receipt = circuit.evaluate(graph, normal, vector)
        _ok(audit.check_trace(normal, vector, receipt, report))
        require(_members(accepted, graph.facts) == expected, "normal control failed")
        try:
            audit.inspect(raw_compile, mutant)
        except audit.AuditFailure as rejection:
            reason = str(rejection)
            require(bool(reason), "empty audit diagnostic")
        else:
            raise EvaluationFailure("mutant accepted by structural audit")
        # Deliberate exception to ordinary pre-execution structural acceptance,
        # limited to these two fixture-derived falsifiers. No audit pass forged.
        observed, wrong_receipt = circuit.evaluate(graph, mutant, vector)
        require(wrong_receipt.program_sha256 == sha(mutant) and
                wrong_receipt.vector_sha256 == sha(vector), "mutant receipt identity")
        require(_members(observed, graph.facts) == expected,
                "mutant not membership-equivalent")
        record({"kind": "structural_negative", "key": "S/"+name,
                "normal_program": normal.decode("ascii"),
                "mutant_program": mutant.decode("ascii"),
                "audit_rejection": reason, "case_sha256": sha(raw_case),
                "vector_sha256": sha(vector), "normal_values": list(receipt.values),
                "mutant_values": list(wrong_receipt.values), "membership": expected})
    return {"structural_controls": 2, "auxiliary_compilations": 3,
            "normal_control_evaluations": 2, "mutant_evaluations": 2}

def supplemental_invalid_rows():
    """Separate pre-freeze regression inventory; does not change the 42 rows."""
    def edit(id_, stage, path, value):
        return {"key": "R/"+id_, "definition": {
            "id": id_, "base": "C08a", "kind": "case", "stage": stage,
            "edits": [{"op": "replace", "path": path, "value": value}]}}
    yield edit("R01", "graph", "/graph/vertices/0/kind", [])
    yield edit("R02", "graph", "/graph/edges/0/kind", {})
    yield edit("R03", "admission", "/admission/rules/0/kind", [])
    yield edit("R04", "parse", "/graph/vertices/0/semantic", "\ud800")
    yield {"key": "R/R05", "definition": {
        "id": "R05", "base": "C08a", "kind": "vector_raw",
        "stage": "vector", "raw": '[1,"\\ud800"]'}}
    yield edit("R06", "graph", "/graph/vertices/0/semantic", "\U00010000")

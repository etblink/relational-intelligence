"""Evaluator-only source preparation; no CLI or automatic execution.

External independent implementation is injected only after exact-source and
rights disposition. This module does not import it, and never falls back to
local A. Calling the evaluation routines requires separately authorized L2.
"""
from dataclasses import dataclass
from hashlib import sha256
from itertools import zip_longest
import json
from time import perf_counter_ns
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

def _detail(value):
    """Bounded diagnostic rendering of returned unexpected observations."""
    try:
        text = json.dumps(value, ensure_ascii=True, sort_keys=True, default=repr)
    except Exception:
        text = repr(value)
    return text[:2048]

def _bytes(value, message):
    if type(value) is not bytes:
        raise EvaluationFailure(message + ": " + _detail(value))

def _ok(response):
    if not (type(response) is dict and response == {"status": "ok"}):
        raise EvaluationFailure("invalid success response: " + _detail(response))

def _members(response, facts):
    if not (type(response) is dict and set(response) == {"status", "membership"}
            and response["status"] == "ok"):
        raise EvaluationFailure("invalid membership response: " + _detail(response))
    out = response["membership"]
    require(type(out) is list and all(type(v) is str for v in out),
            "invalid membership shape")
    require(out == sorted(set(out)) and set(out) <= set(facts),
            "invalid membership association")
    return out

def _reject(response, stage):
    if not (type(response) is dict and set(response) == {"status", "stage", "reason"}
            and response["status"] == "error" and response["stage"] == stage
            and type(response["reason"]) is str and bool(response["reason"])):
        raise EvaluationFailure("wrong rejection class or malformed response: " + _detail(response))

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

def timed(fn, *args):
    start = perf_counter_ns()
    result = fn(*args)
    return result, perf_counter_ns() - start

def _compile(raw_compile):
    artifact = circuit.compile_request(raw_compile)
    _bytes(artifact, "compile rejected valid graph")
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
    measurement_programs = {}
    for row in rows:
        key = row["key"]
        require(key not in seen, "duplicate valid row")
        seen.add(key)
        case = row["case"]
        raw_case, raw_compile = canonical(case), _compile_raw(case)
        record({"kind": "start_valid", "key": key, "case_sha256": sha(raw_case)})
        (g, seed), validation_ns = timed(read_case, raw_case)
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
            artifact, compilation_ns = timed(circuit.compile_request, raw_compile)
            _bytes(artifact, "compile rejected valid graph")
            record({"kind": "compile_artifact", "key": active_key,
                    "input_sha256": sha(raw_compile), "program": artifact.decode("ascii")})
            structural, audit_ns = timed(audit.inspect, raw_compile, artifact)
            if active_key in ("N/C03b", "N/C07a", "N/C08"):
                measurement_programs[active_key] = sha(artifact)
            record({"kind": "compile", "key": active_key,
                    "input_sha256": sha(raw_compile),
                    "program": artifact.decode("ascii"), "audit": structural,
                    "timing_ns": {"compile_with_validation": compilation_ns, "audit": audit_ns}})
        require(active_raw == raw_compile and graph == g, "compile group input drift")
        external_result, independent_ns = timed(independent.infer, raw_case)
        local_result, local_ns = timed(reference.infer, raw_case)
        baseline_result, baseline_ns = timed(worklist.infer, raw_case)
        record({"kind": "reference_outputs", "key": key,
                "external_A": external_result, "local_A": local_result, "B": baseline_result})
        independent_answer = _members(external_result, graph.facts)
        local_answer = _members(local_result, graph.facts)
        baseline = _members(baseline_result, graph.facts)
        vector_raw, encode_ns = timed(circuit.encode_request, graph, canonical(case["seed_ids"]))
        record({"kind": "encoded_seed", "key": key,
                "vector": vector_raw.decode("ascii") if type(vector_raw) is bytes else vector_raw})
        _bytes(vector_raw, "seed rejected valid input")
        seed_set = set(case["seed_ids"])
        expected_vector = canonical([int(v in seed_set) for v in expected_facts])
        require(vector_raw == expected_vector, "seed encoding association")
        _ok(independent.validate_vector(vector_raw, len(graph.facts)))
        (response, receipt), evaluate_ns = timed(circuit.evaluate, graph, artifact, vector_raw)
        record({"kind": "circuit_observed", "key": key, "response": response,
                "vector_sha256": receipt.vector_sha256, "program_sha256": receipt.program_sha256,
                "primitive_values": list(receipt.values), "output_values": list(receipt.outputs)})
        trace_check, trace_ns = timed(audit.check_trace, artifact, vector_raw, receipt, structural)
        _ok(trace_check)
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
            local_transport = transport.check(origin_raw, raw_case, canonical(maps))
            external_transport = independent.validate_transport(origin_raw, raw_case,
                                               maps["vertex_map"], maps["edge_map"])
            record({"kind": "transport_observed", "key": key,
                    "local": local_transport, "external": external_transport})
            _ok(local_transport)
            _ok(external_transport)
            require(independent_answer == sorted(maps["vertex_map"][v] for v in original),
                    "transported membership disagreement")
        else:
            require(maps is None, "map without origin")
        record({"kind": "valid", "key": key, "compile_key": active_key,
                "case_sha256": sha(raw_case), "vector_sha256": receipt.vector_sha256,
                "program_sha256": receipt.program_sha256,
                "membership": computed, "answers": {"external_A": independent_answer,
                    "local_A": local_answer, "B": baseline, "C": computed},
                "primitive_values": list(receipt.values), "output_values": list(receipt.outputs),
                "timing_ns": {"validation": validation_ns, "external_A_end_to_end": independent_ns,
                    "local_A_end_to_end": local_ns, "B_end_to_end": baseline_ns,
                    "encode": encode_ns, "C_evaluate_with_decode": evaluate_ns, "trace_audit": trace_ns}})
    if active_key is not None:
        completed_groups.add(active_key)
    require(len(seen) == 66045 and len(completed_groups) == 9314, "incomplete valid schedule")
    require(set(measurement_programs) == {"N/C03b", "N/C07a", "N/C08"},
            "missing measurement program identity")
    return {"valid_rows": len(seen), "valid_compilations": len(completed_groups),
            "measurement_program_sha256": measurement_programs}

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
            # Derive width from validated input records too, not only local index.
            compile_doc = json.loads(raw_compile)
            width = sum(v["kind"] in ("fact", "signed") for v in compile_doc["graph"]["vertices"])
            require(width == len(graph.facts), "invalid vector width association")
            responses = {"independent": independent.validate_vector(vector, width),
                         "C": guard(invalid_vector)}
        elif "mapping_raw" in inputs:
            origin, target = inputs["origin_raw"], inputs["target_raw"]
            maps = json.loads(inputs["mapping_raw"])
            responses = {"independent": independent.validate_transport(
                            origin, target, maps["vertex_map"], maps["edge_map"]),
                         "local": transport.check(origin, target, inputs["mapping_raw"])}
        else:
            raise EvaluationFailure("unknown invalid expansion")
        record({"kind": "invalid_observed", "key": key, "responses": responses})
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
                record({"kind": "numeric_observed", "key": f"T/{gate}/{x}/{y}",
                        "program": artifact.decode("ascii"), "vector": [x, y],
                        "program_sha256": receipt.program_sha256, "vector_sha256": receipt.vector_sha256,
                        "values": list(receipt.values), "outputs": list(receipt.outputs)})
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
    compiled = {}
    for key, case in cases.items():
        raw = _compile_raw(case)
        record({"kind": "start_control_compile", "key": "S/compile/"+key,
                "input_sha256": sha(raw)})
        compiled[key] = _compile(raw)
        artifact, report = compiled[key]
        record({"kind": "control_compile", "key": "S/compile/"+key,
                "input_sha256": sha(raw), "program": artifact.decode("ascii"), "audit": report})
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
        _bytes(vector, "control seed rejected")
        expected = _members(independent.infer(raw_case), graph.facts)
        accepted, receipt = circuit.evaluate(graph, normal, vector)
        _ok(audit.check_trace(normal, vector, receipt, report))
        require(_members(accepted, graph.facts) == expected, "normal control failed")
        record({"kind": "structural_mutant", "key": "S/"+name,
                "normal_program": normal.decode("ascii"), "mutant_program": mutant.decode("ascii"),
                "case_sha256": sha(raw_case), "vector_sha256": sha(vector)})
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
        record({"kind": "structural_observed", "key": "S/"+name,
                "audit_rejection": reason, "response": observed,
                "program_sha256": wrong_receipt.program_sha256,
                "vector_sha256": wrong_receipt.vector_sha256,
                "primitive_values": list(wrong_receipt.values), "output_values": list(wrong_receipt.outputs)})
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


def evaluate_wrong_transport(fixtures, independent, record):
    """Distinct-shape identity transport, deliberately wrong edge bijection."""
    case = next(r["case"] for r in fixtures["valid"] if r["id"] == "C03a")
    raw = canonical(case)
    vm = {v["id"]: v["id"] for v in case["graph"]["vertices"]}
    correct = {e["id"]: e["id"] for e in case["graph"]["edges"]}
    wrong = {**correct, "e0": "e1", "e1": "e0"}
    require(set(correct) == {"e0", "e1", "e2"}, "wrong-map fixture drift")
    key = "X/nonparallel-edge-swap"
    record({"kind": "start_wrong_transport", "key": key, "case_sha256": sha(raw)})
    _ok(transport.check(raw, raw, canonical({"vertex_map": vm, "edge_map": correct})))
    _ok(independent.validate_transport(raw, raw, vm, correct))
    a = independent.validate_transport(raw, raw, vm, wrong)
    b = transport.check(raw, raw, canonical({"vertex_map": vm, "edge_map": wrong}))
    record({"kind": "wrong_transport_observed", "key": key,
            "vertex_map": vm, "wrong_edge_map": wrong, "responses": {"external": a, "local": b}})
    _reject(a, "transport")
    _reject(b, "transport")
    record({"kind": "wrong_transport", "key": key, "case_sha256": sha(raw),
            "vertex_map": vm, "correct_edge_map": correct, "wrong_edge_map": wrong,
            "responses": {"external": a, "local": b}})
    return {"wrong_transport_controls": 1}

def measure_named(fixtures, independent, record, expected_programs):
    """Three fixed repetitions per named case; descriptive only.
    Timed endpoints include their declared boundary overhead. No speed threshold.
    Recompile every repetition; measure separately from valid compile labels.
    """
    from .wire import decode
    for name in ("C03b", "C07a", "C08a"):
        fixture = next(r for r in fixtures["valid"] if r["id"] == name)
        case = fixture["case"]
        group = "N/"+fixture["compile_group"]
        raw, comp = canonical(case), _compile_raw(case)
        for rep in range(3):
            key = f"M/{name}/{rep}"
            record({"kind": "start_measurement", "key": key, "case_sha256": sha(raw)})
            (graph, _), validation_ns = timed(read_case, raw)
            artifact, compile_ns = timed(circuit.compile_request, comp)
            _bytes(artifact, "measurement compile rejection")
            report, audit_ns = timed(audit.inspect, comp, artifact)
            require(sha(artifact) == expected_programs[group],
                    "repeated compilation differs from audited valid program")
            vector, encode_ns = timed(circuit.encode_request, graph, canonical(case["seed_ids"]))
            _bytes(vector, "measurement encode rejection")
            expected_vector = canonical([int(v in set(case["seed_ids"])) for v in graph.facts])
            require(vector == expected_vector, "measurement seed association")
            receipt, execute_ns = timed(circuit.execute, artifact, vector)
            response, decode_ns = timed(decode, graph, receipt.outputs)
            _ok(audit.check_trace(artifact, vector, receipt, report))
            a, a_ns = timed(independent.infer, raw)
            b, b_ns = timed(worklist.infer, raw)
            local_a, local_a_ns = timed(reference.infer, raw)
            record({"kind": "measurement_observed", "key": key,
                    "program": artifact.decode("ascii"), "vector_sha256": receipt.vector_sha256,
                    "program_sha256": receipt.program_sha256, "responses": {"C": response, "A": a,
                    "local_A": local_a, "B": b}, "primitive_values": list(receipt.values),
                    "output_values": list(receipt.outputs)})
            answer = _members(response, graph.facts)
            require(answer == _members(a, graph.facts) == _members(b, graph.facts)
                    == _members(local_a, graph.facts), "measurement membership")
            record({"kind": "measurement", "key": key, "case_sha256": sha(raw),
                    "program": artifact.decode("ascii"), "audit": report,
                    "vector_sha256": receipt.vector_sha256,
                    "program_sha256": receipt.program_sha256, "membership": answer,
                    "primitive_values": list(receipt.values),
                    "output_values": list(receipt.outputs),
                    "compile_key": group,
                    "timing_ns": {"validation": validation_ns, "compile_with_validation": compile_ns,
                        "audit": audit_ns, "encode": encode_ns, "C_execute": execute_ns,
                        "decode": decode_ns, "external_A_end_to_end": a_ns,
                        "local_A_end_to_end": local_a_ns, "B_end_to_end": b_ns}})
    return {"measurements": 9, "auxiliary_compilations": 9}


def _allocated(fn, *args):
    """Separate traced Python-allocation pass, not process RSS or timed latency."""
    import tracemalloc
    require(not tracemalloc.is_tracing(), "unexpected preexisting allocation tracer")
    tracemalloc.start()
    try:
        result = fn(*args)
        _, peak = tracemalloc.get_traced_memory()
        return result, peak
    finally:
        tracemalloc.stop()

def measure_memory_named(fixtures, independent, record, expected_programs):
    """One untimed allocation pass on each of the three fixed measurement cases."""
    for name in ("C03b", "C07a", "C08a"):
        fixture = next(r for r in fixtures["valid"] if r["id"] == name)
        case = fixture["case"]
        group = "N/"+fixture["compile_group"]
        key = "P/"+name
        raw, comp = canonical(case), _compile_raw(case)
        record({"kind": "start_memory", "key": key, "case_sha256": sha(raw)})
        (graph, _), validation_peak = _allocated(read_case, raw)
        artifact, compile_peak = _allocated(circuit.compile_request, comp)
        _bytes(artifact, "memory compile rejection")
        report, audit_peak = _allocated(audit.inspect, comp, artifact)
        require(sha(artifact) == expected_programs[group], "memory compile identity")
        vector, encode_peak = _allocated(circuit.encode_request, graph, canonical(case["seed_ids"]))
        _bytes(vector, "memory encode rejection")
        require(vector == canonical([int(v in set(case["seed_ids"])) for v in graph.facts]),
                "memory seed association")
        (response, receipt), evaluate_peak = _allocated(circuit.evaluate, graph, artifact, vector)
        a, a_peak = _allocated(independent.infer, raw)
        b, b_peak = _allocated(worklist.infer, raw)
        local_a, local_a_peak = _allocated(reference.infer, raw)
        record({"kind": "memory_observed", "key": key,
                "program": artifact.decode("ascii"), "program_sha256": receipt.program_sha256,
                "vector_sha256": receipt.vector_sha256,
                "primitive_values": list(receipt.values), "output_values": list(receipt.outputs),
                "responses": {"external_A": a, "local_A": local_a, "B": b, "C": response}})
        _ok(audit.check_trace(artifact, vector, receipt, report))
        answer = _members(response, graph.facts)
        require(answer == _members(a, graph.facts) == _members(b, graph.facts)
                == _members(local_a, graph.facts), "memory pass membership")
        record({"kind": "memory_measurement", "key": key, "compile_key": group,
                "case_sha256": sha(raw), "program_sha256": sha(artifact),
                "membership": answer, "metric": "peak_traced_python_bytes_per_call",
                "peak_bytes": {"validation": validation_peak, "compile_with_validation": compile_peak,
                    "audit": audit_peak, "encode": encode_peak, "C_evaluate_with_decode": evaluate_peak,
                    "external_A_end_to_end": a_peak, "local_A_end_to_end": local_a_peak,
                    "B_end_to_end": b_peak}})
    return {"memory_measurements": 3, "auxiliary_compilations": 3}

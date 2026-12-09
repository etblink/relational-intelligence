"""Evaluator receipt custody and exact event-schedule reconciliation.

No automatic execution. Reconciliation checks complete ordered event identity
and custody, not an independent reimplementation of the scientific checker.
"""
import hashlib
import json
import os
from itertools import zip_longest

MAX_LINE = 8 * 1024 * 1024
MAX_FILE = 512 * 1024 * 1024
ZERO = "0" * 64

def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True,
                       separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def _pairs(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate object key: " + key)
        out[key] = value
    return out

def parse(raw):
    def invalid(value):
        raise ValueError("nonstandard JSON: " + value)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                      parse_constant=invalid)

def lines(stream, limit=MAX_LINE):
    while True:
        raw = stream.readline(limit + 1)
        if not raw:
            return
        require(len(raw) <= limit and raw.endswith(b"\n"), "line cap or missing LF")
        yield raw

def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

def write_new(path, value):
    raw = canonical(value)
    with open(path, "xb") as stream:
        require(stream.write(raw) == len(raw), "short receipt write")
        stream.flush()
        os.fsync(stream.fileno())
    sync_directory(path.parent)
    return digest(raw)

class Ledger:
    def __init__(self, path):
        self.path = path
        self.stream = open(path, "xb")
        self.sequence = 0
        self.previous = ZERO
        self.byte_count = 0
        self.last_event = None
        sync_directory(path.parent)

    def __enter__(self):
        return self

    def record(self, event):
        require(type(event) is dict and type(event.get("kind")) is str
                and type(event.get("key")) is str, "event identity")
        payload = {"sequence": self.sequence, "previous_sha256": self.previous,
                   "event": event}
        chain = digest(canonical(payload))
        raw = canonical({**payload, "event_sha256": chain})
        require(len(raw) <= MAX_LINE and self.byte_count + len(raw) <= MAX_FILE,
                "ledger byte cap")
        require(self.stream.write(raw) == len(raw), "short event write")
        self.stream.flush()
        self.sequence += 1
        self.byte_count += len(raw)
        self.previous = chain
        self.last_event = (event["kind"], event["key"])
        # Bounded durability window; interrupted runs cannot qualify.
        if self.sequence % 128 == 0 or event["kind"] in ("failure", "complete"):
            os.fsync(self.stream.fileno())

    def __exit__(self, *exc):
        try:
            self.stream.flush()
            os.fsync(self.stream.fileno())
        finally:
            self.stream.close()
        return False

def events(path):
    previous = ZERO
    with open(path, "rb") as stream:
        for i, raw in enumerate(lines(stream)):
            item = parse(raw)
            require(type(item) is dict and set(item) == {
                "sequence", "previous_sha256", "event", "event_sha256"}, "ledger fields")
            require(canonical(item) == raw and type(item["sequence"]) is int
                    and item["sequence"] == i and item["previous_sha256"] == previous,
                    "ledger identity or chain ordering")
            payload = {k: v for k, v in item.items() if k != "event_sha256"}
            require(digest(canonical(payload)) == item["event_sha256"], "ledger chain hash")
            previous = item["event_sha256"]
            yield item

def planned_events(valid_rows, invalid_rows, supplement_rows):
    """Derive exact event order from verified input manifests, not a run count."""
    yield "begin", "run"
    group = None
    for row in valid_rows:
        key = row["key"]
        case_sha = digest(canonical(row["case"]))
        facts = sorted(v["id"] for v in row["case"]["graph"]["vertices"]
                       if v["kind"] in ("fact", "signed"))
        seeds = set(row["case"]["seed_ids"])
        vector = canonical([int(v in seeds) for v in facts])
        vector_sha = digest(vector)
        yield "start_valid", key, {"case_sha256": case_sha}
        if row["compile_key"] != group:
            group = row["compile_key"]
            compile_sha = digest(canonical({k: row["case"][k] for k in ("graph", "admission")}))
            for kind in ("start_compile", "compile_artifact", "compile"):
                yield kind, group, {"input_sha256": compile_sha}
        yield "reference_outputs", key
        yield "encoded_seed", key, {"vector": vector.decode("ascii")}
        yield "circuit_observed", key, {"vector_sha256": vector_sha}
        if row["origin_key"] is not None:
            yield "transport_observed", key
        yield "valid", key, {"case_sha256": case_sha, "compile_key": group,
                            "vector_sha256": vector_sha}
    for rows in (invalid_rows, supplement_rows):
        for row in rows:
            key = row["key"]
            yield "start_invalid", key
            yield "invalid_inputs", key
            if row["definition"]["kind"] == "vector_raw":
                yield "auxiliary_compile", key
            yield "invalid_observed", key
            yield "invalid", key
    for gate in ("and", "or"):
        for x in (0, 1):
            for y in (0, 1):
                key = f"T/{gate}/{x}/{y}"
                for kind in ("start_numeric", "numeric_observed", "numeric"):
                    yield kind, key
    for name in ("C07a", "C07b", "C03a"):
        key = "S/compile/" + name
        yield "start_control_compile", key
        yield "control_compile", key
    for name in ("C07a", "C03a"):
        key = "S/" + name
        for kind in ("start_structural_negative", "structural_mutant",
                     "structural_observed", "structural_negative"):
            yield kind, key
    for kind in ("start_wrong_transport", "wrong_transport_observed", "wrong_transport"):
        yield kind, "X/nonparallel-edge-swap"
    for name in ("C03b", "C07a", "C08a"):
        for rep in range(3):
            key = f"M/{name}/{rep}"
            for kind in ("start_measurement", "measurement_observed", "measurement"):
                yield kind, key
    for name in ("C03b", "C07a", "C08a"):
        for kind in ("start_memory", "memory_observed", "memory_measurement"):
            yield kind, "P/"+name
    yield "complete", "run"

def reconcile(path, schedule):
    absent = object()
    counts = {}
    count = 0
    final = ZERO
    program = None
    pending_program = None
    observed = None
    refs = None
    for item, expected in zip_longest(events(path), schedule, fillvalue=absent):
        require(item is not absent and expected is not absent, "ledger incomplete or extra events")
        event = item["event"]
        require((event["kind"], event["key"]) == tuple(expected[:2]), "ledger event schedule mismatch")
        for field, value in (expected[2] if len(expected) == 3 else {}).items():
            require(field in event and canonical(event[field]) == canonical(value),
                    "ledger payload not bound to manifest: " + field)
        kind = event["kind"]
        if kind == "compile_artifact":
            pending_program = digest(event["program"].encode("ascii"))
        elif kind == "compile":
            program = digest(event["program"].encode("ascii"))
            require(program == pending_program == event["audit"]["program_sha256"],
                    "compiled artifact/audit identity drift")
        elif kind == "reference_outputs":
            refs = event
        elif kind == "circuit_observed":
            require(event.get("program_sha256") == program, "observed program identity drift")
            observed = event
        elif kind == "valid":
            require(event.get("program_sha256") == program, "valid program identity drift")
            for field in ("primitive_values", "output_values", "vector_sha256"):
                require(canonical(event[field]) == canonical(observed[field]),
                        "observed/completed payload drift: " + field)
            answers = event["answers"]
            membership = event["membership"]
            require(set(answers) == {"external_A", "local_A", "B", "C"}, "answer inventory")
            for label in ("external_A", "local_A", "B"):
                require(refs[label] == {"status": "ok", "membership": membership}
                        and answers[label] == membership, "reference answer drift")
            require(observed["response"] == {"status": "ok", "membership": membership}
                    and answers["C"] == membership, "candidate answer drift")
        counts[event["kind"]] = counts.get(event["kind"], 0) + 1
        count += 1
        final = item["event_sha256"]
    require(counts.get("complete") == 1 and "failure" not in counts, "no successful completion")
    return {"event_count": count, "event_counts": counts, "chain_head": final}

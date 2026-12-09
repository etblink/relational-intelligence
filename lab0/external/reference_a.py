# Copyright 2026 xAI (original source); Apache-2.0.
# Modified by Relational Intelligence Project Lead, 2026-12-08.
# Local recovery derivative, NOT the unavailable Grok revision.
# Original byte-identical source and license: research/reviews/L1_BUILD_GROK_ORIGINAL/.
"""Reference A for the pinned ri-c0-v1 case boundary.

This module is a standalone standard-library implementation of the membership
oracle described as reference A: the least admitted-rule closure, computed by
intersection of closed supersets. It also implements the public case, vector,
and transport validation boundaries from the pinned L1 schema.

``infer`` is the membership entry point. It does not implement baseline B,
candidate C, manifest generation, or laboratory execution. Nothing here reads
fixture labels or project code. Importing this module does not run inference.

Correctness argument (finite, exact):
Let V be the fact carrier and R the admitted rules, each rule a pair (U, v)
with U a subset of V and v in V. Q is R-closed when U subset of Q implies v in
Q for every rule. For a seed set S subset of V, let F be the family of all
R-closed subsets of V that contain S. V is in F, so F is finite and nonempty.
L = intersection of F contains S, is itself R-closed, and is a subset of every
member of F, so L is the least R-closed superset of S. The implementation
enumerates subset masks, retains the members of F, and intersects them. It
does not iterate an immediate-consequence operator, build a worklist, or
evaluate arithmetic gates.

The same L is the least fixpoint of T(Q) = Q union {v | some (U, v) in R has
U subset of Q}, because T is monotone on a finite lattice, iteration from S
stays inside every R-closed superset of S, and the reached fixpoint is
R-closed. That equivalence is an argument that L is the closure, not the
procedure used to compute it.
"""

from __future__ import annotations

MAX_BYTES = 131072
MAX_DEPTH = 16
MAX_VERTICES = 16
MAX_FACTS = 8
MAX_EDGES = 32
MAX_ADMITTED = 32
MAX_REFS = 32
SCHEMA_ID = "ri-c0-v1"

CASE_KEYS = frozenset(("graph", "admission", "seed_ids"))
GRAPH_KEYS = frozenset(("schema", "context", "vertices", "edges", "admitted_ids"))
VERTEX_KEYS = frozenset(
    ("id", "kind", "context", "semantic", "claim", "polarity", "source", "vrefs", "erefs")
)
EDGE_KEYS = frozenset(
    ("id", "kind", "context", "premises", "target", "source", "vrefs", "erefs")
)
ADMISSION_KEYS = frozenset(("schema", "context", "rules"))
FACT_KINDS = frozenset(("fact", "signed"))
VERTEX_KINDS = frozenset(("fact", "signed", "resource"))
EDGE_KINDS = frozenset(("rule", "citation"))

__all__ = ["infer", "validate_case", "validate_vector", "validate_transport"]


class Reject(Exception):
    """A public-boundary rejection. Not used for implementation faults."""

    def __init__(self, stage: str, reason: str) -> None:
        if type(stage) is not str or type(reason) is not str or reason == "":
            raise RuntimeError("diagnostic must be a nonempty string")
        super().__init__(reason)
        self.stage = stage
        self.reason = reason


class JsonError(Exception):
    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


class Number:
    """A JSON number retained by its exact lexeme. Not a Boolean and not coerced."""

    __slots__ = ("lexeme",)

    def __init__(self, lexeme: str) -> None:
        self.lexeme = lexeme


class CaseModel:
    __slots__ = (
        "schema",
        "context",
        "vertices",
        "edges",
        "admitted_ids",
        "seed_ids",
        "vertex_by_id",
        "edge_by_id",
        "fact_ids",
        "admitted_rules",
        "admission_rules",
    )

    def __init__(self) -> None:
        self.schema = ""
        self.context = ""
        self.vertices = []
        self.edges = []
        self.admitted_ids = []
        self.seed_ids = []
        self.vertex_by_id = {}
        self.edge_by_id = {}
        self.fact_ids = []
        self.admitted_rules = []
        self.admission_rules = []


def _reject(stage: str, reason: str) -> None:
    raise Reject(stage, reason)


def _error(stage: str, reason: str) -> dict:
    return {"status": "error", "stage": stage, "reason": reason}


def is_token(value: object) -> bool:
    """ASCII token ``[A-Za-z][A-Za-z0-9_.:-]{0,63}``, full match, case sensitive."""
    if type(value) is not str:
        return False
    n = len(value)
    if n < 1 or n > 64:
        return False
    first = value[0]
    if not (("A" <= first <= "Z") or ("a" <= first <= "z")):
        return False
    for ch in value[1:]:
        if (
            ("A" <= ch <= "Z")
            or ("a" <= ch <= "z")
            or ("0" <= ch <= "9")
            or ch in "_.:-"
        ):
            continue
        return False
    return True


def _skip_ws(text: str, index: int) -> int:
    n = len(text)
    while index < n and text[index] in " \t\r\n":
        index += 1
    return index


def _hex4(text: str, index: int) -> tuple[int, int]:
    digits = text[index : index + 4]
    if len(digits) != 4:
        raise JsonError("malformed JSON")
    value = 0
    for ch in digits:
        value <<= 4
        if "0" <= ch <= "9":
            value += ord(ch) - 48
        elif "a" <= ch <= "f":
            value += ord(ch) - 87
        elif "A" <= ch <= "F":
            value += ord(ch) - 55
        else:
            raise JsonError("malformed JSON")
    return value, index + 4


def _parse_string(text: str, index: int) -> tuple[str, int]:
    if index >= len(text) or text[index] != '"':
        raise JsonError("malformed JSON")
    index += 1
    n = len(text)
    out = []
    while index < n:
        ch = text[index]
        if ch == '"':
            return "".join(out), index + 1
        if ch == "\\":
            index += 1
            if index >= n:
                raise JsonError("malformed JSON")
            esc = text[index]
            if esc == '"':
                out.append('"')
            elif esc == "\\":
                out.append("\\")
            elif esc == "/":
                out.append("/")
            elif esc == "b":
                out.append("\b")
            elif esc == "f":
                out.append("\f")
            elif esc == "n":
                out.append("\n")
            elif esc == "r":
                out.append("\r")
            elif esc == "t":
                out.append("\t")
            elif esc == "u":
                code, index = _hex4(text, index + 1)
                if 0xD800 <= code <= 0xDBFF:
                    if index + 1 >= n or text[index] != "\\" or text[index + 1] != "u":
                        raise JsonError("malformed JSON")
                    low, index = _hex4(text, index + 2)
                    if not (0xDC00 <= low <= 0xDFFF):
                        raise JsonError("malformed JSON")
                    code = 0x10000 + ((code - 0xD800) << 10) + (low - 0xDC00)
                elif 0xDC00 <= code <= 0xDFFF:
                    raise JsonError("malformed JSON")
                out.append(chr(code))
                continue
            else:
                raise JsonError("malformed JSON")
            index += 1
            continue
        if ord(ch) < 0x20:
            raise JsonError("malformed JSON")
        out.append(ch)
        index += 1
    raise JsonError("malformed JSON")


def _parse_number(text: str, index: int) -> tuple[Number, int]:
    start = index
    n = len(text)
    if text[index] == "-":
        index += 1
        if index >= n or not ("0" <= text[index] <= "9"):
            raise JsonError("malformed JSON")
    if index >= n or not ("0" <= text[index] <= "9"):
        raise JsonError("malformed JSON")
    if text[index] == "0":
        index += 1
    else:
        while index < n and "0" <= text[index] <= "9":
            index += 1
    if index < n and text[index] == ".":
        index += 1
        if index >= n or not ("0" <= text[index] <= "9"):
            raise JsonError("malformed JSON")
        while index < n and "0" <= text[index] <= "9":
            index += 1
    if index < n and text[index] in "eE":
        index += 1
        if index < n and text[index] in "+-":
            index += 1
        if index >= n or not ("0" <= text[index] <= "9"):
            raise JsonError("malformed JSON")
        while index < n and "0" <= text[index] <= "9":
            index += 1
    return Number(text[start:index]), index


def _parse_value(text: str, index: int, depth: int) -> tuple[object, int]:
    index = _skip_ws(text, index)
    if index >= len(text):
        raise JsonError("malformed JSON")
    ch = text[index]
    if ch == "{":
        if depth + 1 > MAX_DEPTH:
            raise JsonError("JSON nesting exceeds 16")
        return _parse_object(text, index, depth + 1)
    if ch == "[":
        if depth + 1 > MAX_DEPTH:
            raise JsonError("JSON nesting exceeds 16")
        return _parse_array(text, index, depth + 1)
    if ch == '"':
        return _parse_string(text, index)
    if ch == "t" and text.startswith("true", index):
        return True, index + 4
    if ch == "f" and text.startswith("false", index):
        return False, index + 5
    if ch == "n" and text.startswith("null", index):
        return None, index + 4
    if ch == "-" or ("0" <= ch <= "9"):
        return _parse_number(text, index)
    raise JsonError("malformed JSON")


def _parse_object(text: str, index: int, depth: int) -> tuple[dict, int]:
    index += 1
    index = _skip_ws(text, index)
    obj = {}
    if index < len(text) and text[index] == "}":
        return obj, index + 1
    while True:
        index = _skip_ws(text, index)
        key, index = _parse_string(text, index)
        if key in obj:
            raise JsonError("duplicate object key")
        index = _skip_ws(text, index)
        if index >= len(text) or text[index] != ":":
            raise JsonError("malformed JSON")
        index += 1
        value, index = _parse_value(text, index, depth)
        obj[key] = value
        index = _skip_ws(text, index)
        if index >= len(text):
            raise JsonError("malformed JSON")
        if text[index] == "}":
            return obj, index + 1
        if text[index] != ",":
            raise JsonError("malformed JSON")
        index += 1


def _parse_array(text: str, index: int, depth: int) -> tuple[list, int]:
    index += 1
    index = _skip_ws(text, index)
    arr = []
    if index < len(text) and text[index] == "]":
        return arr, index + 1
    while True:
        value, index = _parse_value(text, index, depth)
        arr.append(value)
        index = _skip_ws(text, index)
        if index >= len(text):
            raise JsonError("malformed JSON")
        if text[index] == "]":
            return arr, index + 1
        if text[index] != ",":
            raise JsonError("malformed JSON")
        index += 1


def parse_json_text(text: str) -> object:
    """Parse one JSON value. Depth, duplicate keys, and nonstandard numbers fail."""
    value, index = _parse_value(text, 0, 0)
    index = _skip_ws(text, index)
    if index != len(text):
        raise JsonError("trailing data after JSON value")
    return value


def _decode(raw: bytes, stage: str) -> object:
    if type(raw) is not bytes:
        raise TypeError("raw input must be bytes")
    if len(raw) > MAX_BYTES:
        _reject(stage, "request exceeds 131072 bytes")
    if raw.startswith(b"\xef\xbb\xbf"):
        _reject(stage, "UTF-8 BOM is not permitted")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        _reject(stage, "invalid UTF-8")
    try:
        return parse_json_text(text)
    except JsonError as exc:
        _reject(stage, exc.reason)


def _exact_object(value: object, keys: frozenset, stage: str, what: str) -> dict:
    if type(value) is not dict:
        _reject(stage, what + " must be an object")
    if set(value.keys()) != keys:
        _reject(stage, what + " keys are not exact")
    return value


def _ref_list(value: object, stage: str, what: str) -> list:
    if type(value) is not list:
        _reject(stage, what + " must be an array")
    if len(value) > MAX_REFS:
        _reject(stage, what + " cap exceeded")
    seen = set()
    for item in value:
        if not is_token(item):
            _reject(stage, what + " element is not a token")
        if item in seen:
            _reject(stage, "duplicate " + what + " element")
        seen.add(item)
    return value


def _edge_signature(edge: dict) -> tuple:
    return (
        edge["id"],
        edge["kind"],
        edge["context"],
        tuple(sorted(edge["premises"])),
        edge["target"],
        edge["source"],
        tuple(sorted(edge["vrefs"])),
        tuple(sorted(edge["erefs"])),
    )


def _check_vertex(vertex: object, context: str) -> dict:
    rec = _exact_object(vertex, VERTEX_KEYS, "graph", "vertex")
    if not is_token(rec["id"]):
        _reject("graph", "vertex id is not a token")
    kind = rec["kind"]
    if type(kind) is not str or kind not in VERTEX_KINDS:
        _reject("graph", "vertex kind is not fact, signed, or resource")
    if rec["context"] != context:
        _reject("graph", "vertex context does not match graph context")
    if not is_token(rec["semantic"]):
        _reject("graph", "semantic is not a token")
    if not is_token(rec["source"]):
        _reject("graph", "source is not a token")
    if kind in ("fact", "resource"):
        if rec["claim"] is not None:
            _reject("graph", "fact or resource claim must be null")
        if rec["polarity"] is not None:
            _reject("graph", "fact or resource polarity must be null")
    else:
        if not is_token(rec["claim"]):
            _reject("graph", "signed claim is not a token")
        if rec["polarity"] not in ("plus", "minus"):
            _reject("graph", "signed polarity must be plus or minus")
    _ref_list(rec["vrefs"], "graph", "vrefs")
    _ref_list(rec["erefs"], "graph", "erefs")
    return rec


def _check_edge_shape(edge: object, context: str, stage: str, rule_only: bool) -> dict:
    rec = _exact_object(edge, EDGE_KEYS, stage, "edge")
    if not is_token(rec["id"]):
        _reject(stage, "edge id is not a token")
    kind = rec["kind"]
    if type(kind) is not str or kind not in EDGE_KINDS:
        _reject(stage, "edge kind is not rule or citation")
    if rule_only and kind != "rule":
        _reject(stage, "manifest rule kind must be rule")
    if rec["context"] != context:
        _reject(stage, "edge context does not match graph context")
    if not is_token(rec["source"]):
        _reject(stage, "edge source is not a token")
    premises = _ref_list(rec["premises"], stage, "premises")
    if kind == "citation" and len(premises) != 1:
        _reject(stage, "citation must have exactly one premise")
    if not is_token(rec["target"]):
        _reject(stage, "target is not a token")
    _ref_list(rec["vrefs"], stage, "vrefs")
    _ref_list(rec["erefs"], stage, "erefs")
    return rec


def _validate_graph(graph: object) -> CaseModel:
    rec = _exact_object(graph, GRAPH_KEYS, "graph", "graph")
    if rec["schema"] != SCHEMA_ID:
        _reject("graph", "unsupported schema")
    context = rec["context"]
    if not is_token(context):
        _reject("graph", "context is not a token")
    vertices = rec["vertices"]
    edges = rec["edges"]
    admitted_ids = rec["admitted_ids"]
    if type(vertices) is not list:
        _reject("graph", "vertices must be an array")
    if type(edges) is not list:
        _reject("graph", "edges must be an array")
    if type(admitted_ids) is not list:
        _reject("graph", "admitted_ids must be an array")
    if len(vertices) > MAX_VERTICES:
        _reject("graph", "vertex cap exceeded")
    if len(edges) > MAX_EDGES:
        _reject("graph", "edge cap exceeded")
    if len(admitted_ids) > MAX_ADMITTED:
        _reject("graph", "admitted id cap exceeded")

    model = CaseModel()
    model.schema = SCHEMA_ID
    model.context = context
    fact_count = 0
    claims: dict[str, list[str]] = {}
    for vertex in vertices:
        checked = _check_vertex(vertex, context)
        vid = checked["id"]
        if vid in model.vertex_by_id:
            _reject("graph", "duplicate vertex id")
        model.vertex_by_id[vid] = checked
        model.vertices.append(checked)
        if checked["kind"] in FACT_KINDS:
            fact_count += 1
            if fact_count > MAX_FACTS:
                _reject("graph", "fact carrier cap exceeded")
            if checked["kind"] == "signed":
                claims.setdefault(checked["claim"], []).append(checked["polarity"])
    for claim, polarities in claims.items():
        if sorted(polarities) != ["minus", "plus"]:
            _reject("graph", "signed claim is not paired as one plus and one minus")

    for edge in edges:
        checked = _check_edge_shape(edge, context, "graph", False)
        eid = checked["id"]
        if eid in model.edge_by_id:
            _reject("graph", "duplicate edge id")
        if eid in model.vertex_by_id:
            _reject("graph", "vertex and edge ids are not disjoint")
        model.edge_by_id[eid] = checked
        model.edges.append(checked)

    vertex_ids = model.vertex_by_id
    edge_ids = model.edge_by_id
    carrier = {
        vid for vid, vertex in vertex_ids.items() if vertex["kind"] in FACT_KINDS
    }
    for vertex in model.vertices:
        for ref in vertex["vrefs"]:
            if ref not in vertex_ids:
                _reject("graph", "unresolved vertex reference")
        for ref in vertex["erefs"]:
            if ref not in edge_ids:
                _reject("graph", "unresolved edge reference")
    for edge in model.edges:
        for ref in edge["vrefs"]:
            if ref not in vertex_ids:
                _reject("graph", "unresolved vertex reference")
        for ref in edge["erefs"]:
            if ref not in edge_ids:
                _reject("graph", "unresolved edge reference")
        for premise in edge["premises"]:
            if premise not in vertex_ids:
                _reject("graph", "unresolved vertex reference")
        if edge["target"] not in vertex_ids:
            _reject("graph", "unresolved vertex reference")
        if edge["kind"] == "rule":
            for premise in edge["premises"]:
                if premise not in carrier:
                    _reject("graph", "rule premise is not in the fact carrier")
            if edge["target"] not in carrier:
                _reject("graph", "rule target is not in the fact carrier")

    seen_admitted = set()
    for aid in admitted_ids:
        if not is_token(aid):
            _reject("graph", "admitted id is not a token")
        if aid in seen_admitted:
            _reject("graph", "duplicate admitted id")
        seen_admitted.add(aid)
        edge = edge_ids.get(aid)
        if edge is None or edge["kind"] != "rule":
            _reject("graph", "admitted id is not an existing rule")
    model.admitted_ids = list(admitted_ids)
    model.fact_ids = sorted(carrier)
    model.admitted_rules = [
        (list(edge_ids[aid]["premises"]), edge_ids[aid]["target"]) for aid in admitted_ids
    ]
    return model


def _validate_admission(admission: object, model: CaseModel) -> None:
    rec = _exact_object(admission, ADMISSION_KEYS, "admission", "admission")
    if rec["schema"] != SCHEMA_ID:
        _reject("admission", "unsupported admission schema")
    if rec["context"] != model.context:
        _reject("admission", "admission context does not match graph context")
    rules = rec["rules"]
    if type(rules) is not list:
        _reject("admission", "rules must be an array")
    if len(rules) > MAX_ADMITTED:
        _reject("admission", "admitted rule cap exceeded")
    checked_rules = []
    seen = set()
    for rule in rules:
        checked = _check_edge_shape(rule, model.context, "admission", True)
        if checked["id"] in seen:
            _reject("admission", "duplicate manifest rule id")
        seen.add(checked["id"])
        checked_rules.append(checked)
    if seen != set(model.admitted_ids):
        _reject("admission", "manifest rule ids do not equal admitted_ids")
    for rule in checked_rules:
        graph_edge = model.edge_by_id[rule["id"]]
        if _edge_signature(rule) != _edge_signature(graph_edge):
            _reject("admission", "manifest rule does not equal the graph rule")
    model.admission_rules = checked_rules


def _validate_seeds(seed_ids: object, model: CaseModel) -> None:
    if type(seed_ids) is not list:
        _reject("seed", "seed_ids must be an array")
    if len(seed_ids) > MAX_REFS:
        _reject("seed", "seed list cap exceeded")
    carrier = set(model.fact_ids)
    seen = set()
    for sid in seed_ids:
        if not is_token(sid):
            _reject("seed", "seed id is not a token")
        if sid in seen:
            _reject("seed", "duplicate seed id")
        seen.add(sid)
        if sid not in carrier:
            _reject("seed", "seed id is not an existing fact-carrier vertex")
    model.seed_ids = list(seed_ids)


def _load_case(raw: bytes) -> CaseModel:
    value = _decode(raw, "parse")
    if type(value) is not dict:
        _reject("parse", "case value must be an object")
    if set(value.keys()) != CASE_KEYS:
        _reject("parse", "case keys must be exactly admission, graph, seed_ids")
    model = _validate_graph(value["graph"])
    _validate_admission(value["admission"], model)
    _validate_seeds(value["seed_ids"], model)
    return model


def _least_closed(model: CaseModel) -> list:
    """Intersect every admitted-rule-closed superset of the seed set.

    Fact-carrier width is an interface cap. Exceeding it here is an
    implementation fault, not an input rejection.
    """
    facts = model.fact_ids
    n = len(facts)
    if n > MAX_FACTS:
        raise RuntimeError("fact carrier exceeded the interface cap before closure")
    index = {fid: bit for bit, fid in enumerate(facts)}
    seed_mask = 0
    for sid in model.seed_ids:
        seed_mask |= 1 << index[sid]
    compiled = []
    for premises, target in model.admitted_rules:
        premise_mask = 0
        for premise in premises:
            premise_mask |= 1 << index[premise]
        compiled.append((premise_mask, 1 << index[target]))
    limit = 1 << n
    accumulated = limit - 1
    for mask in range(limit):
        if (mask & seed_mask) != seed_mask:
            continue
        closed = True
        for premise_mask, target_mask in compiled:
            if (mask & premise_mask) == premise_mask and (mask & target_mask) == 0:
                closed = False
                break
        if closed:
            accumulated &= mask
    return [facts[bit] for bit in range(n) if (accumulated >> bit) & 1]


def infer(raw_case: bytes) -> dict:
    """Validate one case and return its least admitted closure, or a stage error.

    Success is exactly ``{"status": "ok", "membership": [...]}`` with distinct
    ASCII-sorted fact-carrier ids. Failure is exactly
    ``{"status": "error", "stage": ..., "reason": ...}``. Seed ids are part of
    this membership boundary. This function is not a compiler and does not
    accept labels, expected answers, or a vector.
    """
    try:
        model = _load_case(raw_case)
        membership = _least_closed(model)
    except Reject as rejection:
        return _error(rejection.stage, rejection.reason)
    return {"status": "ok", "membership": membership}


# Additive validation-only entry point following Claude review B2.
def validate_case(raw_case: bytes) -> dict:
    """Run public case validation, without computing membership."""
    try:
        _load_case(raw_case)
    except Reject as rejection:
        return _error(rejection.stage, rejection.reason)
    return {"status": "ok"}


def validate_vector(raw: bytes, width: int) -> dict:
    """Accept or reject a public vector payload. This does not run closure.

    Wire failures use stage ``vector``, including malformed JSON. On success
    the schema does not freeze a payload, so this returns exactly
    ``{"status": "ok"}`` when ``raw`` is a JSON array of length ``width`` whose
    elements are the lexical tokens 0 and 1 and nothing else.
    """
    if type(width) is not int:
        raise TypeError("width must be an int")
    try:
        value = _decode(raw, "vector")
        if type(value) is not list:
            _reject("vector", "vector must be an array")
        if width < 0 or len(value) != width:
            _reject("vector", "vector length does not match fact-carrier width")
        for element in value:
            if type(element) is not Number or element.lexeme not in ("0", "1"):
                _reject("vector", "vector element is not the integer token 0 or 1")
    except Reject as rejection:
        return _error(rejection.stage, rejection.reason)
    return {"status": "ok"}


def _string_map(mapping: object, label: str) -> dict:
    if type(mapping) is not dict:
        _reject("transport", label + " must be an object")
    for key, value in mapping.items():
        if type(key) is not str or type(value) is not str:
            _reject("transport", label + " entries must be strings")
    return mapping


def _mapped_sorted(values: list, mapping: dict, reason: str) -> list:
    mapped = []
    for value in values:
        if value not in mapping:
            _reject("transport", reason)
        mapped.append(mapping[value])
    return sorted(mapped)


def _check_transport(origin: CaseModel, image: CaseModel, vertex_map: dict, edge_map: dict) -> None:
    if origin.schema != image.schema or origin.context != image.context:
        _reject("transport", "schema or context is not preserved")
    if set(vertex_map) != set(origin.vertex_by_id):
        _reject("transport", "vertex map is not a bijection on origin vertex ids")
    if len(set(vertex_map.values())) != len(vertex_map):
        _reject("transport", "vertex map is not a bijection on origin vertex ids")
    if set(edge_map) != set(origin.edge_by_id):
        _reject("transport", "edge map is not a bijection on origin edge ids")
    if len(set(edge_map.values())) != len(edge_map):
        _reject("transport", "edge map is not a bijection on origin edge ids")
    for image_id in list(vertex_map.values()) + list(edge_map.values()):
        if not is_token(image_id):
            _reject("transport", "map image is not a token")
    if set(vertex_map.values()) & set(edge_map.values()):
        _reject("transport", "vertex and edge image ids are not disjoint")
    if set(vertex_map.values()) != set(image.vertex_by_id):
        _reject("transport", "image vertex ids do not match the vertex map")
    if set(edge_map.values()) != set(image.edge_by_id):
        _reject("transport", "image edge ids do not match the edge map")

    for origin_id, origin_vertex in origin.vertex_by_id.items():
        image_vertex = image.vertex_by_id[vertex_map[origin_id]]
        if (
            origin_vertex["kind"] != image_vertex["kind"]
            or origin_vertex["context"] != image_vertex["context"]
            or origin_vertex["semantic"] != image_vertex["semantic"]
            or origin_vertex["claim"] != image_vertex["claim"]
            or origin_vertex["polarity"] != image_vertex["polarity"]
            or origin_vertex["source"] != image_vertex["source"]
        ):
            _reject("transport", "transported vertex fields are not preserved")
        if _mapped_sorted(origin_vertex["vrefs"], vertex_map, "transported vertex fields are not preserved") != sorted(
            image_vertex["vrefs"]
        ):
            _reject("transport", "transported vertex fields are not preserved")
        if _mapped_sorted(origin_vertex["erefs"], edge_map, "transported vertex fields are not preserved") != sorted(
            image_vertex["erefs"]
        ):
            _reject("transport", "transported vertex fields are not preserved")

    for origin_id, origin_edge in origin.edge_by_id.items():
        image_edge = image.edge_by_id[edge_map[origin_id]]
        if (
            origin_edge["kind"] != image_edge["kind"]
            or origin_edge["context"] != image_edge["context"]
            or origin_edge["source"] != image_edge["source"]
            or vertex_map.get(origin_edge["target"]) != image_edge["target"]
        ):
            _reject("transport", "transported edge fields are not preserved")
        if _mapped_sorted(origin_edge["premises"], vertex_map, "transported edge fields are not preserved") != sorted(
            image_edge["premises"]
        ):
            _reject("transport", "transported edge fields are not preserved")
        if _mapped_sorted(origin_edge["vrefs"], vertex_map, "transported edge fields are not preserved") != sorted(
            image_edge["vrefs"]
        ):
            _reject("transport", "transported edge fields are not preserved")
        if _mapped_sorted(origin_edge["erefs"], edge_map, "transported edge fields are not preserved") != sorted(
            image_edge["erefs"]
        ):
            _reject("transport", "transported edge fields are not preserved")

    mapped_admitted = _mapped_sorted(origin.admitted_ids, edge_map, "transported admitted ids are not preserved")
    if mapped_admitted != sorted(image.admitted_ids):
        _reject("transport", "transported admitted ids are not preserved")
    mapped_seeds = _mapped_sorted(origin.seed_ids, vertex_map, "transported seed ids are not preserved")
    if mapped_seeds != sorted(image.seed_ids):
        _reject("transport", "transported seed ids are not preserved")

    image_rules = {rule["id"]: rule for rule in image.admission_rules}
    if set(image_rules) != set(mapped_admitted):
        _reject("transport", "transported admission manifest is not preserved")
    for origin_id in origin.admitted_ids:
        origin_edge = origin.edge_by_id[origin_id]
        image_rule = image_rules[edge_map[origin_id]]
        expected = (
            edge_map[origin_edge["id"]],
            origin_edge["kind"],
            origin_edge["context"],
            tuple(_mapped_sorted(origin_edge["premises"], vertex_map, "transported admission manifest is not preserved")),
            vertex_map[origin_edge["target"]],
            origin_edge["source"],
            tuple(_mapped_sorted(origin_edge["vrefs"], vertex_map, "transported admission manifest is not preserved")),
            tuple(_mapped_sorted(origin_edge["erefs"], edge_map, "transported admission manifest is not preserved")),
        )
        actual = (
            image_rule["id"],
            image_rule["kind"],
            image_rule["context"],
            tuple(sorted(image_rule["premises"])),
            image_rule["target"],
            image_rule["source"],
            tuple(sorted(image_rule["vrefs"])),
            tuple(sorted(image_rule["erefs"])),
        )
        if expected != actual:
            _reject("transport", "transported admission manifest is not preserved")


def validate_transport(origin_case: bytes, image_case: bytes, vertex_map: dict, edge_map: dict) -> dict:
    """Validate a declared transport after both cases validate.

    A failure of either case keeps that case's stage. Map and preservation
    failures use stage ``transport``. Success is exactly ``{"status": "ok"}``
    and is not a membership result. If both cases are invalid, the origin
    case's error is returned and the image case is not inspected.
    """
    try:
        origin = _load_case(origin_case)
        image = _load_case(image_case)
        vertices = _string_map(vertex_map, "vertex map")
        edges = _string_map(edge_map, "edge map")
        _check_transport(origin, image, vertices, edges)
    except Reject as rejection:
        return _error(rejection.stage, rejection.reason)
    return {"status": "ok"}

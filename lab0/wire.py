"""LAB-0 C0 wire contract, L1 preparation only; no inference here."""
from dataclasses import dataclass
import hashlib
import json
import re

MAX_BYTES = 131072
MAX_DEPTH = 16
SCHEMA = "ri-c0-v1"
TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9_.:-]{0,63}", re.ASCII)
VKEYS = "id kind context semantic claim polarity source vrefs erefs".split()
EKEYS = "id kind context premises target source vrefs erefs".split()

class Rejected(ValueError):
    def __init__(self, stage, reason):
        super().__init__(reason)
        self.stage, self.reason = stage, reason

    def response(self):
        return {"status": "error", "stage": self.stage, "reason": self.reason}

@dataclass(frozen=True)
class NumberToken:
    lexeme: str

@dataclass(frozen=True)
class Rule:
    id: str
    premises: tuple
    target: int

@dataclass(frozen=True)
class Graph:
    graph_bytes: bytes
    admission_bytes: bytes
    facts: tuple
    rules: tuple

def need(condition, stage, reason):
    if not condition:
        raise Rejected(stage, reason)

def canonical(obj):
    """Only for JSON-compatible objects, not unresolved numeric lexemes."""
    return (json.dumps(obj, ensure_ascii=True, sort_keys=True,
                       separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def _check_depth(text, stage):
    # Pre-scan to cap recursion before calling the JSON parser. The parser
    # subsequently validates syntax, matched delimiters and escapes.
    depth = 0
    quoted = escaped = False
    for ch in text:
        if quoted:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                quoted = False
        elif ch == '"':
            quoted = True
        elif ch in "[{":
            depth += 1
            need(depth <= MAX_DEPTH, stage, "container depth")
        elif ch in "]}":
            depth -= 1
            need(depth >= 0, stage, "unmatched closing delimiter")

def parse(raw, stage="parse"):
    need(type(raw) is bytes and len(raw) <= MAX_BYTES, stage, "request type/size")
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise Rejected(stage, "invalid UTF-8") from exc
    need(not text.startswith("\ufeff"), stage, "BOM")
    _check_depth(text, stage)
    def pairs(items):
        result = {}
        for key, value in items:
            need(key not in result, stage, "duplicate object key")
            result[key] = value
        return result
    def constant(_):
        raise Rejected(stage, "nonstandard number")
    try:
        obj = json.loads(text, object_pairs_hook=pairs, parse_int=NumberToken,
                         parse_float=NumberToken, parse_constant=constant)
    except json.JSONDecodeError as exc:
        raise Rejected(stage, "malformed JSON") from exc
    # JSON escape syntax can encode lone surrogates that strict UTF-8 alone
    # cannot catch. Reject them at the wire stage, including object keys.
    stack = [obj]
    while stack:
        value = stack.pop()
        if type(value) is str:
            need(not any(0xD800 <= ord(ch) <= 0xDFFF for ch in value),
                 stage, "unpaired surrogate escape")
        elif type(value) is dict:
            stack.extend(value.keys())
            stack.extend(value.values())
        elif type(value) is list:
            stack.extend(value)
    return obj

def keys(obj, required, stage):
    need(type(obj) is dict and set(obj) == set(required), stage, "object keys")

def token(value, stage):
    need(type(value) is str and TOKEN.fullmatch(value) is not None, stage, "token")
    return value

def array(value, cap, stage):
    need(type(value) is list and len(value) <= cap, stage, "array type/limit")
    return value

def refs(value, stage):
    values = array(value, 32, stage)
    for x in values:
        token(x, stage)
    need(len(set(values)) == len(values), stage, "duplicate set reference")
    return set(values)

def _base(obj, required, context, stage):
    keys(obj, required, stage)
    token(obj["id"], stage)
    need(obj["context"] == context, stage, "record context")
    token(obj["source"], stage)
    refs(obj["vrefs"], stage)
    refs(obj["erefs"], stage)

def _edge(obj, context, stage):
    _base(obj, EKEYS, context, stage)
    need(obj["kind"] in ("rule", "citation"), stage, "edge kind")
    refs(obj["premises"], stage)
    token(obj["target"], stage)

def _norm_edge(obj):
    return {key: sorted(value) if key in ("premises", "vrefs", "erefs") else value
            for key, value in obj.items()}

def validate_graph(g, admission):
    """Validate graph-local fields first, then external admission binding."""
    st = "graph"
    keys(g, ("schema", "context", "vertices", "edges", "admitted_ids"), st)
    need(g["schema"] == SCHEMA, st, "schema")
    context = token(g["context"], st)
    vertices, facts, signs = {}, set(), {}
    for v in array(g["vertices"], 16, st):
        _base(v, VKEYS, context, st)
        vid, kind = v["id"], v["kind"]
        need(vid not in vertices, st, "duplicate vertex")
        need(kind in ("fact", "signed", "resource"), st, "vertex kind")
        token(v["semantic"], st)
        if kind == "signed":
            claim = token(v["claim"], st)
            pol = v["polarity"]
            need(pol in ("plus", "minus"), st, "polarity")
            pair = signs.setdefault(claim, set())
            need(pol not in pair, st, "duplicate claim sign")
            pair.add(pol)
        else:
            need(v["claim"] is None and v["polarity"] is None, st, "unexpected claim/sign")
        vertices[vid] = v
        if kind != "resource":
            facts.add(vid)
    need(len(facts) <= 8, st, "fact cap")
    need(all(pair == {"plus", "minus"} for pair in signs.values()), st, "unpaired sign")
    edges = {}
    for e in array(g["edges"], 32, st):
        _edge(e, context, st)
        eid = e["id"]
        need(eid not in vertices and eid not in edges, st, "ID collision")
        carrier = facts if e["kind"] == "rule" else set(vertices)
        need(e["target"] in carrier and set(e["premises"]) <= carrier, st, "incidence carrier")
        if e["kind"] == "citation":
            need(len(e["premises"]) == 1, st, "citation arity")
        edges[eid] = e
    for obj in (*vertices.values(), *edges.values()):
        need(set(obj["vrefs"]) <= vertices.keys() and set(obj["erefs"]) <= edges.keys(),
             st, "unresolved metadata reference")
    ids = refs(g["admitted_ids"], st)
    need(all(eid in edges and edges[eid]["kind"] == "rule" for eid in ids),
         st, "admitted ID not a rule")
    st = "admission"
    keys(admission, ("schema", "context", "rules"), st)
    need(admission["schema"] == SCHEMA and admission["context"] == context, st, "schema/context")
    records = {}
    for e in array(admission["rules"], 32, st):
        _edge(e, context, st)
        eid = e["id"]
        need(e["kind"] == "rule" and eid not in records, st, "admission kind/duplicate")
        need(eid in edges and _norm_edge(e) == _norm_edge(edges[eid]), st, "record binding")
        records[eid] = e
    need(set(records) == ids, st, "admitted set mismatch")
    fact_ids = tuple(sorted(facts))
    index = {v: i for i, v in enumerate(fact_ids)}
    rules = tuple(Rule(eid, tuple(sorted(index[u] for u in edges[eid]["premises"])),
                       index[edges[eid]["target"]]) for eid in sorted(ids))
    return Graph(canonical(g), canonical(admission), fact_ids, rules)

def seed_indices(graph, values):
    ids = refs(values, "seed")
    need(ids <= set(graph.facts), "seed", "seed not a fact")
    return tuple(i for i, v in enumerate(graph.facts) if v in ids)

def read_case(raw):
    obj = parse(raw)
    keys(obj, ("graph", "admission", "seed_ids"), "parse")
    g = validate_graph(obj["graph"], obj["admission"])
    return g, seed_indices(g, obj["seed_ids"])

def read_compile(raw):
    obj = parse(raw)
    keys(obj, ("graph", "admission"), "parse")
    return validate_graph(obj["graph"], obj["admission"])

def read_seed(graph, raw):
    return seed_indices(graph, parse(raw, "seed"))

def encode(graph, indices):
    selected = set(indices)
    return canonical([int(i in selected) for i in range(len(graph.facts))])

def read_vector(n, raw):
    obj = parse(raw, "vector")
    need(type(obj) is list and len(obj) == n, "vector", "vector shape")
    need(all(type(x) is NumberToken and x.lexeme in ("0", "1") for x in obj),
         "vector", "Boolean integer lexeme")
    return tuple(1.0 if x.lexeme == "1" else 0.0 for x in obj)

def membership(graph, indices):
    return {"status": "ok", "membership": [graph.facts[i] for i in sorted(set(indices))]}

def decode(graph, values):
    # An invalid computed output is an implementation failure, not a
    # public input rejection. Never let guard() turn it into one.
    if len(values) != len(graph.facts) or not all(
            type(x) is float and x in (0.0, 1.0) for x in values):
        raise RuntimeError("computed output outside exact Boolean contract")
    return membership(graph, (i for i, x in enumerate(values) if x == 1.0))

def guard(fn, *args):
    """Public response adapter. Unexpected implementation failures propagate."""
    try:
        return fn(*args)
    except Rejected as exc:
        return exc.response()

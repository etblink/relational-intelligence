"""Candidate C: fixed explicit DAG, no reference/closure/worklist calls."""
from dataclasses import dataclass
import json
import math
from .wire import (read_compile, read_case, read_seed, read_vector, encode,
                   canonical, sha, decode, guard)

PROGRAM_SCHEMA = "ri-c0-dag-v1"
MAX_PROGRAM_BYTES = 2 * 1024 * 1024

@dataclass(frozen=True)
class Execution:
    program_sha256: str
    vector_sha256: str
    values: tuple
    outputs: tuple

def compile_graph(graph):
    """Internal validated-graph input only. Never receives seed or answers."""
    nodes = []
    def emit(*node):
        nodes.append(list(node))
        return len(nodes) - 1
    n = len(graph.facts)
    inputs = [emit("input", i) for i in range(n)]
    unit = emit("const", 1) if any(not r.premises for r in graph.rules) else None
    def tree(kind, leaves):
        if not leaves:
            if kind != "and" or unit is None:
                raise RuntimeError("unexpected empty tree")
            return unit
        if len(leaves) == 1:
            return leaves[0]
        pivot = len(leaves) // 2
        x = tree(kind, leaves[:pivot])
        y = tree(kind, leaves[pivot:])
        s = emit("add", x, y)
        z = emit("shift", s, -1)
        r = emit("relu", z)
        return r if kind == "and" else emit("sub", s, r)
    state = inputs[:]
    rounds = []
    incoming = [[] for _ in range(n)]
    for j, rule in enumerate(graph.rules):
        incoming[rule.target].append(j)
    for _ in range(n):
        roots = [tree("and", [state[u] for u in rule.premises])
                 for rule in graph.rules]
        new_state = [tree("or", [state[v]] + [roots[j] for j in incoming[v]])
                     for v in range(n)]
        rounds.append({"edge_roots": roots, "state": new_state})
        state = new_state
    artifact = canonical({
        "schema": PROGRAM_SCHEMA, "graph_sha256": sha(graph.graph_bytes),
        "admission_sha256": sha(graph.admission_bytes),
        "facts": list(graph.facts), "rules": [r.id for r in graph.rules],
        "inputs": inputs, "unit": unit, "nodes": nodes, "rounds": rounds,
        "outputs": state,
    })
    if len(artifact) > MAX_PROGRAM_BYTES:
        raise RuntimeError("compiled artifact byte cap")
    return artifact

def compile_request(raw):
    """Public compile adapter: return artifact bytes or validation error object."""
    return guard(lambda: compile_graph(read_compile(raw)))

def encode_request(graph, raw_seed):
    """Public seed adapter for the validated graph: bytes or validation error."""
    return guard(lambda: encode(graph, read_seed(graph, raw_seed)))

def _program(program_bytes):
    if type(program_bytes) is not bytes or len(program_bytes) > MAX_PROGRAM_BYTES:
        raise RuntimeError("internal artifact byte cap")
    prog = json.loads(program_bytes)
    if type(prog) is not dict or prog.get("schema") != PROGRAM_SCHEMA or canonical(prog) != program_bytes:
        raise RuntimeError("noncanonical program")
    return prog

def execute(program_bytes, vector_raw):
    """Private execution boundary: internally emitted, separately audited bytes.
    Does not read graph, expected outputs, case metadata, or inference code.
    Unexpected artifact failures propagate and cannot count as validation passes.
    """
    prog = _program(program_bytes)
    vector = read_vector(len(prog["facts"]), vector_raw)
    values = []
    def get(index):
        if type(index) is not int or not 0 <= index < len(values):
            raise RuntimeError("non-topological operand")
        return values[index]
    for node in prog["nodes"]:
        op, *args = node
        if op == "input":
            i, = args
            if type(i) is not int or not 0 <= i < len(vector):
                raise RuntimeError("input index")
            result = vector[i]
        elif op == "const":
            value, = args
            if type(value) is not int or value != 1:
                raise RuntimeError("constant")
            result = 1.0
        elif op == "add":
            x, y = args
            result = get(x) + get(y)
        elif op == "shift":
            x, bias = args
            if type(bias) is not int or bias != -1:
                raise RuntimeError("bias")
            result = get(x) - 1.0
        elif op == "relu":
            x, = args
            result = max(0.0, get(x))
        elif op == "sub":
            x, y = args
            result = get(x) - get(y)
        else:
            raise RuntimeError("unknown primitive")
        if type(result) is not float or not math.isfinite(result) or not -1.0 <= result <= 2.0:
            raise RuntimeError("primitive outside numeric contract")
        values.append(result)
    outputs = tuple(get(i) for i in prog["outputs"])
    if any(x not in (0.0, 1.0) for x in outputs):
        raise RuntimeError("non-Boolean program output")
    return Execution(sha(program_bytes), sha(vector_raw), tuple(values), outputs)

def evaluate(graph, program_bytes, vector_raw):
    # This is the outer index/binding boundary, not primitive execution.
    p = _program(program_bytes)
    if (p["facts"] != list(graph.facts) or
            p["graph_sha256"] != sha(graph.graph_bytes) or
            p["admission_sha256"] != sha(graph.admission_bytes)):
        raise RuntimeError("artifact/decoder graph binding mismatch")
    receipt = execute(program_bytes, vector_raw)
    return decode(graph, receipt.outputs), receipt

def infer(raw_case):
    """Membership convenience boundary; not the compile-once suite runner."""
    def run():
        graph, seed = read_case(raw_case)
        program = compile_graph(graph)
        answer, _ = evaluate(graph, program, encode(graph, seed))
        return answer
    return guard(run)

def infer_vector(raw_compile, vector_raw):
    def run():
        graph = read_compile(raw_compile)
        program = compile_graph(graph)
        answer, _ = evaluate(graph, program, vector_raw)
        return answer
    return guard(run)

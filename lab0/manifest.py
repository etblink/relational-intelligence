"""Evaluator-only declarative manifest materializer. Not run during preparation.

No import of A, B, C, or their output labels. No automatic execution on import.
"""
from copy import deepcopy
from itertools import combinations, permutations, product
from .wire import canonical

SCHEMA = "ri-c0-v1"
CONTEXT = "lab0"

def _vertex(i):
    return {"id": "v"+str(i), "kind": "fact", "context": CONTEXT,
            "semantic": "sv"+str(i), "claim": None, "polarity": None,
            "source": "sv"+str(i), "vrefs": [], "erefs": []}

def _masks(n):
    shape_count = n * (1 << n)
    if n <= 2:
        yield from range(1 << shape_count)
    else:
        # The declared n=3 slice, in increasing integer-mask order,
        # without scanning the excluded 2^24 masks.
        yield from sorted(sum(1 << j for j in subset)
                          for k in range(3)
                          for subset in combinations(range(shape_count), k))

def _edges(n, mask):
    rows = []
    for j in range(n * (1 << n)):
        if mask & (1 << j):
            u, t = divmod(j, n)
            rows.append({"id": "e"+str(len(rows)), "kind": "rule",
                         "context": CONTEXT,
                         "premises": ["v"+str(i) for i in range(n) if u & (1 << i)],
                         "target": "v"+str(t), "source": "se"+str(j),
                         "vrefs": [], "erefs": []})
    return rows

def _transport_graph(vertices, edges, vm, em, reverse):
    vv = [{**v, "id": vm[v["id"]],
           "vrefs": sorted(vm[x] for x in v["vrefs"]),
           "erefs": sorted(em[x] for x in v["erefs"])} for v in vertices]
    ee = [{**e, "id": em[e["id"]],
           "premises": sorted(vm[x] for x in e["premises"]),
           "target": vm[e["target"]],
           "vrefs": sorted(vm[x] for x in e["vrefs"]),
           "erefs": sorted(em[x] for x in e["erefs"])} for e in edges]
    if reverse:
        vv.reverse()
        ee.reverse()
    admitted = sorted(e["id"] for e in ee)
    graph = {"schema": SCHEMA, "context": CONTEXT, "vertices": vv,
             "edges": ee, "admitted_ids": admitted}
    manifest = {"schema": SCHEMA, "context": CONTEXT,
                "rules": sorted(deepcopy(ee), key=lambda e: e["id"])}
    return graph, manifest

def exhaustive_rows():
    for n in range(4):
        vertices = [_vertex(i) for i in range(n)]
        identity = "".join(str(i) for i in range(n)) or "x"
        for mask in _masks(n):
            edges = _edges(n, mask)
            m = len(edges)
            for pi in permutations(range(n)):
                pi_key = "".join(map(str, pi)) or "x"
                vm = {"v"+str(i): "v"+str(pi[i]) for i in range(n)}
                for a, b in product(range(2), repeat=2):
                    em = {"e"+str(j): "e"+str(m-1-j if a else j) for j in range(m)}
                    graph, admission = _transport_graph(vertices, edges, vm, em, b)
                    prefix = f"E/{n}/{mask}/{pi_key}/{a}/{b}"
                    for seed_mask in range(1 << n):
                        seed_ids = sorted(vm["v"+str(i)] for i in range(n)
                                          if seed_mask & (1 << i))
                        yield {
                            "key": f"{prefix}/{seed_mask}",
                            "compile_key": prefix,
                            "origin_key": f"E/{n}/{mask}/{identity}/0/0/{seed_mask}",
                            "case": {"graph": deepcopy(graph), "admission": deepcopy(admission),
                                     "seed_ids": seed_ids},
                            "transport": {"vertex_map": dict(vm), "edge_map": dict(em)},
                            "expected_membership": None, "kind": "exhaustive",
                        }

def named_rows(fixtures):
    for row in fixtures["valid"]:
        mapping = row.get("transport")
        yield {
            "key": "N/"+row["id"], "compile_key": "N/"+row["compile_group"],
            "origin_key": None if mapping is None else "N/"+mapping["origin"],
            "case": deepcopy(row["case"]),
            "transport": None if mapping is None else
                {k: dict(mapping[k]) for k in ("vertex_map", "edge_map")},
            "expected_membership": list(row["expected_membership"]), "kind": "named",
        }

def valid_rows(fixtures):
    yield from exhaustive_rows()
    yield from named_rows(fixtures)

def invalid_rows(fixtures):
    for definition in fixtures["invalid"]:
        yield {"key": "I/"+definition["id"], "definition": deepcopy(definition)}

def write_rows(rows, stream):
    """Write canonical JSONL to caller-owned binary stream; no inference."""
    import hashlib
    digest = hashlib.sha256()
    count = 0
    for row in rows:
        data = canonical(row)
        if stream.write(data) != len(data):
            raise OSError("short manifest write")
        digest.update(data)
        count += 1
    return {"rows": count, "sha256": digest.hexdigest()}

def _pointer(root, path):
    if not path.startswith("/"):
        raise ValueError("unsupported fixture pointer")
    current = root
    pieces = path[1:].split("/")
    pieces = [p.replace("~1", "/").replace("~0", "~") for p in pieces]
    for item in pieces[:-1]:
        current = current[int(item)] if isinstance(current, list) else current[item]
    last = int(pieces[-1]) if isinstance(current, list) else pieces[-1]
    return current, last

def edited(base, edits):
    case = deepcopy(base)
    for edit in edits:
        parent, key = _pointer(case, edit["path"])
        op = edit["op"]
        if op == "replace":
            parent[key]  # demand existing target
            parent[key] = deepcopy(edit["value"])
        elif op == "append":
            parent[key].append(deepcopy(edit["value"]))
        elif op == "remove":
            del parent[key]
        else:
            raise ValueError("unknown fixture edit")
    return case

def expand_invalid(definition, fixtures):
    """Evaluator-only expansion. Bytes returned, never parsed or inferred here."""
    kind = definition["kind"]
    named = {r["id"]: r for r in fixtures["valid"]}
    if kind == "case_raw":
        return {"case_raw": definition["raw"].encode("utf-8")}
    if kind == "case_bytes":
        return {"case_raw": bytes.fromhex(definition["hex"])}
    if kind == "case_repeat_bytes":
        unit = bytes.fromhex(definition["byte_hex"])
        if len(unit) != 1:
            raise ValueError("invalid byte recipe")
        return {"case_raw": unit * definition["count"]}
    row = named[definition["base"]]
    base = row["case"]
    if kind == "case":
        return {"case_raw": canonical(edited(base, definition["edits"]))}
    if kind == "vector_raw":
        return {"compile_raw": canonical({k: base[k] for k in ("graph", "admission")}),
                "vector_raw": definition["raw"].encode("utf-8")}
    if kind == "transport":
        transport = row["transport"]
        mapping = definition.get("map_override", {k: transport[k]
                                  for k in ("vertex_map", "edge_map")})
        return {"origin_raw": canonical(named[transport["origin"]]["case"]),
                "target_raw": canonical(edited(base, definition["edits"])),
                "mapping_raw": canonical(mapping)}
    raise ValueError("unknown invalid fixture kind")

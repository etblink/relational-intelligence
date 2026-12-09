"""Graph-level observation transport, separate from inference."""
from .wire import parse, keys, token, need, read_case, canonical, guard

def _mapping(mapping, domain, target):
    need(type(mapping) is dict and set(mapping) == domain,
         "transport", "map domain")
    for value in mapping.values():
        token(value, "transport")
    need(set(mapping.values()) == target and len(mapping) == len(target),
         "transport", "map not bijective")

def signature(case, vm, em):
    """Normalized semantic record signature; only typed IDs are transformed."""
    g = case["graph"]
    def vertex(v):
        return {**v, "id": vm[v["id"]],
                "vrefs": sorted(vm[x] for x in v["vrefs"]),
                "erefs": sorted(em[x] for x in v["erefs"])}
    def edge(e):
        return {**e, "id": em[e["id"]],
                "premises": sorted(vm[x] for x in e["premises"]),
                "target": vm[e["target"]],
                "vrefs": sorted(vm[x] for x in e["vrefs"]),
                "erefs": sorted(em[x] for x in e["erefs"])}
    return {
        "graph": {**g,
            "vertices": sorted(map(vertex, g["vertices"]), key=lambda r: r["id"]),
            "edges": sorted(map(edge, g["edges"]), key=lambda r: r["id"]),
            "admitted_ids": sorted(em[x] for x in g["admitted_ids"])},
        "admission": {**case["admission"],
            "rules": sorted(map(edge, case["admission"]["rules"]), key=lambda r: r["id"])},
        "seed_ids": sorted(vm[x] for x in case["seed_ids"]),
    }

def validate(origin_raw, target_raw, mapping_raw):
    # Both cases must pass ordinary validation first.
    read_case(origin_raw)
    read_case(target_raw)
    origin, target = parse(origin_raw), parse(target_raw)
    mapping = parse(mapping_raw, "transport")
    keys(mapping, ("vertex_map", "edge_map"), "transport")
    vo = {r["id"] for r in origin["graph"]["vertices"]}
    eo = {r["id"] for r in origin["graph"]["edges"]}
    vt = {r["id"] for r in target["graph"]["vertices"]}
    et = {r["id"] for r in target["graph"]["edges"]}
    vm, em = mapping["vertex_map"], mapping["edge_map"]
    _mapping(vm, vo, vt)
    _mapping(em, eo, et)
    target_identity = signature(target, {v: v for v in vt}, {e: e for e in et})
    need(canonical(signature(origin, vm, em)) == canonical(target_identity),
         "transport", "record/manifest/seed signature mismatch")
    return {"status": "ok"}

def check(origin_raw, target_raw, mapping_raw):
    return guard(validate, origin_raw, target_raw, mapping_raw)

# Copyright 2026 xAI (original source); Apache-2.0.
# Modified by Relational Intelligence Project Lead, 2026-12-08.
# Local recovery derivative, NOT the unavailable Grok revision.
# Original byte-identical source and license: research/reviews/L1_BUILD_GROK_ORIGINAL/.
"""Evaluator-only manifest interpretation for the pinned L1 recipe.

This module is not reference A. It does not import the reference, does not
compute least closures, and does not emit laboratory results. Importing it
does not generate rows or read fixtures.

It records the exhaustive generation strategy, analytical counts, row-key
format, and structural checks for the named and invalid fixture document.
Named design labels are copied only by ``named_row`` when a caller supplies a
fixture row. They are not embedded here and must not be passed to a candidate
or treated as an oracle result.
"""

from __future__ import annotations

import hashlib
import json
import os
from typing import Iterator

SCHEDULE_NS = (0, 1, 2, 3)
PUBLISHED = {
    0: {"shapes": 0, "subsets": 1, "seeds": 1, "base_cases": 1, "variants": 4, "rows": 4},
    1: {"shapes": 2, "subsets": 4, "seeds": 2, "base_cases": 8, "variants": 16, "rows": 32},
    2: {"shapes": 8, "subsets": 256, "seeds": 4, "base_cases": 1024, "variants": 2048, "rows": 8192},
    3: {"shapes": 24, "subsets": 301, "seeds": 8, "base_cases": 2408, "variants": 7224, "rows": 57792},
}
PUBLISHED_TOTAL = {
    "subsets": 562,
    "base_cases": 3441,
    "variants": 9292,
    "rows": 66020,
    "before_presentation_factors": 16505,
    "named_rows": 25,
    "named_compile_groups": 22,
    "projection_overlaps": 17,
    "valid_row_labels": 66045,
    "compilation_labels": 9314,
    "invalid_labels": 42,
}
VALID_STAGES = frozenset(("parse", "graph", "admission", "seed", "vector", "transport"))
INVALID_KINDS = frozenset(
    ("case", "vector_raw", "case_raw", "case_bytes", "case_repeat_bytes", "transport")
)
EDIT_OPS = frozenset(("replace", "append", "remove"))
CASE_KEYS = frozenset(("graph", "admission", "seed_ids"))
GRAPH_KEYS = frozenset(("schema", "context", "vertices", "edges", "admitted_ids"))
EDGE_KEYS = frozenset(("id", "kind", "context", "premises", "target", "source", "vrefs", "erefs"))

__all__ = [
    "read_fixture_document",
    "load_checked_fixture_rows",
    "write_checked_fixture_subset",
    "independently_read_valid_rows",
    "independently_read_invalid_rows",
    "analytical_schedule",
    "iter_masks",
    "iter_exhaustive_keys",
    "exhaustive_row",
    "named_row",
    "invalid_row",
    "canonical_json",
    "interpret_fixture_document",
]


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("factorial of a negative integer")
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result


def binomial(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    result = 1
    for index in range(k):
        result = result * (n - index) // (index + 1)
    return result


def shape_count(n: int) -> int:
    if n not in SCHEDULE_NS:
        raise ValueError("exhaustive schedule is defined only for n = 0, 1, 2, 3")
    return n * (1 << n)


def popcount(mask: int) -> int:
    return bin(mask).count("1")


def rule_subset_count(n: int) -> int:
    shapes = shape_count(n)
    if n < 3:
        return 1 << shapes
    return sum(binomial(shapes, k) for k in range(3))


def analytical_schedule() -> dict:
    """Derive the published counts from the recipe. No graphs are built."""
    rows = []
    before = 0
    for n in SCHEDULE_NS:
        subsets = rule_subset_count(n)
        seeds = 1 << n
        base_cases = subsets * seeds
        permutations = factorial(n)
        variants = subsets * permutations * 4
        scheduled = variants * seeds
        before += base_cases * permutations
        derived = {
            "n": n,
            "shapes": shape_count(n),
            "subsets": subsets,
            "seeds": seeds,
            "base_cases": base_cases,
            "permutations": permutations,
            "variants": variants,
            "rows": scheduled,
        }
        if derived["shapes"] != PUBLISHED[n]["shapes"]:
            raise RuntimeError("shape count disagrees with the published table")
        for field in ("subsets", "seeds", "base_cases", "variants", "rows"):
            if derived[field] != PUBLISHED[n][field]:
                raise RuntimeError("schedule count disagrees with the published table: " + field)
        rows.append(derived)
    totals = {
        "subsets": sum(row["subsets"] for row in rows),
        "base_cases": sum(row["base_cases"] for row in rows),
        "variants": sum(row["variants"] for row in rows),
        "rows": sum(row["rows"] for row in rows),
        "before_presentation_factors": before,
    }
    for field, expected in (
        ("subsets", 562),
        ("base_cases", 3441),
        ("variants", 9292),
        ("rows", 66020),
        ("before_presentation_factors", 16505),
    ):
        if totals[field] != expected:
            raise RuntimeError("total disagrees with the published table: " + field)
    named_rows = PUBLISHED_TOTAL["named_rows"]
    named_groups = PUBLISHED_TOTAL["named_compile_groups"]
    totals["valid_row_labels"] = totals["rows"] + named_rows
    totals["compilation_labels"] = totals["variants"] + named_groups
    if totals["valid_row_labels"] != 66045 or totals["compilation_labels"] != 9314:
        raise RuntimeError("combined label count disagrees with the manifest")
    totals["rows_by_n"] = rows
    return totals


def iter_masks(n: int) -> Iterator[int]:
    """Increasing integer masks. For n = 3, popcount is at most 2.

    Two-bit masks are generated combinatorially and sorted into integer order.
    Emitting k = 0, then k = 1, then k = 2 without a numeric sort would be the
    wrong order: mask 3 is smaller than mask 4.
    """
    shapes = shape_count(n)
    if n < 3:
        yield from range(1 << shapes)
        return
    masks = [0]
    for bit in range(shapes):
        masks.append(1 << bit)
    for low in range(shapes):
        for high in range(low + 1, shapes):
            masks.append((1 << low) | (1 << high))
    masks.sort()
    if len(masks) != rule_subset_count(n):
        raise RuntimeError("n = 3 mask enumeration does not match the binomial count")
    previous = -1
    for mask in masks:
        if mask <= previous or popcount(mask) > 2:
            raise RuntimeError("n = 3 masks are not strictly increasing or exceed popcount 2")
        previous = mask
        yield mask


def lex_permutations(n: int) -> Iterator[tuple]:
    if n == 0:
        yield ()
        return
    if n < 0:
        raise ValueError("negative permutation width")

    def expand(prefix: tuple, rest: tuple) -> Iterator[tuple]:
        if not rest:
            yield prefix
            return
        for index, value in enumerate(rest):
            yield from expand(prefix + (value,), rest[:index] + rest[index + 1 :])

    yield from expand((), tuple(range(n)))


def pi_text(pi: tuple) -> str:
    """Concatenated decimal indices, or ``x`` when the tuple is empty.

    This encoding is unambiguous for the scheduled domain n <= 3. It is the
    reading adopted for both ordinary pi slots and the identity tuple.
    """
    if len(pi) == 0:
        return "x"
    return "".join(str(index) for index in pi)


def identity_pi(n: int) -> tuple:
    return tuple(range(n))


def exhaustive_key(n: int, mask: int, pi: tuple, edge_factor: int, order_factor: int, seed_mask: int) -> str:
    return f"E/{n}/{mask}/{pi_text(pi)}/{edge_factor}/{order_factor}/{seed_mask}"


def exhaustive_compile_key(n: int, mask: int, pi: tuple, edge_factor: int, order_factor: int) -> str:
    return f"E/{n}/{mask}/{pi_text(pi)}/{edge_factor}/{order_factor}"


def origin_key(n: int, mask: int, seed_mask: int) -> str:
    return exhaustive_key(n, mask, identity_pi(n), 0, 0, seed_mask)


def iter_exhaustive_keys() -> Iterator[str]:
    """Key order: n, mask, lexicographic pi, edge factor, order factor, seed."""
    for n in SCHEDULE_NS:
        for mask in iter_masks(n):
            for pi in lex_permutations(n):
                for edge_factor in (0, 1):
                    for order_factor in (0, 1):
                        for seed_mask in range(1 << n):
                            yield exhaustive_key(n, mask, pi, edge_factor, order_factor, seed_mask)


def _vertex(index: int) -> dict:
    token = "sv" + str(index)
    return {
        "id": "v" + str(index),
        "kind": "fact",
        "context": "lab0",
        "semantic": token,
        "claim": None,
        "polarity": None,
        "source": token,
        "vrefs": [],
        "erefs": [],
    }


def shape_from_ordinal(n: int, ordinal: int) -> tuple:
    """Ordinal j = n * premise_mask + target, target in 0..n-1."""
    if n <= 0:
        raise ValueError("n = 0 has no rule shapes")
    premise_mask, target = divmod(ordinal, n)
    premises = ["v" + str(index) for index in range(n) if (premise_mask >> index) & 1]
    premises.sort()
    return premises, "v" + str(target)


def _copy_edge(edge: dict) -> dict:
    return {
        "id": edge["id"],
        "kind": edge["kind"],
        "context": edge["context"],
        "premises": list(edge["premises"]),
        "target": edge["target"],
        "source": edge["source"],
        "vrefs": list(edge["vrefs"]),
        "erefs": list(edge["erefs"]),
    }


def base_case(n: int, mask: int, seed_mask: int) -> dict:
    """One identity-presentation base case. Membership is not computed."""
    shapes = shape_count(n)
    if mask < 0 or mask >= (1 << shapes):
        raise ValueError("rule-subset mask is outside the shape-bit width")
    if n == 3 and popcount(mask) > 2:
        raise ValueError("n = 3 schedule retains only masks with popcount <= 2")
    if seed_mask < 0 or seed_mask >= (1 << n):
        raise ValueError("seed mask is outside the vertex width")
    edges = []
    compact = 0
    for ordinal in range(shapes):
        if ((mask >> ordinal) & 1) == 0:
            continue
        premises, target = shape_from_ordinal(n, ordinal)
        edges.append(
            {
                "id": "e" + str(compact),
                "kind": "rule",
                "context": "lab0",
                "premises": premises,
                "target": target,
                "source": "se" + str(ordinal),
                "vrefs": [],
                "erefs": [],
            }
        )
        compact += 1
    admitted_ids = sorted(edge["id"] for edge in edges)
    rules = sorted((_copy_edge(edge) for edge in edges), key=lambda edge: edge["id"])
    seed_ids = sorted("v" + str(index) for index in range(n) if (seed_mask >> index) & 1)
    return {
        "graph": {
            "schema": "ri-c0-v1",
            "context": "lab0",
            "vertices": [_vertex(index) for index in range(n)],
            "edges": edges,
            "admitted_ids": admitted_ids,
        },
        "admission": {"schema": "ri-c0-v1", "context": "lab0", "rules": rules},
        "seed_ids": seed_ids,
    }


def _map_sorted(values: list, mapping: dict) -> list:
    return sorted(mapping[value] for value in values)


def transport_base(n: int, mask: int, pi: tuple, edge_factor: int, order_factor: int, seed_mask: int) -> tuple:
    """Transport a base case. Set fields are ASCII-sorted; list reversal is positional.

    Semantic and source tokens stay on the original record. They are not
    rewritten from the destination index. Admission rules are sorted by
    destination edge id and are not the reversed graph-edge list.
    """
    if edge_factor not in (0, 1) or order_factor not in (0, 1):
        raise ValueError("presentation factors must be 0 or 1")
    if len(pi) != n or sorted(pi) != list(range(n)):
        raise ValueError("pi must be a permutation of 0..n-1")
    case = base_case(n, mask, seed_mask)
    vertex_map = {"v" + str(index): "v" + str(pi[index]) for index in range(n)}
    edges = case["graph"]["edges"]
    width = len(edges)
    edge_map = {}
    for index, edge in enumerate(edges):
        edge_map[edge["id"]] = edge["id"] if edge_factor == 0 else "e" + str(width - 1 - index)
    vertices = []
    for vertex in case["graph"]["vertices"]:
        vertices.append(
            {
                "id": vertex_map[vertex["id"]],
                "kind": vertex["kind"],
                "context": vertex["context"],
                "semantic": vertex["semantic"],
                "claim": vertex["claim"],
                "polarity": vertex["polarity"],
                "source": vertex["source"],
                "vrefs": _map_sorted(vertex["vrefs"], vertex_map),
                "erefs": _map_sorted(vertex["erefs"], edge_map),
            }
        )
    transported_edges = []
    for edge in edges:
        transported_edges.append(
            {
                "id": edge_map[edge["id"]],
                "kind": edge["kind"],
                "context": edge["context"],
                "premises": _map_sorted(edge["premises"], vertex_map),
                "target": vertex_map[edge["target"]],
                "source": edge["source"],
                "vrefs": _map_sorted(edge["vrefs"], vertex_map),
                "erefs": _map_sorted(edge["erefs"], edge_map),
            }
        )
    if order_factor == 1:
        vertices.reverse()
        transported_edges.reverse()
    admitted_ids = _map_sorted(case["graph"]["admitted_ids"], edge_map)
    by_id = {edge["id"]: edge for edge in transported_edges}
    rules = [_copy_edge(by_id[edge_id]) for edge_id in admitted_ids]
    seed_ids = _map_sorted(case["seed_ids"], vertex_map)
    transported = {
        "graph": {
            "schema": "ri-c0-v1",
            "context": "lab0",
            "vertices": vertices,
            "edges": transported_edges,
            "admitted_ids": admitted_ids,
        },
        "admission": {"schema": "ri-c0-v1", "context": "lab0", "rules": rules},
        "seed_ids": seed_ids,
    }
    return transported, vertex_map, edge_map


def exhaustive_row(n: int, mask: int, pi: tuple, edge_factor: int, order_factor: int, seed_mask: int) -> dict:
    case, vertex_map, edge_map = transport_base(n, mask, pi, edge_factor, order_factor, seed_mask)
    return {
        "key": exhaustive_key(n, mask, pi, edge_factor, order_factor, seed_mask),
        "compile_key": exhaustive_compile_key(n, mask, pi, edge_factor, order_factor),
        "origin_key": origin_key(n, mask, seed_mask),
        "case": case,
        "transport": {"vertex_map": vertex_map, "edge_map": edge_map},
        "expected_membership": None,
        "kind": "exhaustive",
    }


def named_row(fixture_row: dict) -> dict:
    """Copy one named fixture into a manifest row. The design label is not recomputed."""
    transport = fixture_row.get("transport")
    if transport is None:
        origin = None
        transport_value = None
    else:
        origin = "N/" + transport["origin"]
        transport_value = {
            "vertex_map": transport["vertex_map"],
            "edge_map": transport["edge_map"],
        }
    return {
        "key": "N/" + fixture_row["id"],
        "compile_key": "N/" + fixture_row["compile_group"],
        "origin_key": origin,
        "case": fixture_row["case"],
        "transport": transport_value,
        "expected_membership": fixture_row["expected_membership"],
        "kind": "named",
    }


def invalid_row(fixture_row: dict) -> dict:
    """Invalid JSONL definition: the unmodified fixture object, with no edit expansion."""
    return {"key": "I/" + fixture_row["id"], "definition": fixture_row}


# Restore the original external encoder after Claude review N1/Q5.
def _canon_string(text: str) -> bytes:
    pieces = ['"']
    for ch in text:
        code = ord(ch)
        if 0xD800 <= code <= 0xDFFF:
            raise ValueError("unpaired surrogate in manifest string")
        if ch == '"':
            pieces.append('\\"')
        elif ch == "\\":
            pieces.append("\\\\")
        elif ch == "\b":
            pieces.append("\\b")
        elif ch == "\f":
            pieces.append("\\f")
        elif ch == "\n":
            pieces.append("\\n")
        elif ch == "\r":
            pieces.append("\\r")
        elif ch == "\t":
            pieces.append("\\t")
        elif code < 0x20 or code > 0x7E:
            if code > 0xFFFF:
                code -= 0x10000
                high = 0xD800 + (code >> 10)
                low = 0xDC00 + (code & 0x3FF)
                pieces.append("\\u%04x\\u%04x" % (high, low))
            else:
                pieces.append("\\u%04x" % code)
        else:
            pieces.append(ch)
    pieces.append('"')
    return "".join(pieces).encode("ascii")


def canonical_json(value: object) -> bytes:
    """ASCII JSON, keys sorted by code point, no insignificant whitespace.

    Escape choice, where a string needs one, is short JSON escapes for the
    common controls and lowercase ``\\u00xx`` otherwise. Slash is not escaped.
    The scheduled names and the checked-in fixtures do not require escapes.
    """
    if value is None:
        return b"null"
    if value is True:
        return b"true"
    if value is False:
        return b"false"
    if type(value) is str:
        return _canon_string(value)
    if type(value) is int:
        if value < 0:
            raise ValueError("this encoder does not freeze a negative-number form")
        return str(value).encode("ascii")
    if type(value) is list:
        return b"[" + b",".join(canonical_json(item) for item in value) + b"]"
    if type(value) is dict:
        if any(type(key) is not str for key in value):
            raise TypeError("canonical object keys must be strings")
        parts = []
        for key in sorted(value):
            if type(key) is not str:
                raise TypeError("canonical object keys must be strings")
            parts.append(_canon_string(key) + b":" + canonical_json(value[key]))
        return b"{" + b",".join(parts) + b"}"
    raise TypeError("value is outside the canonical manifest vocabulary")


def canonical_row(value: dict) -> bytes:
    return canonical_json(value) + b"\n"


def sha256_row_bytes(rows: list) -> str:
    """Hash concatenated canonical row bytes, each already ending in LF. Not called on import."""
    digest = hashlib.sha256()
    for row in rows:
        if type(row) is not bytes or not row.endswith(b"\n"):
            raise ValueError("each row must be bytes ending in LF")
        digest.update(row)
    return digest.hexdigest()


def projection_in_exhaustive_domain(case: dict) -> bool:
    """True when the admitted fact-carrier/seed/shape projection is in the scheduled domain.

    Metadata, resources, citations, and nonadmitted rules are forgotten.
    Presentation ids are forgotten. Duplicate admitted incidences are not
    collapsed: a repeated shape is outside the exhaustive simple-set domain.
    For n = 3 only projections with at most two admitted shapes qualify.
    Every seed subset of an in-domain carrier qualifies, because the schedule
    enumerates all seed masks.
    """
    graph = case["graph"]
    carrier = [vertex["id"] for vertex in graph["vertices"] if vertex["kind"] in ("fact", "signed")]
    n = len(carrier)
    if n > 3:
        return False
    carrier_ids = set(carrier)
    edges = {edge["id"]: edge for edge in graph["edges"]}
    shapes = []
    for admitted_id in graph["admitted_ids"]:
        edge = edges.get(admitted_id)
        if edge is None or edge["kind"] != "rule":
            return False
        if edge["target"] not in carrier_ids:
            return False
        if any(premise not in carrier_ids for premise in edge["premises"]):
            return False
        shapes.append((tuple(sorted(edge["premises"])), edge["target"]))
    if len(shapes) != len(set(shapes)):
        return False
    if n == 3 and len(shapes) > 2:
        return False
    seeds = case["seed_ids"]
    if len(seeds) != len(set(seeds)):
        return False
    if any(seed not in carrier_ids for seed in seeds):
        return False
    return True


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


def _association_holds(case: dict) -> bool:
    graph = case["graph"]
    admission = case["admission"]
    if set(graph) != GRAPH_KEYS or set(admission) != {"schema", "context", "rules"}:
        return False
    if graph["schema"] != "ri-c0-v1" or admission["schema"] != "ri-c0-v1":
        return False
    if graph["context"] != admission["context"]:
        return False
    edges = {edge["id"]: edge for edge in graph["edges"]}
    rules = admission["rules"]
    rule_ids = [rule["id"] for rule in rules]
    if len(rule_ids) != len(set(rule_ids)):
        return False
    if set(rule_ids) != set(graph["admitted_ids"]):
        return False
    if len(graph["admitted_ids"]) != len(set(graph["admitted_ids"])):
        return False
    for rule in rules:
        if set(rule) != EDGE_KEYS:
            return False
        edge = edges.get(rule["id"])
        if edge is None or edge["kind"] != "rule" or rule["kind"] != "rule":
            return False
        if _edge_signature(rule) != _edge_signature(edge):
            return False
    return True


def _labels_are_sorted_unique_strings(label: object) -> bool:
    if type(label) is not list or any(type(item) is not str for item in label):
        return False
    return label == sorted(set(label))


def _transport_pair_holds(origin: dict, image: dict, vertex_map: dict, edge_map: dict) -> bool:
    origin_graph = origin["graph"]
    image_graph = image["graph"]
    origin_vertices = {vertex["id"]: vertex for vertex in origin_graph["vertices"]}
    image_vertices = {vertex["id"]: vertex for vertex in image_graph["vertices"]}
    origin_edges = {edge["id"]: edge for edge in origin_graph["edges"]}
    image_edges = {edge["id"]: edge for edge in image_graph["edges"]}
    if set(vertex_map) != set(origin_vertices):
        return False
    if set(edge_map) != set(origin_edges):
        return False
    if len(set(vertex_map.values())) != len(vertex_map):
        return False
    if len(set(edge_map.values())) != len(edge_map):
        return False
    if set(vertex_map.values()) != set(image_vertices):
        return False
    if set(edge_map.values()) != set(image_edges):
        return False
    if set(vertex_map.values()) & set(edge_map.values()):
        return False
    if origin_graph["context"] != image_graph["context"] or origin_graph["schema"] != image_graph["schema"]:
        return False
    preserved = ("kind", "context", "semantic", "claim", "polarity", "source")
    for origin_id, origin_vertex in origin_vertices.items():
        image_vertex = image_vertices[vertex_map[origin_id]]
        if any(origin_vertex[field] != image_vertex[field] for field in preserved):
            return False
        if _map_sorted(origin_vertex["vrefs"], vertex_map) != sorted(image_vertex["vrefs"]):
            return False
        if _map_sorted(origin_vertex["erefs"], edge_map) != sorted(image_vertex["erefs"]):
            return False
    for origin_id, origin_edge in origin_edges.items():
        image_edge = image_edges[edge_map[origin_id]]
        if origin_edge["kind"] != image_edge["kind"] or origin_edge["context"] != image_edge["context"]:
            return False
        if origin_edge["source"] != image_edge["source"]:
            return False
        if vertex_map[origin_edge["target"]] != image_edge["target"]:
            return False
        if _map_sorted(origin_edge["premises"], vertex_map) != sorted(image_edge["premises"]):
            return False
        if _map_sorted(origin_edge["vrefs"], vertex_map) != sorted(image_edge["vrefs"]):
            return False
        if _map_sorted(origin_edge["erefs"], edge_map) != sorted(image_edge["erefs"]):
            return False
    if _map_sorted(origin_graph["admitted_ids"], edge_map) != sorted(image_graph["admitted_ids"]):
        return False
    if _map_sorted(origin["seed_ids"], vertex_map) != sorted(image["seed_ids"]):
        return False
    image_rules = {rule["id"]: rule for rule in image["admission"]["rules"]}
    mapped_ids = _map_sorted(origin_graph["admitted_ids"], edge_map)
    if set(image_rules) != set(mapped_ids):
        return False
    for origin_id in origin_graph["admitted_ids"]:
        origin_edge = origin_edges[origin_id]
        image_rule = image_rules[edge_map[origin_id]]
        if image_rule["kind"] != origin_edge["kind"] or image_rule["source"] != origin_edge["source"]:
            return False
        if image_rule["context"] != origin_edge["context"]:
            return False
        if vertex_map[origin_edge["target"]] != image_rule["target"]:
            return False
        if _map_sorted(origin_edge["premises"], vertex_map) != sorted(image_rule["premises"]):
            return False
        if _map_sorted(origin_edge["vrefs"], vertex_map) != sorted(image_rule["vrefs"]):
            return False
        if _map_sorted(origin_edge["erefs"], edge_map) != sorted(image_rule["erefs"]):
            return False
    return True


def _edit_shape_ok(edit: object) -> bool:
    if type(edit) is not dict:
        return False
    if (type(edit.get("op")) is not str or edit["op"] not in EDIT_OPS
            or type(edit.get("path")) is not str):
        return False
    if not edit["path"].startswith("/"):
        return False
    if edit["op"] == "remove":
        return "value" not in edit
    return "value" in edit


def interpret_fixture_document(document: dict) -> dict:
    """Structural reading of the named and invalid document.

    Does not compute membership, apply invalid edits, or hash materialized
    JSONL. Design labels are checked only for sorted unique string shape and
    are not copied into the report.
    """
    if type(document) is not dict:
        raise TypeError("fixture document must be an object")
    findings = []
    if document.get("schema") != "ri-c0-fixtures-v1":
        findings.append("fixture schema token is not ri-c0-fixtures-v1")
    if document.get("context") != "lab0":
        findings.append("fixture context is not lab0")
    valid = document.get("valid")
    invalid = document.get("invalid")
    if type(valid) is not list or type(invalid) is not list:
        raise ValueError("fixture document is missing valid or invalid arrays")
    schedule = analytical_schedule()
    by_id = {}
    groups = {}
    overlap_true = 0
    overlap_disagreements = []
    association_failures = []
    label_failures = []
    transport_rows = []
    required = {
        "id",
        "compile_group",
        "case",
        "expected_membership",
        "exhaustive_projected_overlap",
        "note",
    }
    for row in valid:
        if type(row) is not dict:
            findings.append("named row is not an object")
            continue
        extra = set(row) - required - {"transport"}
        if extra or not required <= set(row):
            findings.append("named row " + str(row.get("id")) + " has an unexpected key set")
            continue
        row_id = row["id"]
        if type(row_id) is not str or not row_id:
            findings.append("named row id must be a nonempty string")
            continue
        if row_id in by_id:
            findings.append("duplicate named id: " + row_id)
            continue
        if type(row["compile_group"]) is not str or not row["compile_group"]:
            findings.append(row_id + " invalid compile group")
            continue
        by_id[row_id] = row
        groups.setdefault(row["compile_group"], []).append(row_id)
        if row["exhaustive_projected_overlap"] is True:
            overlap_true += 1
        elif row["exhaustive_projected_overlap"] is not False:
            findings.append(row_id + " overlap flag is not a Boolean")
        case = row["case"]
        if type(case) is not dict or set(case) != CASE_KEYS:
            findings.append(row_id + " case keys are not exact")
            continue
        if not _association_holds(case):
            association_failures.append(row_id)
        if projection_in_exhaustive_domain(case) != row["exhaustive_projected_overlap"]:
            overlap_disagreements.append(row_id)
        if not _labels_are_sorted_unique_strings(row["expected_membership"]):
            label_failures.append(row_id)
        if "transport" in row:
            transport_rows.append(row_id)
    group_bytes = {}
    group_conflicts = []
    for group, ids in groups.items():
        blobs = []
        for row_id in ids:
            case = by_id[row_id]["case"]
            blobs.append(canonical_json(case["graph"]) + b"\n" + canonical_json(case["admission"]))
        group_bytes[group] = blobs[0]
        if any(blob != blobs[0] for blob in blobs):
            group_conflicts.append(group)
    transport_report = []
    for row_id in transport_rows:
        row = by_id[row_id]
        transport = row["transport"]
        if set(transport) != {"origin", "vertex_map", "edge_map"}:
            findings.append(row_id + " transport keys are not exactly origin, vertex_map, edge_map")
            continue
        origin_id = transport["origin"]
        origin = by_id.get(origin_id)
        if origin is None:
            findings.append(row_id + " transport origin is not a named row")
            continue
        holds = _transport_pair_holds(
            origin["case"], row["case"], transport["vertex_map"], transport["edge_map"]
        )
        transport_report.append({"id": row_id, "origin": origin_id, "preserves_declared_map": holds})
    kind_counts = {}
    stage_counts = {}
    invalid_findings = []
    seen_ids = set(by_id)
    for row in invalid:
        if type(row) is not dict:
            invalid_findings.append("invalid row is not an object")
            continue
        row_id = row.get("id")
        kind = row.get("kind")
        stage = row.get("stage")
        if type(row_id) is not str or not row_id or type(row.get("note")) is not str:
            invalid_findings.append("invalid row missing id or note")
            continue
        if row_id in seen_ids:
            invalid_findings.append("duplicate fixture id: " + row_id)
            continue
        seen_ids.add(row_id)
        if type(kind) is not str or kind not in INVALID_KINDS:
            invalid_findings.append(row_id + " has an unknown kind")
            continue
        if type(stage) is not str or stage not in VALID_STAGES:
            invalid_findings.append(row_id + " has an unknown stage")
            continue
        kind_counts[kind] = kind_counts.get(kind, 0) + 1
        stage_counts[stage] = stage_counts.get(stage, 0) + 1
        if kind == "case":
            if row.get("base") not in by_id:
                invalid_findings.append(row_id + " base is not a named row")
            edits = row.get("edits")
            if type(edits) is not list or not edits or any(not _edit_shape_ok(edit) for edit in edits):
                invalid_findings.append(row_id + " edits are not ordered pointer operations")
            if stage not in ("graph", "admission", "seed"):
                invalid_findings.append(row_id + " case-edit stage is outside graph/admission/seed")
        elif kind == "vector_raw":
            if row.get("base") not in by_id or type(row.get("raw")) is not str or stage != "vector":
                invalid_findings.append(row_id + " vector_raw declaration does not match the recipe")
        elif kind == "case_raw":
            if type(row.get("raw")) is not str or stage != "parse" or "base" in row:
                invalid_findings.append(row_id + " case_raw declaration does not match the recipe")
        elif kind == "case_bytes":
            if type(row.get("hex")) is not str or stage != "parse":
                invalid_findings.append(row_id + " case_bytes declaration does not match the recipe")
        elif kind == "case_repeat_bytes":
            if (
                type(row.get("byte_hex")) is not str
                or type(row.get("count")) is not int
                or stage != "parse"
            ):
                invalid_findings.append(row_id + " case_repeat_bytes declaration does not match the recipe")
        elif kind == "transport":
            if row.get("base") not in by_id or stage != "transport":
                invalid_findings.append(row_id + " transport declaration does not match the recipe")
            edits = row.get("edits")
            if type(edits) is not list or any(not _edit_shape_ok(edit) for edit in edits):
                invalid_findings.append(row_id + " transport edits are not pointer operations")
            if "map_override" in row:
                override = row["map_override"]
                if type(override) is not dict or set(override) != {"vertex_map", "edge_map"}:
                    invalid_findings.append(row_id + " map_override does not replace both maps")
    if len(valid) != 25:
        findings.append("named row count is not 25")
    if len(groups) != 22:
        findings.append("named compile-group count is not 22")
    if overlap_true != 17:
        findings.append("declared projection-overlap count is not 17")
    if len(invalid) != 42:
        findings.append("invalid row count is not 42")
    report = {
        "schedule": schedule,
        "named_rows": len(valid),
        "named_compile_groups": len(groups),
        "declared_projection_overlaps": overlap_true,
        "projection_disagreements": overlap_disagreements,
        "association_failures": association_failures,
        "label_shape_failures": label_failures,
        "compile_group_conflicts": group_conflicts,
        "transport": transport_report,
        "invalid_rows": len(invalid),
        "invalid_kind_counts": kind_counts,
        "invalid_stage_counts": stage_counts,
        "findings": findings + invalid_findings,
        "row_key_rules": {
            "exhaustive": "E/n/M/pi/a/b/s",
            "origin": "E/n/M/identity/0/0/s with identity concatenated or x",
            "compile_exhaustive": "E/n/M/pi/a/b",
            "named": "N/{id}",
            "named_compile": "N/{compile_group}",
            "named_origin_when_declared": "N/{origin id}",
            "invalid": "I/{id}",
            "valid_object_keys": [
                "case",
                "compile_key",
                "expected_membership",
                "key",
                "kind",
                "origin_key",
                "transport",
            ],
        },
    }
    return report


# Local recovery additions; revised after Claude review B1/B2.
# All production entry points take pinned raw bytes and mandatory validation.
# The parsed-object helper is intentionally private.
FIXTURE_SHA256 = "81ae7c0e609c34a9817445f5c64c10b5c8f4a768782e98bf381298fafc759883"
MAX_FIXTURE_BYTES = 2 * 1024 * 1024

def _no_duplicate_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate object key: " + key)
        obj[key] = value
    return obj


def _reject_constant(value):
    raise ValueError("nonstandard JSON number: " + value)


def read_fixture_document(raw: bytes) -> dict:
    """Strict read of evaluator fixture bytes, not a public case parser."""
    if type(raw) is not bytes:
        raise TypeError("fixture bytes required")
    if len(raw) > MAX_FIXTURE_BYTES:
        raise ValueError("fixture byte cap")
    result = json.loads(raw.decode("utf-8"), object_pairs_hook=_no_duplicate_keys,
                        parse_constant=_reject_constant)
    if type(result) is not dict:
        raise ValueError("fixture document is not an object")
    # The restored serializer rejects non-vocabulary values and unpaired
    # surrogates in keys/values. Raw malformed requests are escaped text
    # or hex recipes inside the evaluator definition, not malformed outer JSON.
    canonical_json(result)
    return result


def _checked_fixture_rows(document: dict, validate_case):
    """Private structural + validation-only check of the pinned 67 rows."""
    if not callable(validate_case):
        raise TypeError("validation-only case callable required")
    report = interpret_fixture_document(document)
    for field in ("findings", "projection_disagreements", "association_failures",
                  "label_shape_failures", "compile_group_conflicts"):
        if report[field]:
            raise ValueError("fixture interpretation failed: " + field)
    if any(not item["preserves_declared_map"] for item in report["transport"]):
        raise ValueError("transport declaration failed")
    if (report["named_rows"], report["named_compile_groups"],
        report["declared_projection_overlaps"], report["invalid_rows"]) != (25, 22, 17, 42):
        raise ValueError("fixture count disagreement")
    for row in document["valid"]:
        answer = validate_case(canonical_json(row["case"]) + b"\n")
        if type(answer) is not dict or answer != {"status": "ok"}:
            raise ValueError("named case failed validation-only check: " + row["id"])
    rows = [named_row(row) for row in document["valid"]]
    rows.extend(invalid_row(row) for row in document["invalid"])
    ids = [row["id"] for row in document["valid"] + document["invalid"]]
    if len(rows) != 67 or len(ids) != len(set(ids)):
        raise ValueError("fixture id uniqueness or count")
    encoded = []
    keys = set()
    for row in rows:
        raw = canonical_row(row)
        decoded = read_fixture_document(raw)
        if canonical_row(decoded) != raw or decoded["key"] in keys:
            raise ValueError("row encoding or duplicate key")
        keys.add(decoded["key"])
        encoded.append(raw)
    digest = sha256_row_bytes(encoded)
    if hashlib.sha256(b"".join(encoded)).hexdigest() != digest:
        raise RuntimeError("fixture byte digest disagreement")
    return {"rows": tuple(encoded), "sha256": digest,
            "row_sha256": tuple(hashlib.sha256(row).hexdigest() for row in encoded)}


def load_checked_fixture_rows(raw: bytes, validate_case):
    """Supported pinned fixture entry point; no caller-selected digest."""
    if type(raw) is not bytes:
        raise TypeError("fixture bytes required")
    if len(raw) > MAX_FIXTURE_BYTES or hashlib.sha256(raw).hexdigest() != FIXTURE_SHA256:
        raise ValueError("fixture file digest or cap mismatch")
    document = read_fixture_document(raw)
    checked = _checked_fixture_rows(document, validate_case)
    return document, checked


def write_checked_fixture_subset(raw: bytes, destination, validate_case):
    """Exclusive-create and sync named+invalid subset, not a full manifest."""
    _, checked = load_checked_fixture_rows(raw, validate_case)
    with open(destination, "xb") as stream:
        for row in checked["rows"]:
            if stream.write(row) != len(row):
                raise OSError("short fixture write")
        stream.flush()
        os.fsync(stream.fileno())
    with open(destination, "rb") as stream:
        reopened = stream.read()
    if reopened != b"".join(checked["rows"]) or hashlib.sha256(reopened).hexdigest() != checked["sha256"]:
        raise RuntimeError("reopened fixture bytes disagree")
    return {"rows": len(checked["rows"]), "sha256": checked["sha256"],
            "row_sha256": checked["row_sha256"]}


def independently_read_valid_rows(raw: bytes, validate_case):
    """External-derived generation strategy; gate raw bytes before first row."""
    document, _ = load_checked_fixture_rows(raw, validate_case)
    for n in SCHEDULE_NS:
        for mask in iter_masks(n):
            for pi in lex_permutations(n):
                for a in (0, 1):
                    for b in (0, 1):
                        for seed in range(1 << n):
                            yield exhaustive_row(n, mask, pi, a, b, seed)
    for row in document["valid"]:
        yield named_row(row)


def independently_read_invalid_rows(raw: bytes, validate_case):
    document, _ = load_checked_fixture_rows(raw, validate_case)
    for row in document["invalid"]:
        yield invalid_row(row)

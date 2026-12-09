"""Evaluator-only structural negative-control recipes. No execution on import.

These mutations deliberately produce plausible, executable wrong DAGs. Never
send them through the ordinary accepted-artifact path. Freeze the isolated
control procedure before running them at L2.
"""
from copy import deepcopy
import json
from .wire import canonical

def omit_parallel_occurrence(original, single_rule):
    """C07a (two rules) vs C07b (e0 removed, e1 remains).

    Bind the single-rule arithmetic to the original graph/manifest and restore
    the original root-list cardinality. Both parallel singleton roots alias the
    same fact wire. The extra declared root is not actually consumed by the
    target OR tree. This is intentionally invalid under the original contract.
    """
    full, reduced = json.loads(original), json.loads(single_rule)
    if (full["facts"] != ["a", "b"] or reduced["facts"] != full["facts"]
        or full["rules"] != ["e0", "e1"] or reduced["rules"] != ["e1"]
        or len(full["rounds"]) != 2 or len(reduced["rounds"]) != 2):
        raise ValueError("wrong control fixtures")
    mutant = deepcopy(reduced)
    for key in ("graph_sha256", "admission_sha256", "rules"):
        mutant[key] = deepcopy(full[key])
    for record in mutant["rounds"]:
        if len(record["edge_roots"]) != 1:
            raise ValueError("unexpected root count")
        record["edge_roots"] *= 2
    return canonical(mutant)

def inplace_chain(original):
    """C03a seeded a=>b=>c=>d, replace synchronous reads by new predecessors.

    Each target has one incoming singleton rule, hence one binary OR join
    lowered to add, shift, relu, sub. In lexical vertex order the newly
    calculated predecessor wire precedes the consumer's add in the DAG.
    """
    mutant = json.loads(original)
    if (mutant["facts"] != ["a", "b", "c", "d"]
        or mutant["rules"] != ["e0", "e1", "e2"]
        or len(mutant["rounds"]) != 4):
        raise ValueError("wrong chain fixture")
    for record in mutant["rounds"]:
        for rule_index, target_index in ((1, 2), (2, 3)):
            predecessor = record["state"][target_index-1]
            output = record["state"][target_index]
            add_index = output - 3
            node = mutant["nodes"][add_index]
            if (node[0] != "add" or node[2] != record["edge_roots"][rule_index]
                or predecessor >= add_index):
                raise ValueError("unexpected chain lowering")
            record["edge_roots"][rule_index] = predecessor
            node[2] = predecessor
    return canonical(mutant)

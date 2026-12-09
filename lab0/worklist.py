"""Baseline B: indexed FIFO pending counts, separate from A and C."""
from collections import deque
from .wire import read_case, membership, guard

def closure(graph, seed):
    n = len(graph.facts)
    incident = [[] for _ in range(n)]
    pending = []
    for i, rule in enumerate(graph.rules):
        pending.append(len(rule.premises))
        for u in rule.premises:
            incident[u].append(i)
    reached = [False] * n
    processed = [False] * n
    fired = [False] * len(graph.rules)
    queue = deque()
    def admit(v):
        if not reached[v]:
            reached[v] = True
            queue.append(v)
    for v in seed:
        admit(v)
    for i, rule in enumerate(graph.rules):
        if pending[i] == 0:
            fired[i] = True
            admit(rule.target)
    while queue:
        u = queue.popleft()
        if processed[u]:
            raise RuntimeError("duplicate pop")
        processed[u] = True
        for i in incident[u]:
            pending[i] -= 1
            if pending[i] < 0:
                raise RuntimeError("negative pending count")
            if pending[i] == 0:
                if fired[i]:
                    raise RuntimeError("duplicate rule firing")
                fired[i] = True
                admit(graph.rules[i].target)
    return tuple(i for i, bit in enumerate(reached) if bit)

def infer(raw_case):
    def run():
        g, seed = read_case(raw_case)
        return membership(g, closure(g, seed))
    return guard(run)

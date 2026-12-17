"""Exact finite pending-witness cost check; see PLAN.md."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import groupby
import json

WORLDS = ((0, 0), (1, 0), (0, 1))
MASKS = ((), (0,), (1,), (0, 1))
def target(w):
    return w == (0, 0)

def groups(worlds, cols):
    key = lambda w: tuple(w[j] for j in cols)
    return tuple(tuple(xs) for _, xs in groupby(sorted(worlds, key=key), key))

def certain(worlds):
    return len({target(w) for w in worlds}) == 1

def solve(q, delay):
    weights = (q, F(1, 2)-q, F(1, 2)-q, q)
    assert sum(weights) == 1
    assert all(sum(p for m,p in zip(MASKS,weights) if j in m) == F(1,2)
               for j in (0,1))

    @lru_cache(None)
    def actions(worlds, pending):
        if certain(worlds):
            return (("stop", F(0)),)
        costs = []
        for j in (0, 1):
            cells = groups(worlds, (j,))
            if len(cells) > 1:
                cost = F(1) + sum(F(len(c), len(worlds))*value(c,pending)
                                  for c in cells)
                costs.append((f"query{j}",cost))
        if pending:
            # Delivery law independent of the actual projected world.
            cost = delay
            for mask, p in zip(MASKS, weights):
                for c in groups(worlds, mask):
                    cost += p * F(len(c),len(worlds)) * value(c, False)
            costs.append(("wait",cost))
        return tuple(costs)

    def value(worlds, pending):
        return min(c for _, c in actions(worlds, pending))

    root = dict(actions(WORLDS, True))
    direct = value(WORLDS, False)
    expected_wait = delay + F(2,3) + q/3
    expected_query = 1 + F(2,3)*min(F(1), delay+F(1,2))
    assert root["wait"] == expected_wait
    assert root["query0"] == root["query1"] == expected_query
    assert direct == F(5,3)

    # Explicit per-world per-mask trace, all tied optimal policies.
    # An action at a given information state is chosen without the true world.
    def replay(worlds, actual, mask, pending):
        assert actual in worlds
        options = actions(worlds,pending)
        best = min(c for _,c in options)
        out = []
        for action,cost in options:
            if cost != best:
                continue
            if action == "stop":
                assert certain(worlds) and target(worlds[0]) == target(actual)
                out.append(F(0))
            elif action == "wait":
                cell = next(c for c in groups(worlds,mask) if actual in c)
                out.extend(delay+x for x in replay(cell,actual,mask,False))
            else:
                j = int(action[-1])
                cell = next(c for c in groups(worlds,(j,)) if actual in c)
                out.extend(1+x for x in replay(cell,actual,mask,pending))
        return out
    traces = sum(len(replay(WORLDS,w,m,True))
                 for m,p in zip(MASKS,weights) if p for w in WORLDS)

    pending_only_resolved = sum(p * F(sum(certain(c) for c in
                  [next(g for g in groups(WORLDS,m) if w in g) for w in WORLDS]),3)
                  for m,p in zip(MASKS,weights))
    assert pending_only_resolved == F(1,3) + q/3
    assert not certain(groups(WORLDS, ())[0])
    # Unlinked external context: either report permitted under every target.
    for reply in (0,1):
        compatible = tuple(w for w in WORLDS if reply in (0,1))
        assert not certain(compatible)
    best = min(root.values())
    return dict(q=str(q), delay=str(delay), wait=str(root["wait"]),
                query_first=str(root["query0"]), immediate_only=str(direct),
                optimum=str(best), best_actions=[a for a,c in root.items() if c==best],
                pending_only_resolved=str(pending_only_resolved),
                pending_only_open=str(1-pending_only_resolved),
                optimal_terminal_traces_checked=traces)

def main():
    qs=(F(0),F(1,4),F(1,2))
    ds=(F(0),F(1,2),F(5,6),F(11,12),F(1),F(5,4))
    rows=[solve(q,d) for d in ds for q in qs]
    selected=[r for r in rows if r["delay"]=="11/12"]
    assert [r["optimum"] for r in selected]==["19/12","5/3","5/3"]
    assert [r["best_actions"] for r in selected]==[
        ["wait"],["query0","query1","wait"],["query0","query1"]]
    print(json.dumps(dict(cases=len(rows), terminal_traces=sum(
        r["optimal_terminal_traces_checked"] for r in rows), rows=rows),
        sort_keys=True,indent=2))

if __name__ == "__main__":
    main()

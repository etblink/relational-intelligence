"""Post-primary control. Omit forced negatives using connected components."""
from collections import Counter
from itertools import combinations, permutations, product
import json
from audit import EDGES, add, move, archive
from learn import discover, compile_test


def prune(start, ask):
    # Reuse the frozen algorithm. Supply a deduction in place of a query
    # only when an earlier rejected pair joins the same two components.
    blocks = list(range(len(start)))
    different, asked, inferred = [], [], []

    def request(x):
        delta = [a-b for a,b in zip(x,start)]
        i, j = delta.index(1), delta.index(-1)
        a, b = blocks[i], blocks[j]
        assert a != b
        if any({blocks[u],blocks[v]}=={a,b} for u,v in different):
            inferred.append([i,j])
            return False
        answer = ask(x)
        asked.append([i,j,answer])
        if answer:
            blocks[:] = [a if k==b else k for k in blocks]
        else:
            different.append((i,j))
        return answer

    return discover(start,request), asked, inferred


def verify():
    _, judge = archive()
    anchor = (0,0,0,1,0,0)
    cases = {}
    counts = Counter()
    for order in permutations(range(6)):
        start = tuple(anchor[k] for k in order)
        mask = tuple(k<3 for k in order)
        key = mask,start
        if key not in cases:
            def truth(x):
                return judge(tuple(x[order.index(i)] for i in range(6)))
            original = discover(start,truth)
            current, asked, inferred = prune(start,truth)
            assert current == original and current['status']=='identified'
            for i,j in inferred:
                assert not truth(add(start,move(i,j)))
            assert len(asked)+len(inferred)==len(original['trace'])
            assert sum(r[2] for r in asked)==4
            cases[key]=len(asked)
            if order==tuple(range(6)):
                assert compile_test(current)==compile_test(original)
                original_order = dict(asked=asked, inferred=inferred)
        counts[cases[key]] += 1

    # For a common anchor e3 use every balanced split up to complement.
    # Holding the anchor fixed rules out any information in its location.
    groups = [set(t) for t in combinations(range(6),3) if 3 not in t]
    def crosses(g,e):
        return (e[0] in g) != (e[1] in g)
    survivors = Counter(sum(crosses(g,a) and crosses(g,b) for g in groups)
                        for a,b in product(EDGES,repeat=2))
    assert min(survivors)>=2
    assert max(counts)<=7
    for g in groups:
        def truth(x):
            return sum(x)==1 and sum(x[i] for i in g)==0
        current, asked, _ = prune(anchor,truth)
        assert current['status']=='identified' and len(asked)<=7
        assert current['span'].rank()==4
        assert all(sum(row[i] for i in g)==sum(row)==0 for row in current['span'].tolist())
    for weights in (range(6),(0,1,3,2,4,5)):
        def tilted(x):
            return sum(x)==1 and sum(w*y for w,y in zip(weights,x))==weights[3]
        result, asked, _ = prune(anchor,tilted)
        assert result['status']=='unresolved' and len(asked)==15

    # Even all permitted transfers fail to test affinity. Remove a valid
    # non-transfer point and compare every possible allowed answer.
    exception = (0,0,0,3,-2,0)
    assert judge(exception) and exception!=anchor
    assert all(add(anchor,move(i,j))!=exception for i,j in permutations(range(6),2))
    return dict(queries=dict(counts), original_order=original_order,
                balanced_splits=len(groups), two_rejection_survivors=dict(survivors),
                unresolved_queries=len(asked), hidden_exception=exception)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(),indent=2,sort_keys=True))

"""Targeted follow-up. Vary only the order of reliable questions."""
from collections import Counter
from itertools import product
import json

from audit_evidence import sample, difference, independent_menu, matrix
from planner import Plane, verify


def interactions(z):
    return tuple(z[i]*z[j] for i in (1,2) for j in (4,5))


def evaluate():
    anchor,normals,old = sample()
    plane = Plane(normals,anchor,2)
    menu = plane.menu(2)
    prices = independent_menu()
    price,first = min(menu,key=lambda q:(-sum(bool(x) for x in interactions(q[1])),*q))
    assert price==2 and all(interactions(first))
    assert all(not any(interactions(z)) for z,c in prices.items() if c==1)

    def test(weights,priority):
        calls = []
        def ask(point):
            z = difference(point,anchor)
            calls.append(z)
            return sum(a*b for a,b in zip(weights,interactions(z)))==0

        known = old
        budget = 14
        if priority:
            if not ask(plane.point(first)):
                return dict(status="refuted",cost=price,failed_at=first)
            known = old+[first]
            budget -= price
        r = verify(plane,known,menu,budget,ask)
        cost = sum(prices[z] for z in calls)
        assert len(set(calls))==len(calls) and cost<=14
        assert cost==r["cost"]+(price if priority else 0)
        if any(weights):
            assert r["status"]=="refuted"
            return dict(status="refuted",cost=cost,failed_at=calls[-1])
        assert r["status"]=="certified" and cost==14 and len(calls)==10
        assert matrix(old+calls,2).rank()==15
        return dict(status="certified",cost=cost,calls=calls)

    comparison, cancel, single = Counter(), [], []
    price_pairs = Counter()
    for w in product((-1,0,1),repeat=4):
        if not any(w):
            continue
        a,b = (test(w,v) for v in (False,True))
        x,y = a["cost"],b["cost"]
        improvement = "earlier" if y<x else "later" if y>x else "equal"
        comparison[improvement]+=1
        price_pairs[x,y]+=1
        if y!=price:
            cancel.append(dict(weights=w,standard=x,joint=y,failed_at=b["failed_at"]))
        if sum(map(abs,w))==1 and sum(w)==1:
            assert y==price
            single.append(dict(weights=w,standard=x,joint=y))
    assert len(single)==4 and sum(comparison.values())==80
    return dict(first=first,first_interactions=interactions(first),
                clean=[test((0,)*4,v) for v in (False,True)],
                single_terms=single,comparisons=dict(comparison),
                costs=[[x,y,count] for (x,y),count in sorted(price_pairs.items())],
                cancelled=cancel)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(evaluate(),indent=2,sort_keys=True))

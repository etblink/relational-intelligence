"""Independent coordinate chart, exact audit and counterexample challenges."""
import json
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path

from sympy import Matrix

from planner import Plane, verify

SOURCE = Path(__file__).resolve().parent.parent / "criterion_repair"


def read(name, digest):
    raw = (SOURCE / name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)


def sample():
    primary = read("result.json", "ea55039c2403942b2d7049c1714b92635a5c5d8b25ff284767f49a3bf5c2348b")
    run = read("followup.json", "f6c956eaedfeb88da70a399608885724613f5acc340cc389d03f1fde48ed7e32")
    anchor = tuple(primary["anchor"])
    normals = [list(map(int,r)) for r in primary["normals"]]
    old = [(0,)*6]
    for i,j,yes in run["original_order"]["asked"]:
        if yes:
            old.append(tuple(int(i==k)-int(j==k) for k in range(6)))
    assert len(old)==5
    return anchor, normals, old


def independent_menu():
    # Enumerate sums of physical transfers rather than free coordinates.
    moves = [(0,)*6] + [tuple(int(i==k)-int(j==k) for k in range(6))
                        for i,j in product(range(6),repeat=2) if i!=j]
    costs = {}
    for x,y in product(moves,repeat=2):
        z = tuple(a+b for a,b in zip(x,y))
        if sum(z[:3])==sum(z[3:])==0:
            price = max(1,int(any(x))+int(any(y)))
            costs[z] = min(price,costs.get(z,3))
    return costs


def independent_row(z,degree):
    # Eliminate the last index of each triple, not the first.
    coords = z[0],z[1],z[3],z[4]
    return [prod(x**e for x,e in zip(coords,powers))
            for powers in product(range(degree+1),repeat=4) if sum(powers)<=degree]


def matrix(points,degree):
    return Matrix([independent_row(z,degree) for z in points])


def deltas(record):
    return [tuple(row["delta"]) for row in record["trace"]]


def difference(x,origin):
    return tuple(a-b for a,b in zip(x,origin))


def check_gap(record, points, degree):
    assert record["status"]=="unresolved"
    alt = record["alternative"]
    assert all(len(term)<=degree for term,_ in alt["polynomial"])
    def value(z):
        return sum(Q(c)*prod(z[i] for i in term) for term,c in alt["polynomial"])
    assert all(value(z)==0 for z in points)
    z = tuple(map(Q,alt["displacement"]))
    assert sum(z[:3])==sum(z[3:])==0
    assert value(z)==Q(alt["value"])!=0


def audit():
    anchor, normals, old = sample()
    prices = independent_menu()
    single = sorted(z for z,price in prices.items() if price==1)
    assert set(old)<=set(single)
    result = {"sorted_legacy_approvals":sorted(old),"degrees":{}}
    for degree in (2,3):
        plane = Plane(normals,anchor,degree)
        menu = plane.menu(2)
        assert menu==sorted((cost,z) for z,cost in prices.items())
        assert plane.menu(1)==[(1,z) for z in single]
        dim = comb(4+degree,degree)
        r1 = matrix(single,degree).rank()
        assert matrix(prices,degree).rank()==dim
        yes = lambda point: True
        limited = verify(plane,[],plane.menu(1),1000,yes)
        assert limited["final_rank"]==r1
        check_gap(limited,single,degree)
        cases = {}
        for mode,initial in [("reuse",old),("fresh",[]),("all_singles_already_validated",single)]:
            r0 = matrix(initial,degree).rank() if initial else 0
            # All initial rows are price-one rows. One answer can add at
            # most one dimension. At least dim-r1 rows must cost two.
            bound = (dim-r0)+(dim-r1)
            full = verify(plane,initial,menu,1000,yes)
            assert full["status"]=="certified" and full["cost"]==bound
            assert full["initial_rank"]==r0 and len(full["trace"])==dim-r0
            chosen = deltas(full)
            assert not set(chosen).intersection(initial)
            assert sum(prices[z] for z in chosen)==bound
            # Select an independent subset of inherited rows.
            indices = matrix(initial,degree).T.rref()[1] if initial else []
            base = [initial[i] for i in indices]
            A = matrix(base+chosen,degree)
            inverse = A.inv()
            # Each inverse column is a polynomial that violates exactly
            # one basis row. Check it against all redundant approvals too.
            assert A*inverse==Matrix.eye(dim)
            if initial:
                assert (matrix(initial,degree)*inverse)[:,r0:].is_zero_matrix
            short = verify(plane,initial,menu,bound-1,yes)
            check_gap(short,initial+deltas(short),degree)
            cases[mode] = dict(full=full,minimum_cost=bound,
                               one_unit_short=short["alternative"],loss_witnesses=dim-r0,
                               exhaustive_questions=len(prices)-len(initial),
                               exhaustive_cost=sum(v for z,v in prices.items() if z not in initial))
        result["degrees"][degree] = dict(dimension=dim,one_transfer_rank=r1,
                                         one_transfer_gap=limited["alternative"],modes=cases)
    plane = Plane(normals,anchor,2)

    def challenge(degree, initial, veto):
        model = Plane(normals,anchor,degree)
        return verify(model,initial,model.menu(2),1000,
                      lambda x: veto(difference(x,anchor))==0)

    mixed = {}
    for i,j in product((1,2),(4,5)):
        def interaction(z):
            return z[i]*z[j]
        assert all(interaction(z)==0 for z in single)
        bad = challenge(2,old,interaction)
        assert bad["status"]=="refuted" and interaction(deltas(bad)[-1])!=0
        mixed[f"{i},{j}"] = dict(cost=bad["cost"],delta=deltas(bad)[-1])
    result["mixed_challenges"] = mixed
    blind = lambda z: z[0]*(z[0]+1)
    assert sum(blind(z)!=0 for z in old)==2
    cubic = lambda z: z[1]*z[4]*(z[1]-1)
    assert all(cubic(z)==0 for z in old)
    for label, hidden, mode, degree in [("shared_omission",blind,[],2),
                                         ("cubic_omission",cubic,old,3)]:
        unsound = challenge(2,old,hidden)
        assert unsound["status"]=="certified"
        caught = challenge(degree,mode,hidden)
        assert caught["status"]=="refuted"
        failure = deltas(caught)[-1]
        assert hidden(failure)!=0
        result[label] = dict(violated_premise_result=unsound["status"],
                             corrected_result=caught["status"],counterexample=failure,
                             veto_value=hidden(failure),detection_cost=caught["cost"])
    # Even a reliable source with the full radius-two menu has a blind spot.
    quintic = lambda z: prod(z[1]-i for i in range(-2,3))
    assert all(quintic(z)==0 for z in prices)
    outside = (-3,3,0,0,0,0)
    assert quintic(outside)!=0
    result["unbounded_control"] = dict(all_available=len(prices),counterexample=outside,
                                       veto_value=quintic(outside))
    no_source = verify(plane,[],[],0,lambda _: False)
    check_gap(no_source,[],2)
    result["no_reliable_answers"] = no_source["status"]
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(audit(),indent=2,sort_keys=True))

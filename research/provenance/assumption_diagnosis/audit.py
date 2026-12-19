"""Score the frozen policy. The learner sees points and Booleans only."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
import json
from math import lcm, prod
from pathlib import Path
import sys

from diagnose import Family, resolve

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'evidence_adequacy'))
from audit_evidence import independent_menu, independent_row, sample
from planner import Plane

anchor,normals,_ = sample()
prices = independent_menu()
points = sorted(prices)
assert len(points)==73 and sorted(Plane(normals,anchor,2).menu(2))==sorted((v,k) for k,v in prices.items())
costs = tuple(prices[z] for z in points)
chart = [tuple(z[i] for i in (1,2,4,5)) for z in points]
assert len(set(chart))==len(chart)
models = [Family(chart,d) for d in range(5)]


def planted(z):
    t = z[1]-z[0]
    return dict(clean=0, affine=z[1], mixed=z[1]*z[4],
                inherited=z[0]*(z[0]+1), cubic=z[1]*z[4]*(z[1]-1),
                outside=prod(z[1]-i for i in range(-2,3)),
                single=prod(t-k for k in range(-4,4)),
                double=prod(t-k for k in range(-3,4)))


def invert(y,i):
    return y if i is None else y[:i]+(not y[i],)+y[i+1:]


@cache
def alt_rows(d):
    # Use a different, nonsingular chart to verify the implication.
    return [independent_row(z,d) for z in points]


@cache
def checked(y,d=2):
    cert = models[d].certificate(y)
    if cert["fits"]:
        terms = cert["coefficients"]
        assert all(len(t)<=d and all(0<=k<4 for k in t) for t,_ in terms)
        for x,answer in zip(chart,y):
            value = sum(c*prod(x[j] for j in t) for t,c in terms)
            assert (value==0)==answer
    else:
        rows = alt_rows(d)
        i = cert["rejected"]
        assert not y[i]
        terms = [(j,Fraction(c)) for j,c in cert["implied_by"]]
        assert all(y[j] for j,c in terms)
        den = lcm(*(c.denominator for j,c in terms))
        coefs = [(j,int(den*c)) for j,c in terms]
        for k,v in enumerate(rows[i]):
            assert sum(w*rows[j][k] for j,w in coefs)==den*v
    return cert['fits']


def evaluate():
    actual = {name:tuple(planted(z)[name]==0 for z in points) for name in planted(points[0])}
    assert actual['clean']==actual['outside']
    assert sum(not ok for ok in actual['single'])==1
    assert sum(not ok for ok in actual['double'])==2
    options = [None]+list(range(len(points)))
    policies = {}
    challenges = {}
    baseline = sum(costs)
    total = Counter()
    for name,truth in actual.items():
        desired = checked(truth)
        degrees = [checked(truth,d) for d in range(5)]
        assert degrees==sorted(degrees)
        events = []
        for error in options:
            y = invert(truth,error)
            if y not in policies:
                decision = models[2].pivotal(y,costs)
                observed,pivots = decision
                assert observed==checked(y)
                # Exhaust every latent table and check both the lower
                # bound and actual stopping rule, with separate certificates.
                worst = sum(costs[i] for i in pivots)
                seen = []
                for i in options:
                    latent = invert(y,i)
                    target = checked(latent)
                    if target!=observed:
                        seen.append(i)
                    answer,paid,changed = resolve(y,costs,decision,worst,latent.__getitem__)
                    assert answer==target and paid<=worst
                    assert changed==(i if i in pivots else None)
                    if i is None:
                        assert paid==worst
                    total['latent_checks']+=1
                assert set(seen)==set(pivots)
                if pivots:
                    undecided,_,next_index = resolve(y,costs,decision,worst-1,y.__getitem__)
                    assert undecided is None and next_index==pivots[-1]
                    total['shortfall_checks']+=1
                policies[y] = decision
            decision = policies[y]
            observed,pivots = decision
            answer,paid,changed = resolve(y,costs,decision,baseline,truth.__getitem__)
            assert answer==desired
            row = dict(error=error,observed_fits=observed,need=len(pivots),
                       worst=sum(costs[i] for i in pivots),paid=paid,discrepancy=changed)
            events.append(row)
            total['trials']+=1
            total['raw_wrong']+=int(observed!=desired)
            total['already_decided']+=int(not pivots)
            total['worst_sum']+=row['worst']
            total['paid_sum']+=paid
            total['lost_without_recheck']+=int(desired and not observed)
            total['missed_without_recheck']+=int(observed and not desired)
            total['changed_answer']+=int(changed is not None)
        challenges[name] = dict(compatible_degree_0_to_4=degrees,
            passes=sum(truth),on_clean=events[0],observed_errors=sum(e['observed_fits']!=desired for e in events),
            no_rechecks=sum(e['need']==0 for e in events),
            total_cost=sum(e['paid'] for e in events),
            worst_cost_histogram=dict(Counter(e['worst'] for e in events)))
    total['distinct_reports'] = len(policies)
    total['verified_certificates'] = checked.cache_info().currsize
    total['exhaustive_cost'] = total['trials']*baseline
    # These two true worlds give the same observations.
    y = actual['single']
    i = y.index(False)
    assert invert(actual['clean'],i)==y and checked(y)!=checked(actual['clean'])
    assert policies[y][1]==(i,)
    trusted = resolve(y,costs,policies[y],baseline,actual['clean'].__getitem__)
    echo = resolve(y,costs,policies[y],baseline,y.__getitem__)
    assert trusted[0] and not echo[0]
    # Two lie outside the fault budget. Test a double flip in both directions.
    double = actual['double']
    assert not checked(double)
    two_errors = []
    for report,truth in ((double,actual['clean']),(actual['clean'],double)):
        outcome,paid,stopped = resolve(report,costs,policies[report],baseline,truth.__getitem__)
        two_errors.append(dict(reported_passes=sum(report),true_passes=sum(truth),
                               actual=checked(truth),verdict=outcome,paid=paid,stopped=stopped))
    # Preserve a compact relation that directly checks the isolated rejection.
    failure = models[2].certificate(y)
    implication = [[points[j],w] for j,w in failure['implied_by']]
    return dict(summary=dict(total),baseline_cost=baseline,by_case=challenges,
                same_report=dict(point=points[i],implication=implication,
                                correct_recheck=trusted,correlated_echo=echo),
                beyond_error_budget=two_errors)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(evaluate(),sort_keys=True,indent=2))

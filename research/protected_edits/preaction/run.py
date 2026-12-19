"""RWSP-06. Exact integers for decisions. Prices in half units internally."""
import csv
import json
import sys
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path

import compare

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'forecast'))
import replay
from forecast import clip

S = 625
T = 10*S
BOX = 100*S
PRICE = {'C':1, 'F':2}
RADIUS = {'C':3*S,'F':S}
SUBSETS = ('','C','F','CF')


def check(ok,details):
    if not ok:
        raise AssertionError(details)


def scaled(x):
    check(int(x*S)==x*S,('units',x))
    return int(x*S)


def records():
    paths = product(replay.VALUES,replay.VALUES,replay.VALUES,replay.ANGLES)
    data = Counter()
    for b,a,v,(u,w) in paths:
        truth = replay.rotate(b,a,v,F(u,5),F(w,5))
        forecast = clip(truth[:5],0)
        check(forecast==(truth[5],truth[5]), 'prefix')
        p = scaled(forecast[0])
        for shift,c,f in product((0,-2,2,-6,6,-12,12,-20,20),(-3,0,3),(-1,0,1)):
            d = p+shift*S
            data[p,d,d+c*S,d+f*S] += 1
    check(sum(data.values())==10935,'design')
    return data


@cache
def live(c,f,lag):
    l,r = -BOX,BOX
    for channel,reading in [('C',c),('F',f)]:
        if reading is not None:
            l = max(l,reading-RADIUS[channel])
            r = min(r,reading+RADIUS[channel])
    interval = None if l>r else (max(-BOX,l-lag),min(BOX,r+lag))
    check(interval==compare.project(c,f,lag),('projection',c,f,lag))
    return interval


def classify(interval):
    if interval is None:
        return 'conflict'
    l,r = interval
    if -T<=l and r<=T:
        return 'safe'
    return 'unsafe' if l>T or r< -T else 'undecided'


def terminal(c,f,lag):
    state = classify(live(c,f,lag))
    check(state!='conflict','bad evidence')
    return 2 if state=='safe' else 8


def groups(rows,i):
    out = defaultdict(Counter)
    for key,n in rows.items():
        out[key[i]][key] += n
    return out


def plan(rows,lag,c=None,f=None):
    size = sum(rows.values())
    stop = terminal(c,f,lag)
    candidates = [(stop*size, 'A' if stop==2 else 'B', {})]
    for query,i,reading in [('C',1,c),('F',2,f)]:
        if reading is not None:
            continue
        children = {}
        paid = PRICE[query]*size
        for value,sub in groups(rows,i).items():
            cost,action,tree = plan(sub,lag,value if i==1 else c,value if i==2 else f)
            paid += cost
            children[value] = (action,tree)
        candidates.append((paid,query,children))
    return min(candidates,key=lambda choice:choice[0])


def follow(tree,c,f,lag):
    action,children = tree
    seen = {}
    while action in PRICE:
        value = c if action=='C' else f
        seen[action] = value
        action,children = children.get(value,('B',{}))
    if action=='A':
        check(terminal(seen.get('C'),seen.get('F'),lag)==2,'uncertified')
    return ''.join(seen),action


def subset_cost(rows,lag,key):
    fees = sum(PRICE[q] for q in key)
    return sum(n*(fees+terminal(c if 'C' in key else None,f if 'F' in key else None,lag))
               for (_,c,f),n in rows.items())


def optimize(data,lag,by_forecast):
    partitions = groups(data,0) if by_forecast else {None:data}
    prices = Counter()
    policies = {}
    for p,rows in partitions.items():
        cost,action,tree = plan(rows,lag)
        fixed = min(subset_cost(rows,lag,k) for k in SUBSETS)
        check((cost,fixed)==compare.savings(rows,lag),('cost',lag,p))
        check(cost<=fixed<=8*sum(rows.values()),'dominance')
        policies[p] = (action,tree)
        prices['sequential'] += cost
        prices['fixed'] += fixed
    return prices,policies


def controls():
    check(live(0,5*S,0) is None,'conflict')
    check(live(0,4*S,0)==(3*S,3*S),'touching')
    check(classify(live(7*S,None,0))=='safe','equality')
    check(classify(live(7*S+1,None,0))=='undecided','threshold')
    # p=9, d=12, C=9. No contradiction and an unsafe actual value.
    check(12*S<=live(9*S,None,0)[1] and 12*S>T,'quiet break')
    # p=0, d=5, C=5. Contradiction and a safe interval.
    l,r = live(5*S,None,0)
    check(l>0 and r<=T,'harmless break')
    # Two error vectors have the same sum, different safety decisions.
    check(6-6==0 and (6-(-6))*S>T,'common mode')
    check(terminal(0,0,0)==2 and 20*S>T and 20*S<=BOX,'unbounded lag')
    check(follow(('C',{}),0,0,0)==('C','B'),'unpriced reply')


def trial(raw,delay,out):
    lag = delay*S
    data = Counter()
    counts = Counter()
    table = {k:Counter({s:0 for s in ('safe','unsafe','undecided')})
             for k in ('contradicted','compatible')}
    for (p,d,c,f),n in raw.items():
        data[p,c,f] += 3*n
        coarse = live(c,None,lag)
        fine = live(None,f,lag)
        both = live(c,f,lag)
        check(max(coarse[0],fine[0])<=both[0]<=both[1]<=min(coarse[1],fine[1]),'nesting')
        contradiction = abs(p-c)>3*S
        table['contradicted' if contradiction else 'compatible'][classify(coarse)] += 3*n
        for x in (d-lag,d,d+lag):
            check(both[0]<=x<=both[1] and abs(x)<=BOX,'truth')
            if abs(p)<=T:
                counts['history_A'] += n
                counts['history_violations'] += n*(abs(x)>T)
                if not contradiction:
                    counts['unrefuted_A'] += n
                    counts['unrefuted_violations'] += n*(abs(x)>T)
                    counts['unrefuted_exposed'] += n*(classify(coarse)!='safe')
    size = sum(data.values())
    check(size==32805,'size')
    blind,common = optimize(data,lag,False)
    aware,policies = optimize(data,lag,True)
    check(aware['sequential']<=blind['sequential'],'information')
    paths = Counter()
    paid = Counter()
    for (p,c,f),n in sorted(data.items()):
        codes = []
        for label,tree in [('blind',common[None]),('aware',policies[p])]:
            queries,choice = follow(tree,c,f,lag)
            codes.append(queries+choice)
            if label=='aware':
                paths[codes[-1]] += n
            paid[label] += n*(sum(PRICE[q] for q in queries)+(2 if choice=='A' else 8))
        out.writerow([delay,p,c,f,n,*codes])
    check((paid['blind'],paid['aware'])==(blind['sequential'],aware['sequential']),'rollout')
    def mean(half):
        return str(F(half,2*size))
    costs = {key or 'B':mean(subset_cost(data,lag,key)) for key in SUBSETS}
    for k in ('sequential','fixed'):
        costs[k+'_blind'] = mean(blind[k])
        costs[k+'_aware'] = mean(aware[k])
    return dict(rows=size,shortcuts=counts,coarse=table,mean_cost=costs,aware_paths=paths)


if __name__=='__main__':
    controls()
    raw = records()
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['L','p625','C625','F625','multiplicity','blind','aware'])
    results = {k:trial(raw,k,out) for k in [0,2,6,10,11]}
    print(json.dumps(results,indent=2),file=sys.stderr)

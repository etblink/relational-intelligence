"""Replay frozen decision traces under alternative pricing weights."""
import csv
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import compare

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'forecast'))
import reference

SHIFTS = (-20,-12,-6,-2,0,2,6,12,20)
S = 625


def require(ok,case):
    if not ok:
        raise AssertionError(case)


def load():
    records = {}
    with open('decisions.csv', newline='') as src:
        for row in csv.DictReader(src):
            key = tuple(int(row[k]) for k in ('L','p625','C625','F625'))
            require(key not in records, key)
            records[key] = int(row['multiplicity']),row['blind'],row['aware']
    return records


def evaluate(records, delay, name, original):
    paths = product((-10,0,10),repeat=3)
    directions = ((-4,3),(-3,4),(0,5),(3,4),(4,3))
    paid = Counter()
    chosen = Counter()
    used = Counter()
    next_step = {}
    for (b,a,v),(i,j) in product(paths,directions):
        p = reference.sequence(b,a,v,F(i,5),F(j,5))[-1]*S
        require(p.denominator==1,'scale')
        p = int(p)
        for shift,ec,ef in product(SHIFTS,(-3,0,3),(-1,0,1)):
            d = p+shift*S
            c,f = d+ec*S,d+ef*S
            key = delay,p,c,f
            used[key] += 3
            trace = records[key][1 if name=='blind' else 2]
            seen = {}
            cost = 0
            for symbol in trace:
                state = (p if name=='aware' else None,tuple(seen.items()))
                require(next_step.setdefault(state,symbol)==symbol,'hidden input')
                if symbol in 'CF':
                    require(symbol not in seen,'repeat')
                    seen[symbol] = c if symbol=='C' else f
                    cost += 1 if symbol=='C' else 2
                else:
                    require(symbol in 'AB' and symbol==trace[-1],'order')
                    cost += 2 if symbol=='A' else 8
            live = compare.project(seen.get('C'),seen.get('F'),delay*S)
            require(live is not None,'conflict')
            require((max(map(abs,live))<=10*S)==(trace[-1]=='A'),'terminal')
            for h in (-delay,0,delay):
                require(trace[-1]=='B' or abs(d+h*S)<=10*S,'violation')
                paid[shift] += cost
                chosen[shift] += int(trace[-1]=='A')
    require(dict(used)=={k:r[0] for k,r in records.items() if k[0]==delay},'coverage')
    means = {s:F(paid[s],2*3645) for s in SHIFTS}
    avg = sum(means.values())/9
    require(avg==F(original['mean_cost']['sequential_'+name]),'mean')
    worst = max(means.values())
    require(avg<=4,'dominated')
    if avg==4:
        threshold = 'already tied'
    elif worst<4:
        threshold = 'never'
    else:
        share = (4-avg)/(worst-avg)
        require(0<share<=1 and (1-share)*avg+share*worst==4,'mix')
        threshold = str(share)
    return dict(mean=str(avg),by_shift={s:str(means[s]) for s in SHIFTS},
                cheap_by_shift=dict(chosen),worst=str(worst),
                worst_shifts=[s for s in SHIFTS if means[s]==worst],
                replace_fraction=threshold)


if __name__=='__main__':
    table = load()
    with open('summary.json') as f:
        results = json.load(f)
    report = {k:{name:evaluate(table,int(k),name,item) for name in ('blind','aware')}
              for k,item in results.items()}
    print(json.dumps(report,indent=2))

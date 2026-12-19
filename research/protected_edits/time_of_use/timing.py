"""Exact delay replay. Monetary amounts internally in half units."""
import csv
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

PREV = Path(__file__).resolve().parents[1]/'preaction'
sys.path.insert(0,str(PREV))
from run import S,T,BOX,check,records,groups,terminal,PRICE,live

DELAYS = (0,1,2,3,4,5,6,10,11)


def old_policy():
    with (PREV/'decisions.csv').open(newline='') as f:
        return {(int(r['p625']),int(r['C625']),int(r['F625'])):r['aware']
                for r in csv.DictReader(f) if r['L']=='0'}


def choose(rows,lag,seen=()):
    obs = dict(seen)
    elapsed = lag if len(seen)==2 else 0
    price = terminal(obs.get('C'),obs.get('F'),elapsed)
    mass = sum(rows.values())
    stop = 'A' if price==2 else 'B'
    options = [(price*mass,stop,{k:stop for k in rows})]
    for q,i in [('C',1),('F',2)]:
        if q in obs:
            continue
        cost = PRICE[q]*mass
        traces = {}
        for value,part in groups(rows,i).items():
            sub,_,actions = choose(part,lag,seen+((q,value),))
            cost += sub
            traces.update({k:q+v for k,v in actions.items()})
        options.append((cost,q,traces))
    ans = min(options,key=lambda x:x[0])
    check(price!=2 or ans[1]=='A','continued after success')
    return ans


def direct(rows,lag):
    # Independent pricing by savings in each first-reply class, including
    # cases where serial delay makes a previously valid purchase fail.
    base = 8*sum(rows.values())
    one = both = base
    for col,radius,fee in [(1,3*S,1),(2,S,2)]:
        buckets = {}
        for key,n in rows.items():
            _,c,f = key
            size,first,late = buckets.setdefault(key[col],[0,0,0])
            ok = abs(key[col])+radius<=T
            endpoint = max(-max(c-3*S,f-S),min(c+3*S,f+S))
            buckets[key[col]] = [size+n,first+n*ok,late+n*(endpoint+lag<=T)]
        one = min(one,base+sum(fee*m-6*a for m,a,b in buckets.values()))
        both = min(both,base+sum(fee*m-max(6*a,6*b-(3-fee)*m)
                                 for m,a,b in buckets.values()))
    return one,both


def controls():
    check(live(0,5*S,0) is None,'inconsistent')
    check(terminal(7*S,None,0)==2 and terminal(7*S,10*S,S)==8,'expiry')
    check(terminal(7*S,10*S,0)==2 and 11*S>T,'timing premise')
    # Intervals touch at 4+epsilon or 8+epsilon, producing the sharp limits.
    for boundary,c,f in [(6,7*S+1,3*S+1),(2,5*S+1,9*S+1)]:
        check(terminal(c,f,boundary*S-1)==2 and
              terminal(c,f,boundary*S)==8,'cutoff')


def evaluate(raw,weighted,old,delay):
    lag = delay*S
    total = sum(weighted.values())
    def mean(half):
        return str(F(half,2*total))
    single = adaptive = 0
    plans = {}
    for p,rows in groups(weighted,0).items():
        amount,_,policy = choose(rows,lag)
        baseline,optimum = direct(rows,lag)
        check(amount==optimum<=baseline<=8*sum(rows.values()),('price',p,delay))
        single += baseline
        adaptive += amount
        plans.update(policy)
    check(set(plans)==set(old),'complete traces')
    if not delay:
        check(plans==old,'RWSP-06 policy')
    n = Counter()
    paths = Counter()
    for (p,d,c,f),weight in raw.items():
        now = terminal(c,None,0)==2
        later = terminal(c,None,lag)==2
        fine = terminal(None,f,0)==2
        joint = terminal(c,f,lag)==2
        check(not later or joint,'same deadline')
        check(delay<6 or now or not joint,'C rescue bound')
        check(delay<2 or fine or not joint,'F rescue bound')
        count = 3*weight
        n['C_now'] += count*now
        n['C_later'] += count*later
        n['both_later'] += count*joint
        n['lost_if_wait'] += count*(now and not joint)
        n['rescued_if_wait'] += count*(joint and not now)
        n['rescued_vs_late_C'] += count*(joint and not later)
        key = p,c,f
        frozen = old[key]
        corrected = frozen[:-1]+('A' if joint else 'B') if len(frozen)==3 else frozen
        n['exposed'] += count*(corrected!=frozen)
        paths[plans[key]] += count
        for label,trace in [('frozen',frozen),('rechecked',corrected),('replanned',plans[key])]:
            cost = sum(PRICE[t] for t in trace[:-1])+(2 if trace[-1]=='A' else 8)
            n[label+'_paid'] += count*cost
            wait = lag if len(trace)==3 else 0
            interval = live(c if 'C' in trace else None,f if 'F' in trace else None,wait)
            if label!='frozen' and trace[-1]=='A':
                check(max(map(abs,interval))<=T,'continuous safety')
            for x in (d-wait,d,d+wait):
                check(interval[0]<=x<=interval[1] and abs(x)<=BOX,'truth')
                n[label+'_violations'] += weight*(trace[-1]=='A' and abs(x)>T)
    check(n['replanned_paid']==adaptive<=n['rechecked_paid'],'rollout')
    check(n['both_later']==n['C_now']-n['lost_if_wait']+n['rescued_if_wait'],'balance')
    check(n['rechecked_violations']==n['replanned_violations']==0,'violations')
    return dict(rows=total,**{k:v for k,v in n.items() if not k.endswith('_paid')},
                best_single=mean(single),rechecked=mean(n['rechecked_paid']),
                replanned=mean(adaptive),paths=paths)


if __name__=='__main__':
    controls()
    raw = records()
    old = old_policy()
    data = Counter()
    for (p,d,c,f),n in raw.items():
        data[p,c,f] += 3*n
    results = {t:evaluate(raw,data,old,t) for t in DELAYS}
    check(results[0]['replanned']=='24887/7290','old price')
    print(json.dumps(results,indent=2))

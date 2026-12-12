"""Standalone mathematical checks. No project import, suite or candidate."""
from itertools import product, combinations
from collections import deque
import sys

def check(ok):
    if not ok:
        raise AssertionError

def signature(rules, seeds):
    ranks = dict.fromkeys(seeds, 0)
    for k in range(1, 5):
        new = {v for u, v in rules if u <= ranks.keys()} - ranks.keys()
        ranks.update(dict.fromkeys(new, k))
    w = {i for i, (u, v) in enumerate(rules) if u <= ranks.keys()
         and ranks[v] == 1 + max((ranks[p] for p in u), default=0)}
    return ranks, w

def queue_signature(rules, seeds):
    ranks = dict.fromkeys(seeds, 0)
    q = deque(seeds)
    todo = list(map(lambda e: len(e[0]), rules))
    witnesses = set()
    def offer(i, k):
        v = rules[i][1]
        if v not in ranks:
            ranks[v] = k
            q.append(v)
        if ranks[v] == k:
            witnesses.add(i)
    for i, n in enumerate(todo):
        if not n:
            offer(i, 1)
    while q:
        p = q.popleft()
        for i, (u, _) in enumerate(rules):
            if p in u:
                todo[i] -= 1
                if not todo[i]:
                    offer(i, ranks[p]+1)
    return ranks, witnesses

def edges():
    base = [({'x'}, 'z'), ({'y'}, 'u'), ({'u'}, 'z')]
    check(signature(base, 'xy') == signature(base[:2], 'xy'))
    check('z' in signature(base, 'y')[0] and 'z' not in signature(base[:2], 'y')[0])
    print('A02', sorted(signature(base, 'xy')[0].items()), sorted(signature(base,'xy')[1]),
          sorted(signature(base, 'y')[0]), sorted(signature(base[:2], 'y')[0]))
    universe = base + [(set(), 'x'), ({'x'}, 'z'), ({'x','y'}, 'u'),
                       ({'z'}, 'y'), ({'u','z'}, 'x'), ({'z'}, 'z')]
    total = 0
    for mask in product([0,1],repeat=len(universe)):
        rules = [e for e,bit in zip(universe,mask) if bit]
        for order in (rules, rules[::-1]):
            for s in ('','x','y','xy','yx'):
                check(queue_signature(order,s) == signature(order,s))
                total += 1
    print('B02 scheduled comparisons including repeats',total)

def inquiries():
    worlds = list(product([0,1],repeat=3))
    dot = lambda w,v: sum(a*b for a,b in zip(w,v))%2
    odd = [w for w in worlds if sum(w)%2]
    rows = {tuple(m^a^k^b^e for m,a in product([0,1],repeat=2)) for k,b,e in odd}
    check(rows == {(1,0,0,1)} and len(odd)==4)
    print('RSR29',odd,sorted(rows))
    def identified(qs,t):
        return all(any(dot(u,q)!=dot(v,q) for q in qs) or dot(u,t)==dot(v,t)
                   for u,v in combinations(odd,2))
    def span(qs):
        return {tuple(dot(x,col) for col in zip(*qs)) for x in product([0,1],repeat=len(qs))}
    count=0
    for mask in product([0,1],repeat=7):
        qs = [w for w,b in zip(worlds[1:],mask) if b]
        sub = span(qs+[(1,1,1)])
        for t in worlds:
            check(identified(qs,t)==(t in sub))
            count+=1
    print('C03 parity tests',count)
    # Distinct primitive probes, one possible unknown wrong response in total.
    for r in range(8):
        good=[qs for qs in combinations(worlds[1:],r)
              if min(sum(dot(u,q)!=dot(v,q) for q in qs)
                     for u,v in combinations(odd,2))>=3]
        if good:
            print('C03 first feasible one-error menu size',r,'count',len(good))
            check(r==5)
            break
    else:
        raise AssertionError

if __name__ == '__main__':
    print(sys.version.split()[0])
    edges()
    inquiries()

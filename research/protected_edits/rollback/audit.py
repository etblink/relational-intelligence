"""Check the transcripts alone. Does each decision follow from its stored bits?"""
import csv
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations,product
import json

def require(ok,reason):
    if not ok:
        raise AssertionError(reason)


def vector(s):
    return tuple(map(F,s.split()))


def main():
    values = list(product((-1,0,1),repeat=3))
    directions = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),
                  (1,0,-1),(0,1,1),(0,1,-1)]
    rows = []
    for name in ('forward','reverse'):
        with open(name+'.csv',newline='') as source:
            chunk = list(csv.DictReader(source))
        require(all((int(r['r'])<int(r['s']))==(name=='forward') for r in chunk),'split')
        rows.extend(chunk)
    keys = {(int(r['r']),int(r['s']),int(r['b']),vector(r['original'])) for r in rows}
    require(len(keys)==len(rows)==5832 and all((i,j,b,w) in keys for i,j,b,w in
            product(range(9),range(9),(-1,0,1),values) if i!=j),'domain')
    public = defaultdict(set)
    live,first = set(),set()
    for row in rows:
        r,s = (directions[int(row[key])] for key in ('r','s'))
        b = int(row['b'])
        current,prior,target,w = (vector(row[key]) for key in
                                    ('current','first','withdraw_first','original'))
        def dot(x,y):
            return sum(a*t for a,t in zip(x,y))
        for x,t,g in [(prior,r,0),(target,s,b)]:
            require(dot(x,t)==g,'obligation')
            # A displacement parallel to the normal is the nearest point.
            require(all((w[i]-x[i])*t[j]==(w[j]-x[j])*t[i]
                        for i,j in combinations(range(3),2)),'closest')
        axis = tuple(r[i]*s[j]-r[j]*s[i] for i,j in ((1,2),(2,0),(0,1)))
        require(dot(current,s)==b and dot(current,r)==0 and
                dot(axis,current)==dot(axis,w),'joint optimum')
        key = (r,s,b,current)
        public[key].add((prior,target))
        live.add(current)
        first.add(prior)
    distribution = Counter(len(x) for x in public.values())
    stats = dict(rows=len(rows),live_rows=len(live),first_rows=len(first),
                 public_states=len(public),joint_sizes=dict(sorted(distribution.items())))
    for method,bits in [('none',0),('latest',3),('packed',3),('selective',3),('either',4)]:
        groups = defaultdict(list)
        for row in rows:
            msg,a,b = row[method].split('|')
            require(0<=int(msg)<2**bits,'capacity')
            groups[row['r'],row['s'],row['b'],row['current'],msg].append(
                    (a,b,row['withdraw_first'],row['first']))
        counts = [0,0]
        for group in groups.values():
            for i in (0,1):
                answers = {g[2+i] for g in group}
                expected = answers.pop() if len(answers)==1 else '?'
                require(all(g[i]==expected for g in group),'insufficient or false claim')
                counts[i] += len(group)*(expected!='?')
        stats[method] = counts
    require(stats['packed'][0]==len(rows)-2*distribution[9],'best under latest constraint')
    print(json.dumps(stats,indent=2))


if __name__=='__main__':
    main()

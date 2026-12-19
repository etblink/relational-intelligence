"""Recheck every noisy verdict, including those from the initial rule."""
import csv
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

from audit import S, T, primal
from boundary import certify
from forecast import cheap, clip
import replay


def records(name):
    with open(name,newline='') as f:
        rows = list(csv.DictReader(f))
    index = {(int(r['path']),int(r['mask'])):r for r in rows}
    replay.check(len(index)==len(rows),name)
    return index


def main():
    second, boundary = records('second.csv'), records('boundary.csv')
    paths = product(replay.VALUES,replay.VALUES,replay.VALUES,replay.ANGLES)
    counts = Counter()
    for i,(b,a,v,(x,z)) in enumerate(paths):
        truth = replay.reference.sequence(b,a,v,F(x,5),F(z,5))
        for mask in range(32):
            key = i,mask
            readings = tuple(u+(1 if mask & (1<<j) else -1) for j,u in enumerate(truth[:5]))
            if cheap(clip(readings,1)):
                verdict = 'cheap'
            else:
                row = second.pop(key)
                verdict = row['decision']
                if verdict=='open':
                    verdict = boundary.pop(key)['certificate']
            y = tuple(int(S*u) for u in readings)
            replay.check(all(u*S==v for u,v in zip(readings,y)), 'integer scale')
            if verdict=='counterexample':
                q = F(row['q_or_an_unresolved_interval'])
                replay.check(-1<q<3,('angle',key))
                bounds = primal(y,q)
                replay.check(bounds and (bounds[0]<-T or bounds[1]>T),('counterexample',key))
            else:
                replay.check(verdict=='cheap' and certify(y),('coverage',key))
                replay.check(abs(truth[5])<=10,('holdout',key))
            counts[verdict]+=1
            counts['hindsight_cheap_'+verdict]+=abs(truth[5])<=10
    replay.check(not second and not boundary,'unused rows')
    print(json.dumps(counts,indent=2))


if __name__=='__main__':
    main()

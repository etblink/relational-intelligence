"""Post-plan certificate search over all rotation angles. Units are 1/625000."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
import csv
import json
import sys

import replay
from forecast import clip, cheap

S = 625
T = 10*S
KNOTS = tuple(map(F, ('-1','-3/5','-1/5','0','1','11/5','13/5','3')))


def cross(u,v):
    a,b,c = u
    x,y,z = v
    return b*z-c*y,c*x-a*z,a*y-b*x


def dot(u,v):
    return u[0]*v[0]+u[1]*v[1]+u[2]*v[2]


@cache
def columns(q):
    p,d = q.numerator,q.denominator
    return ((-d,0,0),(p,-d,0),(-p,p,-d),(d,-p,p),(0,d,-p))


@cache
def normals(q):
    axes = set()
    cols = columns(q)
    if not (__name__ == "__main__" and "--initial" in sys.argv):
        cols += ((0,0,1),)
    for u,v in combinations(cols,2):
        n = cross(u,v)
        if any(n):
            axes.add(n)
            axes.add(tuple(-x for x in n))
    return sorted(axes)


@cache
def support(q,n):
    return S*sum(abs(dot(n,col)) for col in columns(q))


def residual(y,q):
    p,d = q.numerator,q.denominator
    a,b,c,f,g = y
    return (d*(f-a)-p*(c-b), d*(g-b)-p*(f-c), -d*c-p*(g-f))


def fixed(y,q):
    """Exact for interior q. The endpoints give a relaxed recurrence."""
    r = residual(y,q)
    lo,hi = -100*S,100*S
    for n in normals(q):
        room = support(q,n)-dot(n,r)
        coeff = n[2]*q.denominator
        if coeff>0:
            hi = min(hi,F(room,coeff))
        elif coeff<0:
            lo = max(lo,F(room,coeff))
        elif room<0:
            return None
        if lo>hi:
            return None
    return lo,hi


def interval_proof(y,a,b,m):
    # A constant normal works throughout [a,b] if the support inequality
    # excludes that tail at both endpoints, by concavity of the margin.
    ra,rb = residual(y,a),residual(y,b)
    up = down = False
    for n in normals(m):
        def margin(q,r):
            return dot(n,r)+abs(n[2])*q.denominator*T-support(q,n)
        x = min(margin(a,ra),margin(b,rb))
        if n[2] == 0 and x>0:
            return True
        if x>=0:
            up |= n[2]>0
            down |= n[2]<0
        if up and down:
            return True
    return False


def decide(y):
    def unsafe(q):
        pair = fixed(y,q)
        return pair is not None and (pair[0]<-T or pair[1]>T)

    def split(a,b,depth):
        m = (a+b)/2
        if interval_proof(y,a,b,m):
            return 'cheap',None
        if unsafe(m):
            return 'counterexample',m
        if not depth:
            return 'open',(a,b)
        left = split(a,m,depth-1)
        if left[0]=='counterexample':
            return left
        right = split(m,b,depth-1)
        return right if right[0]!='cheap' else left

    for q in KNOTS[1:-1]:
        if unsafe(q):
            return 'counterexample',q
    result = 'cheap',None
    for l,r in zip(KNOTS,KNOTS[1:]):
        part = split(l,r,10)
        if part[0]=='counterexample':
            return part
        if part[0]=='open':
            result = part
    return result


def primal(y,q):
    # Enumerate vertices in the three initial true values at fixed q.
    rows = [(1,0,0),(0,1,0),(0,0,1)]
    for j in range(3):
        rows.append(tuple(a+q*(c-b) for a,b,c in zip(*rows[-3:])))
    values = []
    for i,j,k in combinations(range(5),3):
        a,b,c = rows[i],rows[j],rows[k]
        det = dot(a,cross(b,c))
        if not det:
            continue
        adj = tuple(zip(cross(b,c),cross(c,a),cross(a,b)))
        for signs in product((-S,S),repeat=3):
            xyz = tuple(y[u]+s for u,s in zip((i,j,k),signs))
            w = tuple(F(dot(row,xyz),det) for row in adj)
            if all(abs(dot(w,r)-obs)<=S for obs,r in zip(y,rows)):
                values.append(dot(w,rows[-1]))
    if values and min(values)<=100*S and max(values)>=-100*S:
        return max(min(values),-100*S), min(max(values),100*S)
    return None


def main():
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['path','mask','decision','q_or_an_unresolved_interval'])
    paths = product(replay.VALUES,replay.VALUES,replay.VALUES,replay.ANGLES)
    totals = Counter()
    for i,(b,a,v,(x,z)) in enumerate(paths):
        truth = replay.rotate(b,a,v,F(x,5),F(z,5))
        for mask in range(32):
            readings = tuple(u+(1 if mask & (1<<j) else -1) for j,u in enumerate(truth[:5]))
            if cheap(clip(readings,1)):
                continue
            y = tuple(int(w*S) for w in readings)
            replay.check(all(w*S==v for w,v in zip(readings,y)),'scale')
            kind,item = decide(y)
            replay.check(decide(tuple(-v for v in y))[0]==kind,'symmetry')
            if i%11==0 and mask in (0,11,31):
                for q in KNOTS[1:-1]:
                    replay.check(primal(y,q)==fixed(y,q),('primal',y,q))
                    totals['vertex_checks']+=1
            if kind=='cheap':
                replay.check(abs(truth[5])<=10,'false positive')
            totals[kind]+=1
            if abs(truth[5])<=10:
                totals['missed_'+kind]+=1
            field = ' '.join(map(str,item)) if kind=='open' else item
            writer.writerow([i,mask,kind,field])
    replay.check(sum(totals[k] for k in ('cheap','counterexample','open'))==3324,'records')
    print(json.dumps(totals,indent=2),file=sys.stderr)


if __name__=='__main__':
    main()

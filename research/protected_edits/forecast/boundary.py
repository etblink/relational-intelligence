"""Post-audit exact certificates for intervals left undecided by constant normals."""
import csv
from itertools import combinations, product
from fractions import Fraction as F
from audit import columns, cross, dot, residual, fixed, S, T, KNOTS
import replay


def excludes(y, a, b):
    # A varying normal is the signed cross product of two affine columns.
    # Form cubic Bernstein coefficients up to a common positive scale
    # per index by summing all choices of 0,1,2,3 right endpoints.
    data = []
    for q in (a,b):
        d = q.denominator
        data.append((columns(q)+((0,0,d),),residual(y,q)))
    blocked = set()
    for i,j in combinations(range(6),2):
        sums = [[0]*7 for _ in range(4)]
        for l,m,r in product((0,1),repeat=3):
            n = cross(data[l][0][i],data[m][0][j])
            terms = data[r][0]+(data[r][1],)
            for k,t in enumerate(terms):
                sums[l+m+r][k] += dot(n,t)
        for sign in (-1,1):
            z = [sign*row[5] for row in sums]
            margin = [sign*row[6]+T*abs(row[5])-S*sum(map(abs,row[:5]))
                      for row in sums]
            if min(margin)<0:
                continue
            if min(z)==max(z)==0 and max(margin)>0:
                return True
            if min(z)>=0 and max(z)>0:
                blocked.add(1)
            if max(z)<=0 and min(z)<0:
                blocked.add(-1)
            if len(blocked)==2:
                return True
    return False


def certify(y):
    # Include rational transitions of the individual recurrence tests.
    cuts = set(KNOTS)
    for j in range(2):
        for direction,part in product((-1,1),repeat=2):
            den = y[j+2]-y[j+1]+direction*part*2*S
            if den:
                q = F(y[j+3]-y[j]-direction*2*S,den)
                if -1<q<3:
                    cuts.add(q)
    knots = sorted(cuts)
    def point(q):
        pair = fixed(y,q)
        return pair is None or (-T<=pair[0]<=pair[1]<=T)

    def segment(a,b,depth):
        if excludes(y,a,b):
            return True
        if not depth:
            return False
        m=(a+b)/2
        return point(m) and segment(a,m,depth-1) and segment(m,b,depth-1)

    return (all(point(q) for q in knots) and
            all(segment(a,b,10) for a,b in zip(knots,knots[1:])))


def main():
    paths=list(product(replay.VALUES,replay.VALUES,replay.VALUES,replay.ANGLES))
    print('path,mask,certificate')
    with open('second.csv',newline='') as inp:
        for row in csv.DictReader(inp):
            if row['decision']!='open':
                continue
            i,mask=int(row['path']),int(row['mask'])
            b,a,v,(x,z)=paths[i]
            y=replay.rotate(b,a,v,F(x,5),F(z,5))
            obs=tuple(int(S*(w+(1 if mask & (1<<j) else -1))) for j,w in enumerate(y[:5]))
            print(i,mask,'cheap' if certify(obs) else 'open',sep=',')


if __name__=='__main__':
    main()

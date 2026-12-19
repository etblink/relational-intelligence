"""Exact evidence planner for a candidate plane and a polynomial veto."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod

from sympy import Matrix


class Plane:
    def __init__(self, normals, anchor, degree):
        self.origin = tuple(anchor)
        self.normals = normals
        r, pivots = Matrix(normals).rref()
        self.free = tuple(i for i in range(len(anchor)) if i not in pivots)
        self.pivots = pivots
        self.r = r
        self.basis = [indices for k in range(degree+1)
                      for indices in combinations_with_replacement(self.free,k)]
        self.degree = degree

    def lift(self, coords):
        z = [0]*len(self.origin)
        for j,v in zip(self.free,coords,strict=True):
            z[j] = v
        for i,pivot in enumerate(self.pivots):
            z[pivot] = -sum(Q(self.r[i,j])*z[j] for j in self.free)
        return tuple(z)

    def features(self, z):
        assert all(sum(a*b for a,b in zip(row,z,strict=True))==0 for row in self.normals)
        return [prod(z[i] for i in term) for term in self.basis]

    def point(self, z):
        return tuple(a+b for a,b in zip(self.origin,z,strict=True))

    def menu(self, radius):
        candidates = []
        for x in product(range(-radius,radius+1),repeat=len(self.free)):
            z = self.lift(x)
            if any(Q(v).denominator != 1 for v in z):
                continue
            z = tuple(map(int,z))
            size = sum(map(abs,z))
            if size<=2*radius and sum(z)==0:
                candidates.append((max(1,size//2),z))
        return sorted(candidates)

    def witness(self, system):
        coeff = system.defect()
        def value(z):
            return sum(c*v for c,v in zip(coeff,self.features(z),strict=True))
        # The coordinate grid suffices for any nonzero polynomial of this degree.
        for coords in product(range(self.degree+1),repeat=len(self.free)):
            z = self.lift(coords)
            if value(z):
                return dict(polynomial=[[list(term),str(c)] for term,c in zip(self.basis,coeff) if c],
                            displacement=list(map(str,z)), value=str(value(z)))
        raise AssertionError("No separating point")


class Equations:
    def __init__(self, n):
        self.n = n
        self.rows = {}

    def reduce(self, row):
        x = list(map(Q,row))
        for k in sorted(self.rows):
            if x[k]:
                x = [v-x[k]*w for v,w in zip(x,self.rows[k],strict=True)]
        return x

    def add(self, row):
        x = self.reduce(row)
        k = next(i for i,v in enumerate(x) if v)
        self.rows[k] = [v/x[k] for v in x]

    def defect(self):
        c = [Q(0)]*self.n
        c[next(i for i in range(self.n) if i not in self.rows)] = Q(1)
        for k in sorted(self.rows,reverse=True):
            c[k] = -sum(v*w for v,w in zip(self.rows[k],c,strict=True))
        return c


def verify(plane, trusted, menu, budget, ask):
    """trusted contains approved displacements. Only fresh calls incur cost."""
    system = Equations(len(plane.basis))
    trace = []
    cost = 0
    for z in trusted:
        row = plane.features(z)
        if any(system.reduce(row)):
            system.add(row)
    initial = len(system.rows)

    def report(status):
        record = dict(status=status, cost=cost, initial_rank=initial,
                      final_rank=len(system.rows), dimension=system.n, trace=trace)
        if status == "unresolved":
            record["alternative"] = plane.witness(system)
        return record

    for price,z in sorted(menu):
        if len(system.rows)==system.n or cost+price>budget:
            break
        row = plane.features(z)
        if not any(system.reduce(row)):
            continue
        reply = ask(plane.point(z))
        if type(reply) is not bool:
            raise ValueError("Expected a reliable Boolean answer")
        trace.append(dict(delta=list(z),price=price,approved=reply))
        cost += price
        if not reply:
            return report("refuted")
        system.add(row)
    return report("certified" if len(system.rows)==system.n else "unresolved")

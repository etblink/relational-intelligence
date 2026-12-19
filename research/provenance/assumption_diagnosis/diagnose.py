"""Exact compatibility and targeted rechecks for a finite pass/fail table."""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd, prod
from sympy import Matrix


def eliminate(a, b, i):
    """Combine two polynomials to give value zero at i, keeping integers."""
    if not a[i]:
        return a
    row = tuple(b[i]*x-a[i]*y for x,y in zip(a,b))
    scale = gcd(*row)
    return tuple(x//scale for x in row) if scale>1 else row


class Family:
    def __init__(self, points, degree):
        # Each column carries its values and its monomial coefficients.
        self.n = len(points)
        self.terms = [t for k in range(degree+1)
                      for t in combinations_with_replacement(range(len(points[0])),k)]
        self.rows = [tuple(prod(p[j] for j in term) for term in self.terms)
                     for p in points]
        self.columns = tuple(tuple(col)+tuple(int(j==k) for k in range(len(self.terms)))
                             for j,col in enumerate(zip(*self.rows)))

    @lru_cache(maxsize=2048)
    def restrict(self, selected):
        if not selected:
            return self.columns
        previous = self.restrict(selected[:-1])
        i = selected[-1]
        pivot = next(v for v in previous if v[i])
        return tuple(eliminate(v,pivot,i) for v in previous if v is not pivot)

    @lru_cache(maxsize=2048)
    def relations(self, selected):
        # Express all rows in a coordinate projection injective on this span.
        basis = Matrix([self.rows[i] for i in selected])
        pivots = basis.rref()[1]
        return Matrix(self.rows)[:,pivots]*basis[:,pivots].inv()

    @lru_cache(maxsize=65536)
    def certificate(self, answers):
        if len(answers)!=self.n or any(type(v) is not bool for v in answers):
            raise ValueError("One Boolean per point required")
        selected = ()
        columns = self.columns
        for i,ok in enumerate(answers):
            if ok and any(v[i] for v in columns):
                selected += (i,)
                columns = self.restrict(selected)
                if not columns:
                    break
        negatives = [i for i,ok in enumerate(answers) if not ok]
        for i in negatives:
            if not any(v[i] for v in columns):
                weights = self.relations(selected)[i,:]
                return dict(fits=False, rejected=i,
                            implied_by=[[j,str(w)] for j,w in zip(selected,weights) if w])
        if not negatives:
            return dict(fits=True, coefficients=[])
        # At each negative, the combination sum t^j column_j is a nonzero
        # polynomial in t. Search one integer beyond the combined root bound.
        for t in range(1,len(negatives)*(len(columns)-1)+2):
            factors = [t**j for j in range(len(columns))]
            def value(i):
                return sum(c*v[i] for c,v in zip(factors,columns))
            if all(value(i) for i in negatives):
                terms = [[list(term),value(self.n+j)] for j,term in enumerate(self.terms)
                         if value(self.n+j)]
                return dict(fits=True, coefficients=terms)
        raise AssertionError("No avoiding combination found")

    def pivotal(self, answers, costs):
        original = self.certificate(answers)["fits"]
        positions = []
        for i in range(self.n):
            changed = answers[:i]+(not answers[i],)+answers[i+1:]
            if self.certificate(changed)["fits"]!=original:
                positions.append(i)
        return original, tuple(sorted(positions,key=lambda i:(costs[i],i)))


def resolve(answers, costs, decision, budget, ask):
    """At most one report may disagree with the reliable source."""
    observed, pending = decision
    spent = 0
    for i in pending:
        if spent+costs[i]>budget:
            return None,spent,i
        reply = ask(i)
        if type(reply) is not bool:
            raise ValueError("Expected a reliable Boolean reply")
        spent += costs[i]
        if reply!=answers[i]:
            return not observed,spent,i
    return observed,spent,None

#!/usr/bin/env python3
"""Exact dependency-free 20-variable D5 support-energy frame verifier.

No floating point or random testing. Each identity is checked coefficient by
coefficient as a sparse rational polynomial in independent a_{ij}^{+/-}.
"""
from fractions import Fraction as F
from itertools import combinations


class P:
    """Sparse rational multivariate polynomial."""

    def __init__(self, terms=0):
        if isinstance(terms, P):
            self.terms = terms.terms.copy()
        elif isinstance(terms, dict):
            self.terms = {k: F(v) for k, v in terms.items() if v}
        else:
            self.terms = {(): F(terms)} if terms else {}

    @classmethod
    def var(cls, i):
        return cls({(i,): 1})

    def __add__(self, rhs):
        result = self.terms.copy()
        for k, v in P(rhs).terms.items():
            result[k] = result.get(k, F(0)) + v
            if not result[k]:
                del result[k]
        return P(result)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.terms.items()})

    def __sub__(self, rhs):
        return self + -P(rhs)

    def __rsub__(self, lhs):
        return P(lhs) - self

    def __mul__(self, rhs):
        result = {}
        for ka, a in self.terms.items():
            for kb, b in P(rhs).terms.items():
                k = tuple(sorted(ka + kb))
                result[k] = result.get(k, F(0)) + a*b
                if not result[k]:
                    del result[k]
        return P(result)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (F(1) / F(scalar))

    def __eq__(self, rhs):
        return self.terms == P(rhs).terms


def sq(x):
    return x*x


def main():
    supports = list(combinations(range(5), 2))
    assert len(supports) == 10
    # sign 0 is '+', sign 1 is '-'.
    a = {(i,j,s): P.var(2*k+s)
         for k,(i,j) in enumerate(supports) for s in (0,1)}
    p = {(i,j): a[i,j,0]+a[i,j,1] for i,j in supports}
    h = {(i,j): a[i,j,0]-a[i,j,1] for i,j in supports}
    A = sum(p.values(), P())
    U = sum((sq(x) for x in a.values()), P())
    d = [sum((p[i,j] for i,j in supports if r in (i,j)), P())
         for r in range(5)]
    assert sum(d, P()) == 2*A

    # Construct the complete D5 frame operator from its twenty projectors.
    Z = [[P() for _ in range(5)] for _ in range(5)]
    for i,j in supports:
        for s in (0,1):
            w = P(1)-a[i,j,s]
            sign = 1 if s == 0 else -1
            Z[i][i] += w/2
            Z[j][j] += w/2
            Z[i][j] += sign*w/2
            Z[j][i] += sign*w/2
    for i in range(5):
        assert Z[i][i] == P(4)-d[i]/2
        for j in range(i+1,5):
            assert Z[i][j] == -h[i,j]/2
    assert sum((Z[i][i] for i in range(5)), P()) == P(20)-A

    variance_direct = sum(
        (sq(Z[i][j]-(P(4)-A/5 if i == j else P()))
         for i in range(5) for j in range(5)), P())
    variance_support = (sum((sq(t-2*A/5) for t in d), P())/4
                        + sum((sq(t) for t in h.values()), P())/2)
    assert variance_direct == variance_support

    adjacent = [(e,f) for e,f in combinations(supports,2)
                if set(e)&set(f)]
    assert len(adjacent) == 30
    J = sum((p[e]*p[f] for e,f in adjacent), P())
    assert variance_direct == U - sq(A)/5 + J/2

    # Calculate all 190 squared correlations, without assuming their values.
    def numer(support, s):
        i,j = support
        v = [0]*5
        v[i] = 1
        v[j] = 1 if s == 0 else -1
        return v

    lines = [(i,j,s) for i,j in supports for s in (0,1)]
    assert len(lines) == 20
    Q = P()
    for q,r in combinations(lines,2):
        dot = sum(x*y for x,y in
                  zip(numer(q[:2],q[2]),numer(r[:2],r[2])))
        # Unit D5 roots have numerator norm sqrt(2).
        if dot:
            Q += F(dot*dot,4)*(P(1)-a[q])*(P(1)-a[r])
    assert Q == P(30)-3*A+J/4
    assert Q == P(30)-3*A+sq(A)/10-U/2+variance_support/2

    print("PASS: projector entries, energy SOS, weighted Q and trace identities")
    print("All twenty variables; exact Fraction coefficient comparisons.")


if __name__ == "__main__":
    main()

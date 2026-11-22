"""Exact audit of the alternative-F3 double-contact sign SOS, 2026-11-21.

SymPy is used for algebraic sqrt(2) simplification; the graph incidence and
all rational conditions are checked combinatorially. This does not prove
the upstream Type-E harmonic energy certificate or eliminate Type E.
"""
from itertools import combinations
from sympy import symbols, sqrt, simplify, Rational, Matrix

edges = {frozenset(map(int, e)) for e in (
    "02", "04", "05", "14", "17", "23", "27", "36", "56", "57")}
P1 = [(0,2), (1,4), (3,6), (5,7)]
P2 = [(0,5), (1,4), (2,7), (3,6)]
for matching in (P1, P2):
    paircounts = {}
    for i,j in combinations(range(4),2):
        paircounts[(i,j)] = sum(frozenset((x,y)) in edges
                                for x in matching[i] for y in matching[j])
    assert sorted(paircounts.values()) == [0,1,1,1,1,2]
    zero = next(k for k,v in paircounts.items() if v==0)
    double = next(k for k,v in paircounts.items() if v==2)
    assert set(zero).isdisjoint(double)
    singles = [k for k,v in paircounts.items() if v==1]
    assert len(singles)==4
# Algebraic equality holds coordinate-by-coordinate in every Euclidean space.
p,q,a,b = symbols("p q a b", real=True)
m = [p+a,p-a,q+b,q-b]
A = sum(x*x for x in m)
E = [(0,2),(0,3),(1,2),(1,3),(2,3)]
B = sum(m[i]*m[j] for i,j in E)
B34 = m[2]*m[3]
sos = sqrt(2)*(p+sqrt(2)*q)**2 + sqrt(2)*a*a + (sqrt(2)-1)*(-B34)
assert simplify(A/sqrt(2) + B - sos)==0
assert simplify(A-2*(p*p+a*a+q*q+b*b))==0
assert simplify(B-(4*p*q+q*q-b*b))==0
# Unrestricted K4-minus-edge gamma is strictly larger than 1/sqrt(2).
gamma=(sqrt(17)-1)/4
assert (gamma-1/sqrt(2)).evalf()>0
# Rational conditional comparison (requires the upstream A<567/1000).
assert Rational(567,1000)*Rational(5,7) == Rational(81,200)
assert Rational(81,200) < Rational(441401,1000000)
print("PASS: matching incidence; missing/double disjoint; exact 4-cross SOS; rational conditional improvement")

# Alternative F3: all-support raw defect cap (2026-12-04)

**EXACT certificate, conditional Type-E application.** This covers all 16 subsets of the four singleton pairings, with the double pairing optionally active. It is not a Type-E exclusion. It bounds raw positive projected-correlation excess, not the larger defect-plus-leakage quantity of the November 21 SOS.

Use the alternative-matching labels from the November 21 note: 12 is safe, 34 is double-deep, and 13,14,23,24 are singleton. Put a_i=||m_i||² in [0,1/4], C=sum a_i, B_ij=m_i.m_j, and d_ij=(|z_i.z_j|-1/2)_+. Write S for the active singleton subset. The double-deep incidence gives B_34<0.

## Endpoint inequalities

Orient z_j so w=z_i.z_j>1/2 whenever d>0. Put x=B_ij, y=m_i.z_j, z=z_i.m_j. The two upper endpoint inequalities give x+d+|y+z|<=0, so d<=-x<=sqrt(a_i a_j). In a singleton pairing at least one of the two opposite-sign endpoint contacts is safe, hence |y-z|>=d-x. Cauchy on m_i+m_j and z_i-z_j gives

(d-x)^2 <= (a_i+a_j+2x)(1-a_i-a_j-2d).

Since x<=-d and both squared norms are nonnegative, with s=a_i+a_j this implies 4d²<=(s-2d)(1-s-2d), or 2d<=s(1-s)<=1/4. Thus each singleton d<=1/8; the double d<=1/4 follows from midpoint Cauchy. No assumption about which endpoint is deep is needed.

Retain the isolated-center harmonic and F3 mass certificates of October 28. Their Eq. (4) gives sum D(a_i)<=K=169/3-2595/512=78743/1536, with D(a)=196a-644a²+896a³-448a⁴ increasing and concave on [0,1/4]. Capped-simplex concavity yields, for C>1/2, sum D(a_i)>=42+D(C-1/2). Since D(143/2500)>K-42, we have C<1393/2500=0.5572.

## Complete support split

Let E=S union {34}. Even if the double block is inactive, d_34=0<-B_34, so D_raw=sum d_ij <= -sum_E B_ij. For symmetric adjacency A_E, any gamma with 2 gamma I+A_E PSD gives D_raw<=gamma C, by applying the matrix quadratic form to each midpoint coordinate.

Up to interchange of 1,2 and 3,4, the singleton supports are: empty, one edge, two sharing their vertex in {1,2}, two sharing their vertex in {3,4}, two disjoint, three, and four. For the empty, one, and two sharing a vertex in {1,2}, E is respectively one edge, a two-edge path, and a triangle. The coefficients are 1/2, 1/sqrt(2), 1/2. Three singleton edges give the paw graph; 2*(741/1000) I+A_E is positive definite by Sylvester's criterion, with leading minors 741/500, 549081/250000, 36369021/125000000, 158944561/62500000000 for edge order 13,14,23,34. Thus D_raw< (741/1000)*(1393/2500)<413/1000. With four singleton edges, the November 21 sign-sensitive SOS gives D_raw<C/sqrt(2)<413/1000 (the original SOS includes leakage, hence also bounds raw defect).

The two remaining cases are a three-edge star (13,23,34) and a four-vertex path (13,24,34). For each, directly upper-bound the raw defect by
sum_{ij in S} min(1/8,sqrt(a_i a_j)) + sqrt(a_3 a_4).
The following exhaustive integer box certificate proves this expression <=413/1000 over sum D(a_i)<=K, a_i in [0,1/4]. On a box, D at its lower corner is a lower bound, and the objective at its upper corner with each square root rounded upward is an upper bound. Bisection covers the box exactly; no floating-point calculations or solver claims are used.

```python
from math import isqrt
from fractions import Fraction as F
N=4096
K=F(78743,1536)
def D(k):
    return 196*k*N**3-644*k*k*N*N+896*k**3*N-448*k**4
def ceil_sqrt(x):
    r=isqrt(x)
    return r+(r*r<x)
def certify(S):
    pending=[((0,)*4,(N//4,)*4)]
    checked=mp=bp=0
    while pending:
        lo,hi=pending.pop()
        checked+=1
        if sum(D(k) for k in lo)*K.denominator>K.numerator*N**4:
            mp+=1
            continue
        up=sum(min(N//8,ceil_sqrt(hi[i]*hi[j])) for i,j in S)
        up+=ceil_sqrt(hi[2]*hi[3])
        if 1000*up<=413*N:
            bp+=1
            continue
        p=max(range(4),key=lambda j:hi[j]-lo[j])
        assert hi[p]-lo[p]>1, (lo,hi)
        mid=(lo[p]+hi[p])//2
        l=list(lo); l[p]=mid
        h=list(hi); h[p]=mid
        pending.append((lo,tuple(h)))
        pending.append((tuple(l),hi))
    return checked,mp,bp
assert certify([(0,2),(1,2)])==(2849,593,832)
assert certify([(0,2),(1,3)])==(2471,516,720)
assert F(741,1000)*F(1393,2500)<F(413,1000)
print("exact star/path box certificates passed")
```

**Conclusion: D_raw<=413/1000 for every alternative matching support pattern**, conditional on the retained mass/harmonic budget. This improves the previous 0.441401 raw cap for this matching branch and is independent of whether 34 is active. It does not assert the same coefficient for raw defect plus leakage.

## Safe-pair consequence

Five potentially exceptional pairings have squared mass at most 5/4+D_raw+sum d_ij². Capped-simplex convexity, with caps 1/4 for double and 1/8 for each of four singles, bounds this by
5/4+413/1000+(1/4)^2+(1/8)^2+(413/1000-3/8)^2 = 1.742569.
With retained projected Q-floor >28.3626, the 185 safe pairings have squared mass >26.620031. If at most 43 had absolute projected correlation >1/3, their mass would be at most 43/4+142/9=955/36<26.620031. Thus at least **44** safe pairings exceed 1/3 and have both mixed Walsh coefficients below 1/6 in magnitude by safe Walsh constraints. This improves the previously recorded conditional count 43. The canonical matching is not covered.

**OPEN:** Type E (including canonical matching and all remaining global compatibility constraints), C, D, generic e>=27 and non-isolated branches. Conservative internal global range remains 40<=tau_5<=44. Upstream mass/harmonic or Q inputs retain their earlier audit statuses; this note does not recertify them.

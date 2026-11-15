"""Exact rational audit of a four-endpoint Type-E Schur/Walsh obstruction.
Dependency-free; NOT an exclusion of Type E or a full Tomar certificate.
"""
from fractions import Fraction as F
from itertools import combinations

def det(A):
    n=len(A)
    if n==1: return A[0][0]
    if n==2: return A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
               for j in range(n))

def gram(a,b,x,y,z,w):
    return [[a,F(0),x,y],[F(0),1-a,z,w],[x,z,b,F(0)],[y,w,F(0),1-b]]

def schur(a,b,x,y,z,w):
    P=a*(1-a)*b-(1-a)*x*x-a*z*z
    Q=a*(1-a)*(1-b)-(1-a)*y*y-a*w*w
    R=(1-a)*x*y+a*z*w
    return P,Q,R

# Check exact determinant identity with several rational inputs.
for a,b,x,y,z,w in [
    (F(1,4),F(1,9),F(1,20),F(1,15),F(1,30),F(1,5)),
    (F(1,25),F(1,25),F(0),F(1,10),F(1,10),F(3,10)),
    (F(1,200),F(1,200),F(0),F(3,50),F(3,50),F(19,50))
]:
    P,Q,R=schur(a,b,x,y,z,w)
    assert a*(1-a)*det(gram(a,b,x,y,z,w))==P*Q-R*R

# Pseudo-data pass ALL two- and three-point endpoint PSD tests but fail 4-point.
a=b=F(1,200);x=F(0);y=z=F(3,50);w=F(19,50)
H=[[F(1),2*a-1,x+y+z+w,x-y+z-w],
   [2*a-1,F(1),x+y-z-w,x-y-z+w],
   [x+y+z+w,x+y-z-w,F(1),2*b-1],
   [x-y+z-w,x-y-z+w,2*b-1,F(1)]]
for k in (1,2,3):
    for ids in combinations(range(4),k):
        assert det([[H[i][j] for j in ids] for i in ids])>0
assert [det([[H[i][j] for j in ids] for i in ids])
        for ids in combinations(range(4),3)]==[
        F(17,10000),F(881,250000),F(17,10000),F(881,250000)]
assert [x+s*z+t*y+s*t*w for s in (1,-1) for t in (1,-1)]==[
    F(1,2),-F(19,50),-F(19,50),F(13,50)]
assert det(H)==-F(2751,100000000)
assert y*y > a*(1-a-w)
print("PASS: exact 4-point Schur identity, safe 3-point-feasible pseudo-data, negative 4-point determinant")

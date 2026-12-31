"""Exact tests (integers and Fractions) for the plane arguments in Section 4 of the report.
1. Five-point lemma: among 5 different points of the plane there are three different ones a, b, c with a-b+c in the convex hull of the five.
2. Four points are not enough (vertices and centroid of a triangle).
3. Alternating sums of points (k,k^2) with increasing k lie strictly above the parabola.
4. The shear (x,y) -> (x+j, y+2jx+j^2) maps (k,k^2) to (k+j,(k+j)^2)."""
import random
from itertools import permutations, combinations
from fractions import Fraction as Fr
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(P):
    P=sorted(set(P))
    if len(P)<=2: return P
    def half(Q):
        H=[]
        for p in Q:
            while len(H)>=2 and cross(H[-2],H[-1],p)<=0: H.pop()
            H.append(p)
        return H
    A=half(P); B=half(P[::-1]); return A[:-1]+B[:-1]
def inside(H,x):
    if len(H)==1: return x==H[0]
    if len(H)==2:
        a,b=H; return cross(a,b,x)==0 and min(a[0],b[0])<=x[0]<=max(a[0],b[0]) and min(a[1],b[1])<=x[1]<=max(a[1],b[1])
    return all(cross(H[i],H[(i+1)%len(H)],x)>=0 for i in range(len(H)))
def has(P):
    H=hull(P)
    return any(inside(H,(a[0]-b[0]+c[0],a[1]-b[1]+c[1])) for a,b,c in permutations(P,3))
random.seed(1); n=0
for R in (3,5,10,100,10**6):
    for _ in range(20000):
        P=set()
        while len(P)<5: P.add((random.randint(-R,R),random.randint(-R,R)))
        assert has(tuple(P)); n+=1
print("1. random 5-point sets tested:",n)
grid=[(x,y) for x in range(4) for y in range(4)]
m=0
for P in combinations(grid,5): assert has(P); m+=1
print("   all 5-point subsets of a 4x4 grid:",m)
T=[(0,0),(3,0),(0,3),(1,1)]; assert not has(tuple(T)); print("2. triangle with centroid: no such triple, ok")
k=0
for _ in range(20000):
    s=random.randint(1,6); idx=sorted(random.sample(range(-50,51),2*s+1))
    x=sum((-1)**i*j for i,j in enumerate(idx)); y=sum((-1)**i*j*j for i,j in enumerate(idx)); assert y>x*x; k+=1
print("3. alternating sums above the parabola:",k)
for j in range(-9,10):
    for a in range(-9,10): assert (a+j,a*a+2*j*a+j*j)==(a+j,(a+j)**2)
print("4. shear ok")

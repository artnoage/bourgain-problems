# Family of resonances of degree six for the torus (1.3), G=((1,sqrt2),(sqrt2,3)):
# three indices of size x -> infinity and three fixed indices of modulus <= 1 (|q_4| = 1).
# <G p,q> = B1 + sqrt2*B2,  B1+sqrt3*B2 = (p1+sqrt3 p2)(q1+sqrt3 q2).
from fractions import Fraction as Fr
def B(p,q): return (p[0]*q[0]+3*p[1]*q[1], p[0]*q[1]+p[1]*q[0])
def inv(a):  # 1/(a0+a1 sqrt2)
    N=a[0]*a[0]-2*a[1]*a[1]; return (Fr(a[0],N),Fr(-a[1],N))
a,b=2,1
for k in range(1,7):
    n=[(2+a,b),(2+a,-b),(0,0)]; m=[(2+2*a,0),(1,0),(1,0)]
    assert all(sum(v[i] for v in n)==sum(v[i] for v in m) for i in (0,1))
    Qn=[sum(B(v,v)[i] for v in n) for i in (0,1)]; Qm=[sum(B(v,v)[i] for v in m) for i in (0,1)]
    assert Qn==Qm and not (set(n)&set(m))
    S=[sum(v[i]*v[j] for v in n)-sum(v[i]*v[j] for v in m) for (i,j) in ((0,0),(0,1),(1,1))]
    tot=[Fr(0),Fr(0)]
    for j in range(3):
        j1,j2=[i for i in range(3) if i!=j]
        for l in range(3):
            u=(n[j1][0]-m[l][0],n[j1][1]-m[l][1]); v=(n[j2][0]-m[l][0],n[j2][1]-m[l][1])
            d=B(u,v); assert d!=(0,0); r=inv(d); tot[0]+=r[0]; tot[1]+=r[1]
    norms=sorted((v[0]**2+v[1]**2 for v in n+m),reverse=True)
    val=float(tot[0])+float(tot[1])*2**.5
    print(f"k={k}: n={n} m={m} |q|^2 sorted={norms} S={S}  sum 1/D = {tot[0]} + {tot[1]} sqrt2 = {val:.6g}")
    a,b=2*a+3*b,a+2*b

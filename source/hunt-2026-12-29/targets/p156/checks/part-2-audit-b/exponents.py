# exact arithmetic for the exponents of Section 4 (4.4 and 4.6)
from fractions import Fraction as F
from math import comb, isqrt, ceil
import random
def e2(n):
    # sum of degrees of the first n monomials in two variables, ordered by degree
    # number of monomials of degree < k: k(k+1)/2
    k=(isqrt(8*n+1)-1)//2
    while k*(k+1)//2>n: k-=1
    while (k+1)*(k+2)//2<=n: k+=1
    full=(k-1)*k*(k+1)//3
    rest=n-k*(k+1)//2
    return full+rest*k,k
def check(epsp):
    kap=epsp/8
    d1=-((-36)//(kap*kap)) if False else ceil(F(36)/(kap*kap))
    n1=comb(d1+3,3)
    sw=4*comb(d1+3,4)
    E2,k1=e2(n1)
    ok1 = kap*E2 >= sw+1
    # claims in the text
    c1 = k1>=1 and (k1+2)**2>2*n1
    c2 = F(E2) >= F(1,3)*(k1-1)**3
    # e2 >= 0.06 d1^{9/2}  <=> e2^2 >= 0.0036 d1^9
    c3 = F(E2)**2 >= F(36,10000)*F(d1)**9
    c4 = F(sw) <= F(19,100)*F(d1)**4
    c5 = kap**2*F(36,10000)*F(d1)**9 >= F(36,100)**2*F(d1)**8
    # 4.6: n2 >= C(d1+2,2); exponent sum_A w - kap n2(n2-1)/2 <= 2 d1 n2 - kap n2 (n2-1)/2
    n2=comb(d1+2,2)
    c6 = kap*F(n2-1,2) >= 9*d1
    c7 = 2*d1*n2 - kap*F(n2*(n2-1),2) < -1
    # monotone in n2: 2 d1 - kap (n2-1)/2 is decreasing in n2, so n2 minimal is the worst case
    return d1, ok1,c1,c2,c3,c4,c5,c6,c7
for ep in [F(1,40),F(1,41),F(1,50),F(1,100),F(1,333),F(3,1000),F(1,1000),F(7,10007)]:
    print(ep, check(ep))
# sum of weights formula
for d in range(0,9):
    s=sum(a+b+2*c for a in range(d+1) for b in range(d+1-a) for c in range(d+1-a-b))
    assert s==4*comb(d+3,4)
    n=sum(1 for a in range(d+1) for b in range(d+1-a) for c in range(d+1-a-b))
    assert n==comb(d+3,3)
print("weights formula ok")

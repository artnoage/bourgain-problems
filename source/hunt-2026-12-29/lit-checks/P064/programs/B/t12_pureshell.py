# Exact tests for the combinatorics of (5.12) (Section 5.7):
#  (1) Moebius identity: sum_{(b,b')>Y} T_b conj(T_b') = sum_{s>Y} nu_s |sum_{s|b} T_b|^2, nu_s = sum_{a|s,a>Y} mu(s/a)
#      and nu_s = 0 for s <= Y, |nu_s| <= tau(s);
#  (2) for eta, eta' of orders b=km, b'=kn with k=(b,b'): mn | D = q(eta-eta');
#  (3) multiplicity of a difference delta among pairs with (b,b') <= Y is at most sum_{k<=Y} k * tau(D)^2.
import random, cmath
from fractions import Fraction as F
from math import gcd
from sympy import mobius, divisors, divisor_count, factorint
random.seed(5)
def powerful(n): return all(e>=2 for e in factorint(n).values())
# (1)
for trial in range(200):
    B=random.randrange(4,400); Y=random.randrange(1,40)
    Bs=[b for b in range(B,2*B) if powerful(b)]
    if not Bs: continue
    T={b:complex(random.gauss(0,1),random.gauss(0,1)) for b in Bs}
    lhs=sum(T[b]*T[c].conjugate() for b in Bs for c in Bs if gcd(b,c)>Y)
    rhs=0
    for s in range(1,2*B):
        nu=sum(mobius(s//a) for a in divisors(s) if a>Y)
        if s<=Y: assert nu==0
        assert abs(nu)<=divisor_count(s)
        if nu: rhs+=nu*abs(sum(T[b] for b in Bs if b%s==0))**2
    assert abs(lhs-rhs)<1e-8*(1+abs(lhs)), (B,Y,lhs,rhs)
print("(1) Moebius identity and nu_s properties: OK in 200 random cases")
# (2),(3)
worst=0; cnt=0
for B in [8,16,25,36,50,64,100,128]:
    Bs=[b for b in range(B,2*B) if powerful(b)]
    if len(Bs)<1: continue
    for Y in [1,2,4,8,16]:
        mult={}
        for b in Bs:
            for c in Bs:
                k=gcd(b,c)
                if k>Y: continue
                m,n=b//k,c//k
                for a in range(b):
                    if gcd(a,b)!=1: continue
                    for a2 in range(c):
                        if gcd(a2,c)!=1: continue
                        d=(F(a,b)-F(a2,c))%1
                        D=d.denominator
                        assert D%(m*n)==0
                        mult[d]=mult.get(d,0)+1; cnt+=1
        for d,M in mult.items():
            D=d.denominator
            bound=sum(k for k in range(1,Y+1))*divisor_count(D)**2
            worst=max(worst,M/bound)
print("(2) mn | D in",cnt,"pairs; (3) max multiplicity / (sum_{k<=Y} k tau(D)^2) = %.3f"%worst)

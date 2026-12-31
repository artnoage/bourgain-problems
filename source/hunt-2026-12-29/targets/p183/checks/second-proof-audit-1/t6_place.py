# Second derivation of Lemma 3.2 (places + positivity): test ||S^n F_0||^2 >= sum_g mu^n(g)^2 ||F_0||^2 and the ping-pong inequality
# at the 5-adic place for lambda=1/10, E=0 and lambda=1/10,E=1/10 (|4 lambda|_5 = 5 > 1), exactly on lattices.
# F_0 = 1_{Z_5^2}; Pi(g)F_0 = 1_{g Z_5^2}; <1_{g O^2},1_{g' O^2}> = vol(gO^2 cap g'O^2) = 5^{-d}, computed from the elementary divisors of g^{-1}g'.
from fractions import Fraction as F
from collections import Counter
def v5(x):
    if x==0: return 10**9
    n,d=x.numerator,x.denominator; k=0
    while n%5==0: n//=5;k+=1
    while d%5==0: d//=5;k-=1
    return k
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a): return (a[3],-a[1],-a[2],a[0])
def ip(g,h):   # vol(gO^2 cap hO^2): with g^{-1}h having elementary divisors 5^{-m},5^{m}: intersection has index 5^m in each
    k=mul(inv(g),h); m=-min(v5(x) for x in k); return F(1,5**m)
for lam,E in [(F(1,10),F(0)),(F(1,10),F(1,10)),(F(1,10),F(11,10))]:
    A=[(E-lam,F(-1),F(1),F(0)),(E+lam,F(-1),F(1),F(0))]
    cur=Counter({(F(1),F(0),F(0),F(1)):1})
    for n in range(1,9):
        new=Counter()
        for g,m in cur.items():
            for a in A: new[mul(a,g)]+=m
        cur=new
        coll=sum(F(m*m,4**n) for m in cur.values())
        L=list(cur.items()); nn=sum(F(m1*m2,4**n)*ip(g,h) for g,m1 in L for h,m2 in L)
        assert nn>=coll and float(nn)<=(5000/5001)**(n//2)
        if n in(2,4,8): print('lam',lam,'E',E,'n',n,'collision',float(coll),'<= ||S^nF0||^2 =',float(nn),'<= (5000/5001)^[n/2] =',(5000/5001)**(n//2))

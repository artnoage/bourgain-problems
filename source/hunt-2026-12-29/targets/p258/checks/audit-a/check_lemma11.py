# Lemma 11: explicit CRT construction for small K, m; test of all assertions
import math, random
from sympy import primerange, nextprime, isprime
from sympy.ntheory.modular import crt
from fractions import Fraction

def small_square_factor(n, P):
    for p in P:
        if n % (p*p) == 0: return p
    return None

PR = list(primerange(2, 200000))
for K, m in [(4,1),(5,1),(6,1),(4,2),(5,2),(6,2),(10,2),(4,3)]:
    A = K**m; S = {K**i for i in range(1,m+1)}; Z=[j for j in range(1,A+1) if j not in S]; z=4*m
    assert A>=4**m>=4*m==z
    # primes q_j: one in each (2^{i-1}A, 2^i A] in the text; here simply the next primes > A (smaller), and the text's bound is checked for the dyadic choice
    q={}; p=A
    for j in Z:
        p=nextprime(p); q[j]=p
    # text's dyadic bound: product of dyadic choices <= prod 2^i A <= 2^(2A^2)
    logprod=sum((i*math.log2(2)+math.log2(A)) for i in range(1,A+1))
    assert logprod<=2*A*A
    assert math.log(2)*(16*m+4*A*A)<=K**(3*m)
    mods=[];res=[]
    for j in Z: mods.append(q[j]**2); res.append((-j)%q[j]**2)
    for p in primerange(2,z+1):
        mods.append(p*p); res.append(1 if K%p==0 else 0)
    xs,Q=crt(mods,res); xs=int(xs); Q=int(Q)
    assert 0<=xs<Q
    good=0; tot=400 if m<=2 else 60
    for l in range(tot):
        x=xs+Q*l
        for j in Z: assert (x+j)%q[j]**2==0
        ok=True
        for i in range(1,m+1):
            y=x+K**i
            for j in Z: assert y%q[j]!=0
            for p in primerange(2,z+1): assert y%p!=0
            f=small_square_factor(y,PR)
            if f: 
                assert f>z and f not in q.values()
                ok=False
        good+=ok
    print("K=%d m=%d A=%d  log Q=%.1f (K^{3m}=%d)  fraction of l with no square factor p^2, p<2e5: %.3f  (text needs >= 1/2)"%(K,m,A,math.log(Q),K**(3*m),good/tot))
# numerical inequalities used for T
for K in (4,5,7):
    for m in (1,2,3):
        LN=9**m*K**(3*m)     # log N at the smallest N
        # N^{1/9} >= exp(K^{3m}); N/(2Q) >= A/Q+1 ; N^{7/18} >= 8m
        assert LN/9>=K**(3*m); assert 7*LN/18>=math.log(8*m); assert K**(3*m)+2<=LN; assert m<=LN
        assert 8/9*LN-math.log(2)>=math.log(4*m)+LN/2
print("sum_{p>z}p^-2 < 1/z:", [ (z, sum(1/p**2 for p in PR if p>z)*z) for z in (4,8,12,40)])

# Lemma 7.1: explicit construction of the modulus and of the residue class; random members of the class; direct test of (2.1) with squares of primes up to 2*10^6
import math, random
from sympy import primerange, nextprime, isprime
from sympy.ntheory.modular import crt
random.seed(3)
PR=list(primerange(2,2*10**6))
def test(K,m,samples):
    A=K**m; S={K**i for i in range(1,m+1)}; Z=[j for j in range(1,A+1) if j not in S]; z=4*m
    assert A>=4**m>=z and 1 in Z
    # Bertrand: one prime in each (2^(i-1)A, 2^i A], i=1..A ; take the first |Z| of them (the bound of the paper allows any choice among the A primes)
    qs=[nextprime(2**(i-1)*A) for i in range(1,A+1)]
    for i,q in enumerate(qs,1): assert 2**(i-1)*A<q<=2**i*A
    prod_all=1
    for i in range(1,A+1): prod_all*=2**i*A
    assert prod_all<=2**(2*A*A)
    q=dict(zip(Z,qs)); assert len(set(q.values()))==len(Z) and min(q.values())>max(A,z)
    small=[p for p in primerange(2,z+1)]
    P=1
    for p in small: P*=p
    assert P<=4**z
    Q=P**2
    for v in q.values(): Q*=v*v
    assert math.log(Q)<=K**(3*m), (math.log(Q),K**(3*m))
    assert Q<=2**(16*m+4*A*A)
    mods=[q[j]**2 for j in Z]+[p*p for p in small]; res=[-j%(q[j]**2) for j in Z]+[(0 if K%p else 1) for p in small]
    xs=int(crt(mods,res)[0]); assert 0<=xs<Q
    good=0; Lam=9*K**3
    top=int(Lam**m*math.log(10,10)/math.log(10))+1
    bits=min(4000,int(Lam**m/math.log(2))+1)
    for _ in range(samples):
        x=xs+Q*random.getrandbits(bits)
        for j in Z: assert (x+j)%(q[j]**2)==0
        ok=True
        for i in range(1,m+1):
            y=x+K**i
            for p in PR:
                if y%(p*p)==0:
                    assert p>z and p not in q.values(), (p,z)
                    ok=False; break
        good+=ok
    print(f"K={K} m={m}: A={A}, z={z}, log Q={math.log(Q):.1f} <= K^(3m)={K**(3*m)}, log N >= {Lam}^{m}; fraction of l with all x+K^i free of p^2 (p<2e6): {good/samples:.3f} (needed >= 0.5)")
for K,m,s in ((4,1,200),(5,1,200),(6,1,100),(4,2,60),(6,2,30),(10,1,60),(4,3,10),(11,2,6),(30,1,40)): test(K,m,s)

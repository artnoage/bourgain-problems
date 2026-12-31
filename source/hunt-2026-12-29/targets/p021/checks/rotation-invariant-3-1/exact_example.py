"""Exact (rational) checks of Example 15, Steps 1 and 2, for small sets of primes.
Everything here is a finite computation with Fractions; square roots are avoided by using
e_{hh'} = 2^{(h+h')/2} psi S_h S_{h'+1}; the factor 2^{(h+h')/2} is split off when h+h' is odd."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import prod, sqrt
import cmath

def S(h, psi):                      # S_h(n) = 1/(1+2^h psi)
    return 1/(1+Fr(2)**h*psi)

def psi(n, P):
    return sum(1 for p in P if n % p)

def mass_pi(h, P):
    """masses of pi_h on T_N as function of the set A of the components equal to 1 (exact)
    p_t({x}) = prod_{a in A}(q+(1-q)/P_a) prod_{a not in A}((1-q)/P_a), q=e^{-t};
    int_0^infty lam e^{-lam t} q^j dt = lam/(lam+j), lam=2^{-h}."""
    lam = Fr(2)**(-h)
    d = len(P)
    out = {}
    for r in range(d+1):
        for A in combinations(range(d), r):
            poly = [Fr(1)]
            for a in range(d):
                if a in A: f = [Fr(1,P[a]), 1-Fr(1,P[a])]
                else:      f = [Fr(1,P[a]), -Fr(1,P[a])]
                new = [Fr(0)]*(len(poly)+1)
                for i,c in enumerate(poly):
                    new[i] += c*f[0]; new[i+1] += c*f[1]
                poly = new
            out[A] = sum(c*lam/(lam+j) for j,c in enumerate(poly))
    return out

def count(A, P):
    return prod(P[a]-1 for a in range(len(P)) if a not in A)

def norm_diff(h1, h2, P):
    m1, m2 = mass_pi(h1,P), mass_pi(h2,P)
    return sum(count(A,P)*abs(m1[A]-m2[A]) for A in m1)

def fourier_from_mass(mass, n, P):
    """sum over x of mass(x) x^{-n}: for each a the sum over the nontrivial elements of T_{P_a} is
    P_a-1 if P_a | n and -1 otherwise"""
    tot = Fr(0)
    for A,m in mass.items():
        f = Fr(1)
        for a in range(len(P)):
            if a not in A: f *= (P[a]-1) if n % P[a]==0 else -1
        tot += m*f
    return tot

ok = True
for P in [(2,),(2,3),(3,5),(2,3,5),(3,7,11),(2,3,5,7)]:
    N = prod(P)
    for h in range(-3,5):
        m = mass_pi(h,P)
        assert all(v>=0 for v in m.values())
        assert sum(count(A,P)*v for A,v in m.items())==1
        for n in range(0,min(N,60)+1):
            assert fourier_from_mass(m,n,P)==S(h,psi(n,P)), (P,h,n)
        # (11.1): both expressions
        for h2 in range(-3,5):
            for ps in range(0,len(P)+1):
                # compare squares-free factors: divide by 2^{(h+h')/2}
                base = ps*S(h,ps)*S(h2+1,ps)
                assert (1-S(h,ps))*S(h2+1,ps) == Fr(2)**h*base
                assert S(h,ps)*(1-S(h2+1,ps)) == Fr(2)**(h2+1)*base
    print(P, "coefficients, positivity, total mass, (11.1): ok; norms of pi_h-pi_{h+1}, h=0..6:",
          [round(float(norm_diff(h,h+1,P)),4) for h in range(7)])

# (11.3): telescoping sum
for ps in range(1,8):
    s = sum(Fr(2)**h*ps*S(h,ps)*S(h+1,ps) for h in range(-40,41))
    assert s == S(-40,ps)-S(41,ps)
    print("sum u_h v_h, psi=",ps, float(s))

# Independent exact checks for Section 43 of NOTE-PART-8.md (auditor's own code, integers only)
from fractions import Fraction as Fr
from math import factorial, exp, comb
import random, itertools, sys

def tau(a): return -1 if bin(a).count('1') % 2 else 1

def chain(nu):
    r = 2*nu+5; B = 2**(r+1); L = 2*B+1
    n = lambda i: 2**nu*(2*i+1)
    D = lambda j: {n(j*L+a): 2*tau(a) for a in range(B)}
    Y = lambda j: {n(j*L+B+a): 2*tau(a) for a in range(B)}
    b = lambda j: n(j*L+2*B)
    return r, B, L, n, D, Y, b

# Lemma 43.1(a) and sharpness: the moment of order r+1 is not zero
for r in range(0, 12):
    B = 2**(r+1)
    for k in range(0, r+1):
        assert sum(tau(a)*a**k for a in range(B)) == 0
    top = sum(tau(a)*a**(r+1) for a in range(B))
    assert top == (-1)**(r+1)*factorial(r+1)*2**(r*(r+1)//2)
print("43.1(a) ok for r<=11; first nonzero moment = (-1)^(r+1) (r+1)! 2^(r(r+1)/2): constant in (b) is sharp")

# Lemma 43.1(b): test functions g(x)=1/(x-z0) on the closed discs
import mpmath as mp
mp.mp.dps = 60
worst = 0
for r in range(0, 7):
    B = 2**(r+1)
    for trial in range(60):
        h = mp.mpf(random.uniform(0.01, 2)); x0 = mp.mpf(random.uniform(-3, 3)); rho = mp.mpf(random.uniform(0.05, 30))
        # pole just outside of the union of the discs, or far away
        d = rho*mp.mpf(random.uniform(1.0001, 3))
        z0 = random.choice([x0-d, x0+(B-1)*h+d, x0+random.randint(0, B-1)*h+1j*d])
        S = abs(sum(tau(a)/(x0+a*h-z0) for a in range(B)))
        M = 1/(d-rho)
        bound = mp.mpf(2)**(r*(r+1)//2)*mp.factorial(r+1)*(h/rho)**(r+1)*M
        assert S <= bound
        worst = max(worst, S/bound)
print("43.1(b) ok on random poles, largest ratio", mp.nstr(worst, 5))

# chains: moments, disjointness, partition of the positive integers
seen = {}
JM = {0: 9, 1: 5, 2: 3, 3: 1}
for nu, jm in JM.items():
    r, B, L, n, D, Y, b = chain(nu)
    assert r == 2*nu+5 and B == 4**(nu+3) and L == 2*B+1
    for j in range(jm):
        for S in (D(j), Y(j)):
            for k in range(0, r+1):
                assert sum(c*q**k for q, c in S.items()) == 0
            assert sum(c*q**(r+1) for q, c in S.items()) != 0
            assert sum(c*c for c in S.values()) == 4*B
        modes = list(D(j))+list(Y(j))+[b(j)]
        assert sorted(modes) == [n(i) for i in range(j*L, (j+1)*L)]
        for q in modes:
            assert q not in seen, (q, nu, j, seen[q])
            seen[q] = (nu, j)
    print("chain", nu, "r,B,L =", r, B, L, " blocks tested:", jm)
print("all modes of different chains/blocks/sets disjoint:", len(seen), "modes")
N = min(chain(nu)[3](JM[nu]*chain(nu)[2]) for nu in JM)
miss = [q for q in range(1, 600) if q not in seen]
print("integers < 600 not covered by the chains 0..3 (must be multiples of 16):", all(q % 16 == 0 for q in miss), len(miss))

# N_p = S(Y_0) for nu = p-2
for p in range(2, 7):
    nu = p-2; r, B, L, n, D, Y, b = chain(nu)
    Np = {2**(p-2)*(2*i+1) for i in range(4**(p+1), 2*4**(p+1))}
    assert Np == set(Y(0)) and r == 2*p+1 and B == 4**(p+1)
    M = 2*p+3
    assert 25*B*M+31 == 25*(2*p+3)*4**(p+1)+31
    print("p =", p, "N_p =", min(Np), "...", max(Np), "size", len(Np), " C(p) =", 25*B*M+31)

# monomials: exponents and degrees in one mode; which monomials live in E; the others have degree >= 2 outside E
def mono(nu, j):
    r, B, L, n, D, Y, b = chain(nu)
    def comb_(*parts):
        k = {}
        for c, S in parts:
            for q, x in S.items(): k[q] = k.get(q, 0)+c*x
        return k
    D0, D1, Y0, Y1 = D(j), D(j+1), Y(j), Y(j+1)
    out = []
    out.append(("DD", comb_((1, D0), (-2, D1)), {}))
    out.append(("bY", comb_((1, Y1)), {b(j): 1}))
    f = lambda *sets: {q: e for S, e in sets for q in S}
    out.append(("R1", comb_((1, Y1), (-1, Y0)), f((D0, 1), (Y0, 1), (Y1, 1))))
    out.append(("R2", comb_((1, Y1), (1, Y0), (-1, D0)), f((Y0, 1), (Y1, 1))))
    out.append(("R3", comb_((2, Y1), (-1, D0)), f((Y0, 2))))
    out.append(("R4", comb_((1, D0), (-2, Y0)), f((Y1, 2))))
    return out
for nu in (0, 1):
    r, B, L, n, D, Y, b = chain(nu)
    degs = set(); perm = set()
    Rmod = []
    for j in range(3):
        for name, k, I in mono(nu, j):
            deg = {}
            for q, x in k.items(): deg[q] = deg.get(q, 0)+abs(x)
            for q, e in I.items(): deg[q] = deg.get(q, 0)+2*e
            assert all(sum(x*q**s for q, x in k.items()) == 0 for s in range(0, r+1))
            perm |= set(deg.values()); degs.add((name, sum(deg.values())))
            if name[0] == 'R':
                Rmod.append((j, tuple(sorted(deg.items()))))
    assert perm <= {2, 4}
    for j in range(3): assert len({x[1] for x in Rmod if x[0] == j}) == 1   # equal moduli of the four monomials
    print("chain", nu, "degrees", sorted(degs), " expected 6B,2B+2,10B =", 6*B, 2*B+2, 10*B, " degrees in one mode", perm)
    for m in (1, 2, 3):
        E = set().union(*[set(D(j)) for j in range(m+1)], *[set(Y(j)) for j in range(m+2)], {b(m)})
        inside = []
        for j in range(m+4):
            for name, k, I in mono(nu, j):
                deg = {}
                for q, x in k.items(): deg[q] = deg.get(q, 0)+abs(x)
                for q, e in I.items(): deg[q] = deg.get(q, 0)+2*e
                out = sum(d for q, d in deg.items() if q not in E)
                if out == 0: inside.append((name, j))
                else: assert out >= 2 and all(d >= 2 for q, d in deg.items() if q not in E)
        expect = [("DD", j) for j in range(m)]+[("bY", m)]+[(R, j) for j in range(m+1) for R in ("R1", "R2", "R3", "R4")]
        assert sorted(inside) == sorted(expect)
    print("   (43.8): the monomials supported in E are exactly those listed, m = 1,2,3")

# ratio n/n' for neighbouring blocks
for nu in (0, 1):
    r, B, L, n, D, Y, b = chain(nu)
    for j in range(0, 6):
        q = Fr(2*((j+2)*L-1)+1, 2*j*L+1)
        assert q <= (4*L if j == 0 else 3)
print("n <= 4 L n' ok")

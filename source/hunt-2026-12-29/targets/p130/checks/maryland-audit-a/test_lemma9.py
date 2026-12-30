"""Lemma 9 in exact arithmetic (Gaussian rationals).  Every division by l.lambda carries a formal factor D, and N_lambda carries D^-1
(this is the scaling lambda -> lambda/D).  Checks: (i) terms of degree <= p of exp(ad_F)(N+P) are N + Z_B, Z only with a = a';
(ii) power of D in Y_n, Z_n, T_{1,n}, T_{2,n} at most (n-4)/2, in F_n at most (n-2)/2, and that this is attained;
(iii) reality; (iv) exp(ad_F) computed independently of the recursion."""
from fractions import Fraction as Q
import itertools, random, math, sys, time

class C:                       # Gaussian rational
    __slots__ = ('r', 'i')
    def __init__(s, r, i=0): s.r, s.i = Q(r), Q(i)
    def __add__(s, o): return C(s.r + o.r, s.i + o.i)
    def __mul__(s, o): return C(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    def scale(s, q): return C(s.r * q, s.i * q)
    def conj(s): return C(s.r, -s.i)
    def zero(s): return s.r == 0 and s.i == 0
    def __eq__(s, o): return s.r == o.r and s.i == o.i
    def __repr__(s): return f"({s.r}+{s.i}i)"

# polynomial: dict (a, a', k) -> C   (k = power of D)
def add(P, key, c):
    if key in P:
        n = P[key] + c
        if n.zero(): del P[key]
        else: P[key] = n
    elif not c.zero(): P[key] = c

def plus(*Ps):
    R = {}
    for P in Ps:
        for k, c in P.items(): add(R, k, c)
    return R

def scal(P, q): return {k: c.scale(q) for k, c in P.items()} if q != 0 else {}

def bracket(G, H, nm, maxdeg=None):
    """{G,H} = -i sum_j (G_u H_ubar - G_ubar H_u)"""
    R = {}
    mi = C(0, -1)
    for (a, b, k), g in G.items():
        for (a2, b2, k2), h in H.items():
            if maxdeg is not None and sum(a) + sum(b) + sum(a2) + sum(b2) - 2 > maxdeg: continue
            gh = g * h * mi
            for j in range(nm):
                f = a[j] * b2[j] - b[j] * a2[j]
                if f:
                    na = list(map(sum, zip(a, a2))); nb = list(map(sum, zip(b, b2)))
                    na[j] -= 1; nb[j] -= 1
                    add(R, (tuple(na), tuple(nb), k + k2), gh.scale(f))
    return R

def ad(F, G, nm, maxdeg=None): return bracket(G, F, nm, maxdeg)
def deg(P, n): return {k: c for k, c in P.items() if sum(k[0]) + sum(k[1]) == n}
def degs(P): return sorted({sum(k[0]) + sum(k[1]) for k in P})
def maxD(P): return max(k[2] for k in P) if P else None

def randpoly(nm, n, gauge, dens, rnd):
    P = {}
    mons = [m for m in itertools.product(range(n + 1), repeat=nm) if sum(m) <= n]
    for a in mons:
        for b in mons:
            if sum(a) + sum(b) != n or (gauge and sum(a) != sum(b)) or a > b: continue
            if rnd.random() > dens and a != b: continue
            if a == b: c = C(rnd.randint(1, 5))
            else: c = C(rnd.randint(-4, 4), rnd.randint(-4, 4))
            if c.zero(): continue
            P[(a, b, 0)] = c
            if a != b: P[(b, a, 0)] = c.conj()
    return P

def is_real(P):
    return all((k[1], k[0], k[2]) in P and P[(k[1], k[0], k[2])] == c.conj() for k, c in P.items())

def run(nm, p, degsP, gauge, seed, nmax, dens):
    rnd = random.Random(seed); t0 = time.time()
    lam = [Q(rnd.randint(-400, 400), rnd.randint(7, 40)) for _ in range(nm)]
    e = lambda j: tuple(int(i == j) for i in range(nm))
    N = {(e(j), e(j), -1): C(lam[j]) for j in range(nm)}
    P = {n: randpoly(nm, n, gauge, dens, rnd) for n in degsP}
    F, Z, Y = {}, {}, {}
    adN = {}                                   # adN[n] = {N, F_n}
    for n in range(4, p + 1):
        # Y_n by the recursion of the text: ordered products ad_{F_{n1}} ... ad_{F_{nk}}
        tot = dict(P.get(n, {}))
        def rec(target, base_deg, base, k, first):
            """apply k more operators (outermost last) to base, total degree must become target; returns the sum"""
            if k == 0: return base if base_deg == target else {}
            R = {}
            for m in range(4, target):
                if m in F and base_deg + m - 2 <= target:
                    R = plus(R, rec(target, base_deg + m - 2, ad(F[m], base, nm), k - 1, False))
            return R
        for k in range(1, n):
            if 4 + 2 * k > n: break
            for m in P:
                if m + 2 * k <= n:
                    tot = plus(tot, scal(rec(n, m, P[m], k, True), Q(1, math.factorial(k))))
        for k in range(2, n):
            if 2 + 2 * k > n: break
            tot = plus(tot, scal(rec(n, 2, N, k, True), Q(1, math.factorial(k))))
        Y[n] = tot
        Z[n] = {key: c for key, c in tot.items() if key[0] == key[1]}
        F[n] = {}
        for (a, b, k), c in tot.items():
            if a != b:
                dv = sum((x - y) * l for x, y, l in zip(a, b, lam))
                assert dv != 0
                l1 = sum(abs(x - y) for x, y in zip(a, b)); assert 1 <= l1 <= p and (not gauge or sum(a) == sum(b))
                F[n][(a, b, k + 1)] = (C(0, 1) * c).scale(1 / dv)
        # the identity {N,F_n} = Z_n - Y_n
        assert plus(bracket(N, F[n], nm), Y[n], scal(Z[n], -1)) == {}
        assert is_real(F[n]) and is_real(Z[n]) and is_real(Y[n])
    FB = plus(*F.values())
    # independent: exponential series of ad_{F_B}
    G = plus(N, *P.values()); term = G; tot = dict(G); k = 0
    while term:
        k += 1
        term = scal(ad(FB, term, nm, nmax), Q(1, k))
        tot = plus(tot, term)
    ok = all(deg(tot, n) == plus(deg(N, n), Z.get(n, {})) for n in range(2, p + 1))
    info = []
    good = True
    for n in degs(tot):
        if n >= 4:
            m = maxD(deg(tot, n)); good &= 2 * m <= n - 4; info.append((n, m))
    fi = [(n, maxD(F[n])) for n in F if F[n]]
    good &= all(2 * m <= n - 2 for n, m in fi)
    print(f"modes={nm} p={p} degrees of P={degsP} gauge={gauge} seed={seed}: terms of degree<=p equal N+Z: {ok}; "
          f"max number of divisors by degree {info}; F_n: {fi}; bounds hold: {good}; real: {is_real(tot)}; {time.time()-t0:.1f}s")
    sys.stdout.flush()

run(2, 5, [4], True, 1, 10, 1)
run(3, 5, [4], True, 2, 8, 0.6)
run(3, 5, [4, 6], True, 3, 8, 0.5)
run(2, 7, [4, 6], True, 4, 12, 1)
run(3, 7, [4], True, 5, 10, 0.25)
run(2, 9, [4, 6, 8], True, 6, 12, 0.5)
run(2, 5, [4, 5, 6], False, 7, 9, 0.5)
run(2, 6, [4, 5], False, 8, 9, 0.35)

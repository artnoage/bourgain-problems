#!/usr/bin/env python3
"""Program C (audit of Part 4, part C): formal identity in Step 3 of 21.8, exact arithmetic modulo a prime p = 1 mod 4.

Functions of (v, vbar) on a finite set of modes are sums of  coeff * prod v^a * prod vbar^b * prod 1/(k.J),  J_n = v_n vbar_n.
Poisson bracket as in Part 1: {G,K} = -i sum_n (d_{v_n}G d_{vbar_n}K - d_{vbar_n}G d_{v_n}K).
h = h0 + eta h1 + eta^2 h2 + ... with h0 = lam M^2 - lam/2 sum J_n^2, h_j = random resonant polynomials of degree 2j+4.
J^L = random numbers mod p (or prescribed); every harmonic that occurs is put at random into R^0 (only if k.J^L = 0), R^flat, R^nat
(the identity is formal: any splitting into 'removed' and 'kept' harmonics must work as long as kept harmonics are kept in all steps).
Checks:
 (1) {h0,chi_j} = - sum_{nat} G_{j,kappa};
 (2) coefficients of eta^i (i<=N) in {Qt,h} equal those of sum_j eta^j T^{-1} W_j  (evaluated at random points);
 (3) number of denominators: G_j <= 2(j-1), chi_j <= 2j-1, Q_j <= 2(j-1)+(number of rho factors), i.e. with rho as bounded factor.
"""
import random, itertools, sys
from collections import defaultdict

P = (1 << 61) - 1
while True:
    P = random.Random(5).getrandbits(61) | 1 if P == (1 << 61) - 1 else P + 2
    def isp(n):
        if n % 2 == 0: return n == 2
        d, s = n - 1, 0
        while d % 2 == 0: d //= 2; s += 1
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if a % n == 0: continue
            x = pow(a, d, n)
            if x in (1, n - 1): continue
            for _ in range(s - 1):
                x = x * x % n
                if x == n - 1: break
            else: return False
        return True
    if P % 4 == 1 and isp(P): break
for g in range(2, 100):
    I = pow(g, (P - 1) // 4, P)
    if I * I % P == P - 1: break
inv = lambda a: pow(a, P - 2, P)

class Sys:
    def __init__(s, modes):
        s.modes = modes; s.n = len(modes)
    def harm(s, a, b):  # kappa = sum e_m - e_n, index vector (vbar minus v)
        return tuple(y - x for x, y in zip(a, b))

# a function: dict (a, b, dens) -> coeff ; a,b exponent tuples; dens sorted tuple of harmonics (vectors); rho counted separately via tag
def add(F, G, c=1):
    R = defaultdict(int, F)
    for k, v in G.items():
        R[k] = (R[k] + c * v) % P
    return {k: v for k, v in R.items() if v}

def scal(F, c): return {k: v * c % P for k, v in F.items() if v * c % P}

def bracket(G, K, n):
    """each term key: (a,b,dens,rho) with dens, rho sorted tuples of harmonic vectors; rho_k = (k.JL)/(k.J) kept as a symbol"""
    R = defaultdict(int)
    mi = P - I  # -i
    for (a, b, d, r), c in G.items():
        for (a2, b2, d2, r2), c2 in K.items():
            cc = c * c2 % P * mi % P
            # derivative on monomials
            A = tuple(x + y for x, y in zip(a, a2)); BB = tuple(x + y for x, y in zip(b, b2)); D = tuple(sorted(d + d2)); RR = tuple(sorted(r + r2))
            for l in range(n):
                t = a[l] * b2[l] - b[l] * a2[l]
                if t:
                    A1 = A[:l] + (A[l] - 1,) + A[l + 1:]; B1 = BB[:l] + (BB[l] - 1,) + BB[l + 1:]
                    R[(A1, B1, D, RR)] = (R[(A1, B1, D, RR)] + cc * t) % P
            # derivative on a denominator or rho of G, on the monomial of K:   d_{v_l} (1/k.J) = -k_l vbar_l/(k.J)^2, d_{vbar_l} = -k_l v_l/(k.J)^2
            for k in d + r:
                t = sum(-k[l] * (b2[l] - a2[l]) for l in range(n))   # sum_l [-k_l vbar_l * b2_l/vbar_l  + k_l v_l * a2_l / v_l]
                if t:
                    key = (A, BB, tuple(sorted(d + d2 + (k,))), RR)
                    R[key] = (R[key] + cc * t) % P
            for k in d2 + r2:
                t = sum(-k[l] * (a[l] - b[l]) for l in range(n))
                if t:
                    key = (A, BB, tuple(sorted(d + d2 + (k,))), RR)
                    R[key] = (R[key] + cc * t) % P
    return {k: v for k, v in R.items() if v}

def evalf(F, v, w, JL, n):
    J = [x * y % P for x, y in zip(v, w)]; cache = {}
    def kd(k):
        if k not in cache: cache[k] = inv(sum(x * y for x, y in zip(k, J)) % P)
        return cache[k]
    s = 0
    pv = [[pow(x, e, P) for e in range(40)] for x in v]; pw = [[pow(x, e, P) for e in range(40)] for x in w]
    for (a, b, d, r), c in F.items():
        t = c
        for l in range(n): t = t * pv[l][a[l]] % P * pw[l][b[l]] % P
        for k in d: t = t * kd(k) % P
        for k in r: t = t * kd(k) % P * (sum(x * y for x, y in zip(k, JL)) % P) % P
        s = (s + t) % P
    return s

def test(modes, N, seed, nsext=None, cls='random', maxh2=6, verbose=True):
    rng = random.Random(seed); n = len(modes); zero = (0,) * n
    e = lambda *idx: tuple(sum(1 for i in idx if i == l) for l in range(n))
    lam = rng.randrange(1, P)
    # h0
    h0 = defaultdict(int)
    for i in range(n):
        for j in range(n):
            h0[(e(i, j), e(i, j), (), ())] = (h0[(e(i, j), e(i, j), (), ())] + lam) % P
        h0[(e(i, i), e(i, i), (), ())] = (h0[(e(i, i), e(i, i), (), ())] - lam * inv(2)) % P
    h0 = dict(h0)
    def resonant(d, count):
        """random resonant polynomial of degree 2d (nontrivial harmonics + a few action monomials)"""
        sets = defaultdict(list)
        for c in itertools.combinations_with_replacement(range(n), d):
            sets[(sum(modes[i] for i in c), sum(modes[i]**2 for i in c))].append(c)
        pairs = [(x, y) for S in sets.values() for x in S for y in S]
        non = [q for q in pairs if q[0] != q[1]]; tri = [q for q in pairs if q[0] == q[1]]
        rng.shuffle(non); rng.shuffle(tri)
        ch = non[:count] + tri[:max(1, count // 3)]
        return {(e(*x), e(*y), (), ()): rng.randrange(1, P) for x, y in ch}
    hs = [h0] + [resonant(j + 2, (nsext if j == 1 else maxh2)) for j in range(1, N + 2)]
    JL = [rng.randrange(1, P) for _ in range(n)]
    dot = lambda k, J: sum(x * y for x, y in zip(k, J)) % P
    harm = lambda key: tuple(y - x for x, y in zip(key[0], key[1]))
    kind = {}
    def cl(k):
        if k == zero: return '0'
        if k not in kind:
            t = tuple(-x for x in k)
            kind[k] = kind[t] if t in kind else ('n' if rng.random() < 0.6 else 'f')
        return kind[k]
    # T h order by order: maintain list H[i] coefficient of eta^i of current transformed Hamiltonian, up to order N+? (only <=N needed for G)
    H = [dict(x) for x in hs[:N + 1]]
    chis = []; Ws = []; ok = True
    for j in range(1, N + 1):
        G = H[j]
        assert all(len(k[2]) <= 2 * (j - 1) for k in G), 'denominators of G'
        chi = {}; keep = {}
        for key, c in G.items():
            k = harm(key)
            if cl(k) == 'n':
                kk = (key[0], key[1], tuple(sorted(key[2] + (k,))), key[3]); chi[kk] = (chi.get(kk, 0) + c * I % P * inv(lam)) % P
            elif cl(k) == 'f': keep[key] = c
        assert all(len(k[2]) <= 2 * j - 1 for k in chi)
        chis.append(chi)
        # W_j = -i sum_flat (k.JL) G
        Ws.append({key: c * (P - I) % P * dot(harm(key), JL) % P for key, c in keep.items()})
        # check {h0,chi} = - G_nat at a random point
        v = [rng.randrange(1, P) for _ in range(n)]; w = [rng.randrange(1, P) for _ in range(n)]
        lhs = evalf(bracket(h0, chi, n), v, w, JL, n); rhs = (-evalf({k: c for k, c in G.items() if cl(harm(k)) == 'n'}, v, w, JL, n)) % P
        ok &= lhs == rhs
        # transform: H -> exp(eta^j ad_chi) H,  using {h0,chi} = -G_nat as in the text
        newH = [dict(x) for x in H]
        for i in range(0, N + 1):
            cur = H[i]; fac = 1; m = 1
            while i + m * j <= N:
                if i == 0 and m == 1: cur = {k: (P - c) % P for k, c in G.items() if cl(harm(k)) == 'n'}
                else: cur = bracket(cur, chi, n)
                fac = fac * inv(m) % P
                newH[i + m * j] = add(newH[i + m * j], cur, fac); m += 1
        H = newH
    # T^{-1} F = exp(-eta ad chi_1) ... exp(-eta^N ad chi_N) F  (chi_N first)
    def Tinv(series, special=None):
        S = [dict(x) for x in series]
        for j in range(N, 0, -1):
            chi = {k: (P - c) % P for k, c in chis[j - 1].items()}
            new = [dict(x) for x in S]
            for i in range(0, N + 1):
                cur = S[i]; fac = 1; m = 1
                while i + m * j <= N:
                    if special is not None and i == 0 and m == 1:
                        cur = scal(special(j), P - 1)  # {Q,-chi_j} = - (1/lam) sum rho_k G_{j,k}
                    else: cur = bracket(cur, chi, n)
                    fac = fac * inv(m) % P
                    new[i + m * j] = add(new[i + m * j], cur, fac); m += 1
            S = new
        return S
    def special(j):
        # (1/lam) sum rho_k G_{j,k}: chi term has coefficient i/lam c and denominators d+(k,): replace the denominator k by a rho_k and multiply by -i
        out = {}
        for (a, b, d, r), c in chis[j - 1].items():
            k = tuple(y - x for x, y in zip(a, b)); d = list(d); d.remove(k)
            out[(a, b, tuple(d), tuple(sorted(r + (k,))))] = c * (P - I) % P
        return out
    Q = {(e(i), e(i), (), ()): JL[i] for i in range(n)}
    Qs = Tinv([Q] + [{} for _ in range(N)], special)
    for j in range(1, N + 1):
        # number of denominators (rho not counted) <= 2(j-1)
        md = max([len(k[2]) for k in Qs[j]], default=0); assert md <= 2 * (j - 1), ('Q_j', j, md)
    # check special against the bracket
    v = [rng.randrange(1, P) for _ in range(n)]; w = [rng.randrange(1, P) for _ in range(n)]
    for j in range(1, N + 1): ok &= evalf(bracket(Q, chis[j - 1], n), v, w, JL, n) == evalf(special(j), v, w, JL, n)
    TW = Tinv([{}] + Ws)
    # coefficients of eta^i in {Qt,h}
    maxZ = []
    for i in range(1, N + 1):
        s = 0
        for j in range(0, i + 1): s = (s + evalf(bracket(Qs[j], hs[i - j], n), v, w, JL, n)) % P
        t = evalf(TW[i], v, w, JL, n); ok &= s == t; maxZ.append((s != 0, len(TW[i]), max([len(k[2]) for k in TW[i]], default=0)))
    # denominators in {Q_j,h_{i-j}}, i>N, j>=1 : <= 2i-3
    for j in range(1, N + 1):
        for l in range(1, N + 2):
            br = bracket(Qs[j], hs[l], n) if len(Qs[j]) * len(hs[l]) < 60000 else {}
            md = max([len(k[2]) for k in br], default=0); assert md <= 2 * (j + l) - 3, ('rem', j, l, md)
    if verbose: print(f'modes {modes} N={N} seed={seed}: identity {"OK" if ok else "FAILS"}; #terms chi_j {[len(c) for c in chis]}, kinds n/f {sum(1 for x in kind.values() if x=="n")}/{sum(1 for x in kind.values() if x=="f")}; (Z_i != 0, #terms, max denominators) {maxZ}', flush=True)
    return ok

if __name__ == '__main__':
    print('prime', P)
    good = True
    for seed in range(6): good &= test([0, 1, 2, 3, 4, 5, 6], 2, seed, nsext=8, maxh2=5)
    for seed in range(6): good &= test([-3, -1, 0, 1, 2, 3, 4], 2, 100 + seed, nsext=8, maxh2=5)
    for seed in range(4): good &= test([0, 1, 3, 4, 5, 6], 3, 200 + seed, nsext=3, maxh2=2)
    print('ALL OK' if good else 'FAILURE')

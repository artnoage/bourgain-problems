#!/usr/bin/env python3
"""Outside check (auditor's own code, written before looking at the author's scripts).

Function level version of Section 3 of INDEPENDENT-PROOF.md, exact arithmetic mod a prime p = 1 mod 4.
 (A) run the steps (3.2),(3.3) literally with exp(X) applied to H = N+Q+zeta P, test Lemma 3.1 after each step;
 (B) K_j=(Phi z_j)|_0, U_j=(Phi u_j)|_0 : test identity 1 of Prop. 3.5;
 (C) independent test of U: put v = omega+U (formal series with numbers as coefficients), compute the Birkhoff
     normal form h(I) of sum v_j|z_j|^2 + zeta P by an ordinary Lie series in polynomials of z, zbar, and test
     that dh/dI_j (I=a^2) = omega_j up to the order computed.  (Same torus, other algorithm.)
"""
import sys, random, itertools, time
from collections import defaultdict

p = 10**18 + 9
def inv(a): return pow(a % p, p - 2, p)
# sqrt(-1)
g = 2
while True:
    im = pow(g, (p - 1) // 4, p)
    if im * im % p == p - 1: break
    g += 1

random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
model = sys.argv[3] if len(sys.argv) > 3 else "A"
S = 2 if model in ("A", "B") else 3
Dmax = Nmax + 1

rnd = lambda: random.randrange(2, p - 2)
a = [rnd() for _ in range(S)]
a2 = [x * x % p for x in a]
ia2 = [inv(x) for x in a2]
om = [rnd() for _ in range(S)]
half = inv(2)
def binom_half(num, n):
    """coefficient of y^n in (1+y)^{num/2}"""
    r = 1; al = num * half % p
    for i in range(n): r = r * ((al - i) % p) % p * inv(i + 1) % p
    return r

# real polynomial P : dict (alpha,beta)->coef  (z^alpha zbar^beta), symmetric under exchange with conj coef.
# "conjugation" mod p: real coefficients (no i) -> P real iff c[(al,be)] == c[(be,al)].
def sym(d):
    r = defaultdict(int)
    for (al, be), c in d.items():
        r[(al, be)] = (r[(al, be)] + c) % p
        r[(be, al)] = (r[(be, al)] + c) % p
    return dict(r)
if model == "A":   # non gauge invariant, degree 4
    P = sym({((2,0),(1,1)): rnd(), ((3,0),(0,1)): rnd(), ((1,1),(0,2)): rnd(), ((2,1),(0,1)): rnd(), ((1,0),(1,2)): rnd(), ((2,0),(2,0)): rnd()})
elif model == "B":   # degrees 4,5,6
    P = sym({((2,0),(1,1)): rnd(), ((3,0),(0,2)): rnd(), ((1,1),(2,2)): rnd(), ((0,1),(4,0)): rnd()})
else:   # three sites, chain
    P = sym({((2,0,0),(1,1,0)): rnd(), ((0,2,0),(0,1,1)): rnd(), ((1,1,0),(0,1,1)): rnd(), ((0,1,2),(1,0,0)): rnd()})

zero = (0,) * S
def e(j): return tuple(1 if i == j else 0 for i in range(S))
def add(x, y): return tuple(i + j for i, j in zip(x, y))
def deg(key): return sum(key[1]) + sum(key[2])

# element: list of dicts, index = order in zeta; key=(k,m,q)
def new(): return [defaultdict(int) for _ in range(Nmax + 1)]
def clean(f):
    out = new()
    for n in range(Nmax + 1):
        for key, c in f[n].items():
            c %= p
            if c and deg(key) <= Dmax - n: out[n][key] = c
    return out
def lin(*terms):
    out = new()
    for co, f in terms:
        for n in range(Nmax + 1):
            for key, c in f[n].items(): out[n][key] = (out[n][key] + co * c) % p
    return clean(out)
def mul(f, h):
    out = new()
    for n1 in range(Nmax + 1):
        if not f[n1]: continue
        for n2 in range(Nmax + 1 - n1):
            if not h[n2]: continue
            o = out[n1 + n2]; L = Dmax - n1 - n2
            for (k, m, q), c in f[n1].items():
                d1 = sum(m) + sum(q)
                for (k2, m2, q2), c2 in h[n2].items():
                    if d1 + sum(m2) + sum(q2) <= L:
                        key = (add(k, k2), add(m, m2), add(q, q2)); o[key] = (o[key] + c * c2) % p
    return clean(out)
def bracket(f, h):
    out = new()
    for n1 in range(Nmax + 1):
        if not f[n1]: continue
        for n2 in range(Nmax + 1 - n1):
            if not h[n2]: continue
            o = out[n1 + n2]; L = Dmax - n1 - n2 + 1
            for (k, m, q), c in f[n1].items():
                d1 = sum(m) + sum(q)
                for (k2, m2, q2), c2 in h[n2].items():
                    if d1 + sum(m2) + sum(q2) > L: continue
                    cc = None
                    for j in range(S):
                        w = k[j] * m2[j] - m[j] * k2[j]
                        if w:
                            if cc is None:
                                cc = c * c2 % p * im % p; kk = add(k, k2); qq = add(q, q2); mm = add(m, m2)
                            mj = mm[:j] + (mm[j] - 1,) + mm[j + 1:]
                            key = (kk, mj, qq); o[key] = (o[key] + cc * w % p * ia2[j]) % p
    return clean(out)
def DE(E, f):
    out = new()
    for n1 in range(Nmax + 1):
        for (k, m, q), c in E[n1].items():
            assert k == zero and sum(m) == 1
            j = m.index(1)
            for n2 in range(Nmax + 1 - n1):
                o = out[n1 + n2]
                for (k2, m2, q2), c2 in f[n2].items():
                    if q2[j]:
                        qq = add(q, q2); qq = qq[:j] + (qq[j] - 1,) + qq[j + 1:]
                        key = (k2, m2, qq); o[key] = (o[key] + c * c2 % p * q2[j] % p * ia2[j]) % p
    return clean(out)
def filt(f, pred):
    out = new()
    for n in range(Nmax + 1):
        for key, c in f[n].items():
            if pred(n, *key): out[n][key] = c
    return out
def Linv(f):
    out = new()
    for n in range(Nmax + 1):
        for (k, m, q), c in f[n].items():
            assert k != zero
            out[n][(k, m, q)] = c * inv(im * sum(ki * oi for ki, oi in zip(k, om))) % p
    return out

def z_el(j, conj):   # z_j = a_j (1+y_j)^{1/2} e^{-+ i theta_j}
    f = new(); s = 1 if conj else -1
    for n in range(Dmax + 1):
        f[0][(tuple(s * x for x in e(j)), tuple(n * x for x in e(j)), zero)] = a[j] * binom_half(1, n) % p
    return f
def u_el(j):
    f = new(); f[0][(zero, zero, e(j))] = 1; return f
def P_el():
    f = new()
    for (al, be), c in P.items():
        k = tuple(b - x for x, b in zip(al, be)); s = add(al, be)
        co = c
        for j in range(S): co = co * pow(a[j], s[j], p) % p
        for m in itertools.product(range(Dmax), repeat=S):
            if sum(m) <= Dmax - 1:
                cc = co
                for j in range(S): cc = cc * binom_half(s[j], m[j]) % p
                f[1][(k, m, zero)] = (f[1][(k, m, zero)] + cc) % p
    return clean(f)

Nn = new(); Q = new()
for j in range(S):
    Nn[0][(zero, e(j), zero)] = om[j] * a2[j] % p
    Q[0][(zero, e(j), e(j))] = a2[j]
H = lin((1, Nn), (1, Q), (1, P_el()))
Z = [z_el(j, False) for j in range(S)]; Zb = [z_el(j, True) for j in range(S)]; U = [u_el(j) for j in range(S)]

inU = lambda n, k, m, q: k == zero and sum(m) == 0
nu = 0; t0 = time.time()
while 2**nu <= Nmax:
    lo, hi = 2**nu, 2**(nu + 1)
    blk = lambda n: lo <= n < hi
    GP = lin((1, H), (-1, Nn), (-1, Q)); GP = filt(GP, lambda n, k, m, q: not inU(n, k, m, q))
    Pp = filt(GP, lambda n, k, m, q: sum(m) + sum(q) <= 1); G = filt(GP, lambda n, k, m, q: sum(m) + sum(q) >= 2)
    assert all(not Pp[n] for n in range(min(lo, Nmax + 1))), "I1 fails"
    assert all(not any(k == zero and sum(m) == 1 and sum(q) == 1 for (k, m, q) in G[n]) for n in range(min(lo, Nmax + 1))), "I2 fails"
    R0 = filt(Pp, lambda n, k, m, q: blk(n) and k != zero and sum(m) + sum(q) == 0)
    F0 = Linv(R0)
    d1 = lambda n, k, m, q: sum(m) + sum(q) == 1
    E1s = filt(lin((1, filt(Pp, d1)), (1, bracket(Q, F0)), (1, filt(bracket(G, F0), d1))), lambda n, k, m, q: blk(n))
    E1 = filt(E1s, lambda n, k, m, q: k == zero and sum(m) == 1 and sum(q) == 0)
    R1 = filt(lin((1, E1s), (-1, filt(DE(E1, G), d1))), lambda n, k, m, q: blk(n) and k != zero)
    F1 = Linv(R1); F = lin((1, F0), (1, F1))
    E2 = filt(lin((1, G), (1, bracket(G, F)), (-1, DE(E1, G))), lambda n, k, m, q: blk(n) and k == zero and sum(m) == 1 and sum(q) == 1)
    E = lin((1, E1), (1, E2))
    X = lambda f: lin((1, bracket(f, F)), (-1, DE(E, f)))
    def expX(f):
        tot = f; cur = f; r = 1
        while any(cur[n] for n in range(Nmax + 1)):
            cur = X(cur); cur = lin((inv(r), cur)); tot = lin((1, tot), (1, cur)); r += 1
        return tot
    H = expX(H); Z = [expX(f) for f in Z]; Zb = [expX(f) for f in Zb]; U = [expX(f) for f in U]
    # Lemma 3.1
    bad1 = [n for n in range(min(hi, Nmax + 1)) for (k, m, q) in H[n]
            if not inU(n, k, m, q) and sum(m) + sum(q) <= 1 and not (n == 0)]
    bad2 = [n for n in range(1, min(hi, Nmax + 1)) for (k, m, q) in H[n] if k == zero and sum(m) == 1 and sum(q) == 1]
    print(f"step nu={nu}: terms in F {sum(len(x) for x in F)}, E1 {sum(len(x) for x in E1)}, E2 {sum(len(x) for x in E2)};"
          f" Lemma 3.1 (I1) violations {len(bad1)}, (I2) violations {len(bad2)}  [{time.time()-t0:.1f}s]")
    nu += 1

at0 = lambda f: [{k: c for (k, m, q), c in f[n].items() if sum(m) + sum(q) == 0} for n in range(Nmax + 1)]
K = [at0(f) for f in Z]; Kb = [at0(f) for f in Zb]; U0 = [at0(f) for f in U]
for j in range(S):
    for n in range(Nmax + 1): assert all(k == zero for k in U0[j][n]), "U depends on theta"
Un = [[U0[j][n].get(zero, 0) for n in range(Nmax + 1)] for j in range(S)]
# reality of K: Kb is obtained from K by k->-k and conj of coefficient.  Here i -> -i is not visible mod p; test via equation for both.

# ---------- (B) identity 1 ----------
def smul(f, h):
    out = [defaultdict(int) for _ in range(Nmax + 1)]
    for n1 in range(Nmax + 1):
        for n2 in range(Nmax + 1 - n1):
            for k, c in f[n1].items():
                for k2, c2 in h[n2].items():
                    kk = add(k, k2); out[n1 + n2][kk] = (out[n1 + n2][kk] + c * c2) % p
    return out
one = [defaultdict(int) for _ in range(Nmax + 1)]; one[0][zero] = 1
def spow(f, r):
    out = one
    for _ in range(r): out = smul(out, f)
    return out
def dP(j, conj):   # dP/d zbar_j (conj=True) or dP/dz_j evaluated on K
    out = [defaultdict(int) for _ in range(Nmax + 1)]
    for (al, be), c in P.items():
        r = be[j] if conj else al[j]
        if r == 0: continue
        t = one
        for l in range(S):
            t = smul(t, spow(K[l], al[l] - (0 if conj or l != j else 1)))
            t = smul(t, spow(Kb[l], be[l] - (1 if conj and l == j else 0)))
        for n in range(Nmax + 1):
            for k, x in t[n].items(): out[n][k] = (out[n][k] + c * r * x) % p
    return out
viol = 0
for j in range(S):
    for sgn, KK, conj in ((-1, K, True), (1, Kb, False)):
        d = dP(j, conj)
        for n in range(Nmax + 1):
            res = defaultdict(int)
            for k, c in KK[j][n].items():
                res[k] += im * sum(x * y for x, y in zip(k, om)) * c - sgn * im * om[j] * c
            for n1 in range(n + 1):
                for k, c in KK[j][n - n1].items(): res[k] -= sgn * im * Un[j][n1] * c
            if n >= 1:
                for k, c in d[n - 1].items(): res[k] -= sgn * im * c
            viol += sum(1 for c in res.values() if c % p)
print("identity 1 of Prop 3.5 for z and zbar, all orders <=", Nmax, ": violations", viol)

# ---------- (C) Birkhoff normal form ----------
# polynomials: list over n of dict (alpha,beta)->coef ; bracket with {z_j,H}=-i dH/dzbar_j : {f,g} = -i sum (f_z g_zb - f_zb g_z)
def pbr(f, h):
    out = [defaultdict(int) for _ in range(Nmax + 1)]
    for n1 in range(Nmax + 1):
        for n2 in range(Nmax + 1 - n1):
            o = out[n1 + n2]
            for (al, be), c in f[n1].items():
                for (al2, be2), c2 in h[n2].items():
                    cc = None
                    for j in range(S):
                        w = al[j] * be2[j] - be[j] * al2[j]
                        if w:
                            if cc is None: cc = (-im) * c % p * c2 % p; A = add(al, al2); B = add(be, be2)
                            key = (A[:j] + (A[j] - 1,) + A[j + 1:], B[:j] + (B[j] - 1,) + B[j + 1:]); o[key] = (o[key] + cc * w) % p
    return [{k: c for k, c in x.items() if c} for x in out]
HH = [defaultdict(int) for _ in range(Nmax + 1)]
for j in range(S):
    HH[0][(e(j), e(j))] = om[j]
    for n in range(1, Nmax + 1): HH[n][(e(j), e(j))] = Un[j][n]
for key, c in P.items(): HH[1][key] = (HH[1][key] + c) % p
HH = [dict(x) for x in HH]
for n in range(1, Nmax + 1):
    chi = [dict() for _ in range(Nmax + 1)]
    for (al, be), c in HH[n].items():
        if al != be:
            # {H0, z^al zb^be} = -i * sum om_j (be_j - al_j)... computed by the bracket: {|z_j|^2, z_j} = +i z_j
            lam = im * sum(o * (x - y) for o, x, y in zip(om, al, be)) % p
            chi[n][(al, be)] = (-c) * inv(lam) % p     # {H0,chi} = -(nonresonant part)
    # exp(ad chi): f -> f + {f,chi} + ...
    cur = HH; tot = [dict(x) for x in HH]; r = 1
    while any(cur):
        cur = pbr(cur, chi); iv = inv(r); cur = [{k: c * iv % p for k, c in x.items()} for x in cur]
        for m in range(Nmax + 1):
            for k, c in cur[m].items(): tot[m][k] = (tot[m].get(k, 0) + c) % p
        r += 1
    HH = [{k: c for k, c in x.items() if c} for x in tot]
    assert all(al == be for (al, be) in HH[n]), "normal form step failed"
bad = 0
for n in range(1, Nmax + 1):
    for j in range(S):
        s = 0
        for (al, be), c in HH[n].items():
            if al[j]:
                t = c * al[j] % p
                for l in range(S): t = t * pow(a2[l], al[l] - (1 if l == j else 0), p) % p
                s = (s + t) % p
        if s: bad += 1
print("Birkhoff test: d h_n/dI_j at I=a^2 with v=omega+U : nonzero values", bad, "of", S * Nmax, f"  [{time.time()-t0:.1f}s]")
print("U_n nonzero:", [[int(x != 0) for x in Un[j]] for j in range(S)])

# homogeneity of U_n in omega: degree 1-n exactly (scaling) is tested by the caller through rerun with scaled omega
if len(sys.argv) > 4: print("U", Un)

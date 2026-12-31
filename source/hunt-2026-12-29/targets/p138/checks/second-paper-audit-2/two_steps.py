"""Follow all monomials of the five mode system |n|<=2, f(y)=y+y^2, through the steps -1, 0, 1 with numbers.
lambda_0 = 2000, theta = 1/100 (all numbers are kept as mpf with huge exponents).  Leading orders of the Lie series only.
Series in the frame (i,xi): {(k,m): real coefficient}.  Generating functions are  F = i F'  with real F'."""
import random, sys
from mpmath import mp, mpf, exp, log
from collections import defaultdict
import normalform5 as nf
mp.dps = 60
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
lam0 = mpf(sys.argv[1]) if len(sys.argv) > 1 else mpf(2000)
th = mpf(1) / 100
modes = nf.modes; nm = nf.nm
lam = [lam0 + mpf(abs(n)) ** th if n else lam0 for n in modes]
a = [exp(-2 * l) for l in lam]
S_ = mpf(10) ** -5
ell = lambda i: lam0 if i == -1 else mpf('1.01') ** i * lam0
sg = lambda i: S_ * (2 - mpf(1) / (i + 1))
phi = lambda x: min(mpf(2) / 5 * x, mpf(11) / 30 + x / 30, mpf(11) / 20)
eta = lambda i, l: ell(i) * phi(l / ell(i)) + sg(i) * min(l, mpf('5.5') * ell(i))
R = lambda i: [2 * exp(-mpf('0.8') * lam0)] * nm if i == -1 else [exp(-2 * eta(i, l)) for l in lam]
tau = lambda i: [mpf(0)] * nm if i == -1 else [mpf('1.06') * ell(i) - 2 * eta(i, l) for l in lam]
zeta = [mp.sqrt(40 * (1 + abs(n)) * l * x) for n, l, x in zip(modes, lam, a)]
Z = (0,) * nm

def add(p, q, f=1):
    r = defaultdict(mpf, p)
    for K, c in q.items(): r[K] += f * c
    return {K: c for K, c in r.items() if c != 0}
from math import comb
def order(K): return sum(abs(x) for x in K[0]) + 2 * sum(K[1])

def bracketF(G, F, xi, maxord):
    """{G, iF'} for series in the frame with J_n = I_n - xi_n"""
    out = defaultdict(mpf)
    for (k, m), g in G.items():
        for (k2, m2), f in F.items():
            if order((k, m)) + order((k2, m2)) - 2 * 1 > maxord + 12: continue
            kk = tuple(x + y for x, y in zip(k, k2)); mm = [x + y for x, y in zip(m, m2)]
            c = [(abs(x) + abs(y) - abs(x + y)) // 2 for x, y in zip(k, k2)]
            for n in range(nm):
                # terms from mode n:  i[ k2 m J^{m-1} - k m2 J^{m2-1} ] I^c  +  i sgn(k) k k2 J^{..} I^{c-1} (opposite signs)
                pieces = []
                co = k2[n] * m[n] - k[n] * m2[n]
                if co: pieces.append((co, mm[n] - 1, c[n]))
                if k[n] * k2[n] < 0: pieces.append(((1 if k[n] > 0 else -1) * k[n] * k2[n], mm[n], c[n] - 1))
                for (co, mJ, cI) in pieces:
                    # overall factor i * i = -1
                    terms = {(): -g * f * co}
                    for j in range(nm):
                        e = cI if j == n else c[j]; m0 = mJ if j == n else mm[j]
                        new = defaultdict(mpf)
                        for t, d in terms.items():
                            for r in range(e + 1):
                                x = d * comb(e, r) * (xi[j] ** (e - r) if e > r else 1)
                                if x != 0: new[t + (m0 + r,)] += x
                        terms = new
                    for t, d in terms.items():
                        if sum(abs(x) for x in kk) + 2 * sum(t) <= maxord: out[(kk, t)] += d
    return {K: v for K, v in out.items() if v != 0}

def reframe(P, xi):
    out = defaultdict(mpf)
    for (k, m), c in P.items():
        terms = {(): c}
        for j in range(nm):
            new = defaultdict(mpf)
            for t, d in terms.items():
                for r in range(m[j] + 1):
                    x = d * comb(m[j], r) * (xi[j] ** (m[j] - r) if m[j] > r else 1)
                    if x != 0: new[t + (r,)] += x
            terms = new
        for t, d in terms.items(): out[(k, t)] += d
    return dict(out)

def from_nf(p):
    return {(tuple(x - y for x, y in zip(A, B)), tuple(min(x, y) for x, y in zip(A, B))): mpf(c.numerator) / c.denominator for (A, B), c in p.items()}

def norm_log(P, i, t_i, R_i, nsamp=300, zero_ok=False):
    """log of max over nu and over sampled y in Y_i of D_i [P]^nu(y)"""
    if not P: return None
    best = mpf('-inf')
    for s in range(nsamp):
        w = [random.expovariate(1) ** 2 for _ in range(nm)]
        if s < nm: w = [1 if j == s else 0 for j in range(nm)]
        tot = sum(w); y = [max(zeta[j] if i >= 0 else 0, x / tot * R_i[j] * mpf('0.99')) for j, x in enumerate(w)]
        for nu in range(nm):
            val = mpf(0)
            for (k, m), c in P.items():
                S = [abs(x) + 2 * z for x, z in zip(k, m)]
                if sum(S) == 0: continue
                wt = 1 + abs(modes[nu]) if (k[nu], m[nu]) == (0, 1) else 1
                base = abs(c) * wt
                for j in range(nm):
                    if m[j]: base *= exp(-2 * t_i[j] * m[j])
                for n in range(nm):
                    if S[n]:
                        pr = base * R_i[n] * S[n]
                        for j in range(nm):
                            e = S[j] - (1 if j == n else 0)
                            if e: pr *= y[j] ** e
                        val += pr
            best = max(best, val)
    return log(best)

# ---- step -1 -------------------------------------------------------------------------------------------------
from fractions import Fraction as Fr
V4, V6, Q, F, R6, P06 = nf.step_minus1(1, 1, Fr(0))       # kappa ~ exp(-2 lam0) is irrelevant for the coefficients
R8 = nf.add(nf.add(nf.br(V6, F), nf.br(nf.br(V4, F), F), Fr(1, 2)), nf.br(nf.br(Q, F), F), Fr(-1, 6))
P0full = nf.add(P06, R8)
S0 = from_nf(P0full)
Zm1 = {K: v for K, v in S0.items() if K[0] == Z}; P0 = {K: v for K, v in S0.items() if K[0] != Z}
print('step -1:  log||P_{-1}||/lam0 =', mp.nstr(norm_log(from_nf(nf.add(V4, V6)), -1, tau(-1), R(-1)) / lam0, 7), '(3.2 expected)',
      '; log||R_{-1}+P#||/lam0 =', mp.nstr(norm_log(S0, -1, tau(-1), R(-1)) / lam0, 7), '(-4.8 expected)')
# centre: typical actions
X = [random.expovariate(1) for _ in range(nm)]
xi = [mpf(x) * y for x, y in zip(X, a)]
print('I_n/a_n =', [round(x, 3) for x in X])
P0f = reframe(P0, xi)
print('step 0:   log||P_0||_0/l_0 =', mp.nstr(norm_log(P0f, 0, tau(0), R(0)) / ell(0), 7), ' bound -4.4')
# frequencies: delta omega (without n^2) as series in J:   -b J_l - b xi_l + dZ/dI_l
def dI(Zs, l): return {(K[0], tuple(x - (1 if j == l else 0) for j, x in enumerate(K[1]))): v * K[1][l] for K, v in Zs.items() if K[1][l] > 0}
def domega(Zlist, xi):
    om = []
    for l in range(nm):
        s = {(Z, tuple(1 if j == l else 0 for j in range(nm))): mpf(-1), (Z, Z): -xi[l]}
        for Zs in Zlist: s = add(s, dI(Zs, l))
        om.append(s)
    return om
Zm1f = reframe(Zm1, xi)
om0 = domega([Zm1f], xi)

def smul(A, B, maxm):
    out = defaultdict(mpf)
    for (k, m), c in A.items():
        for (k2, m2), d in B.items():
            t = tuple(x + y for x, y in zip(m, m2))
            if sum(t) <= maxm: out[(tuple(x + y for x, y in zip(k, k2)), t)] += c * d
    return dict(out)
def solveF(P, om, i, maxm=3):
    """F'_k = P_k/(k.omega), expanded in J up to total degree maxm; returns F', and the table of divisors"""
    byk = defaultdict(dict); D = {}
    for (k, m), c in P.items(): byk[k][(k, m)] = c
    Fp = {}
    for k, Pk in byk.items():
        kn2 = sum(x * n * n for x, n in zip(k, modes))
        s = {}
        for l in range(nm):
            if k[l]: s = add(s, om[l], k[l])
        d0 = kn2 + s.pop((Z, Z), mpf(0)); D[k] = d0
        # 1/(d0+g) = 1/d0 sum (-g/d0)^j
        inv = {(Z, Z): 1 / d0}; pw = {(Z, Z): 1 / d0}
        for j in range(1, maxm + 1):
            pw = {K: -v / d0 for K, v in smul(pw, s, maxm).items()}; inv = add(inv, pw)
        Fp = add(Fp, smul(Pk, inv, maxm))
    return Fp, D
F0, D0 = solveF(P0f, om0, 0)
kst = nf.kst
print('step 0:   resonant k* =', kst, ' P_{0,k*} =', mp.nstr(P0[(kst, Z)], 6), ' log D(k*)/l_0 =', mp.nstr(log(abs(D0[kst])) / ell(0), 8), '(threshold -2.06)')
low = min((abs(v), k) for k, v in D0.items()); print('          smallest divisor belongs to k =', low[1], ' number of k:', len(D0),
      ' with k.n^2=0:', [k for k in D0 if sum(x * n * n for x, n in zip(k, modes)) == 0])
print('          log||F_0||~/l_0 =', mp.nstr(norm_log(F0, 0, tau(0), R(0)) / ell(0), 7), ' bound -2.339')

def typical_rates(Fp, i, xi, label):
    """bounds for |dI_n/ds|/a_n and |dE/ds| at typical points: majorant at y* = zeta"""
    t_i = tau(i)
    dI_ = [mpf(0)] * nm; dE = mpf(0); dEtriv = mpf(0)
    for (k, m), c in Fp.items():
        val = abs(c)
        for j in range(nm):
            e = abs(k[j]) + 2 * m[j]
            if e: val *= zeta[j] ** e * exp(-2 * t_i[j] * m[j])
        for j in range(nm): dI_[j] += abs(k[j]) * val / a[j]
        dE += abs(sum(x / y for x, y in zip(k, a))) * val
    print(f'          {label}: log(|dI_n/ds|/a_n)/l =', [mp.nstr(log(x) / ell(i), 6) for x in dI_], ' log|dE/ds|/l =', mp.nstr(log(dE) / ell(i), 6),
          '; bounds: inner', [mp.nstr((-2 * t - mpf('0.2') * ell(i)) / ell(i), 5) for t in t_i], ' E: -0.1')
Fm1 = {K: mpf(c.numerator) / c.denominator for K, c in {(tuple(x - y for x, y in zip(A, B)), tuple(min(x, y) for x, y in zip(A, B))): c for (A, B), c in F.items()}.items()}
typical_rates(Fm1, -1, xi, 'F_{-1}')
typical_rates(F0, 0, xi, 'F_0   ')
# ---- step 0 -> 1 ---------------------------------------------------------------------------------------------
B1 = bracketF(P0f, F0, xi, 14)
R0 = {K: v / 2 for K, v in B1.items()}
print('step 0:   leading part of R_0: monomials', len(R0), ' log||R_0||_0/l_0 =', mp.nstr(norm_log(R0, 0, tau(0), R(0), 60) / ell(0), 7), ' bound -4.53')
Z0 = {K: v for K, v in R0.items() if K[0] == Z}; P1 = {K: v for K, v in R0.items() if K[0] != Z}
print('step 1:   log||P_1||_1/l_1 =', mp.nstr(norm_log(P1, 1, tau(1), R(1), 60) / ell(1), 7), ' bound -4.4')
om1 = domega([Zm1f, Z0], xi)
shift = max(abs(sum((v for K, v in dI(Z0, l).items() if K[1] == Z), mpf(0))) for l in range(nm))
print('          max_l |d Z^(0)/dI_l (xi,0)|: log/l_0 =', mp.nstr(log(shift) / ell(0), 7), ' bound -2.32')
P1small = {K: v for K, v in P1.items() if sum(K[1]) <= 2}
F1, D1 = solveF(P1small, om1, 1, 2)
print('          D(k*) at step 1: log/l_1 =', mp.nstr(log(abs(D1[kst])) / ell(1), 8) if kst in D1 else None, '; smallest divisor: log/l_1 =', mp.nstr(log(min(abs(v) for v in D1.values())) / ell(1), 8), '(threshold -2.06), number of k:', len(D1),
      ' resonant k:', [k for k in D1 if sum(x * n * n for x, n in zip(k, modes)) == 0])
print('          log||F_1||~/l_1 =', mp.nstr(norm_log(F1, 1, tau(1), R(1), 40) / ell(1), 7), ' bound -2.339')
typical_rates(F1, 1, xi, 'F_1   ')

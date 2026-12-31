"""Programs for Section 3: cells, function P, Lemma 3.1, Lemma 3.2, (N1)-(N3), formulas of the proof of Prop. 3.3, Lemma 3.5."""
import numpy as np, math, itertools, sys
from fractions import Fraction as F
from mpmath import mp, mpf
rng = np.random.default_rng(3)

# ---------------- systems of cells ----------------
def q_pte(t): return {**{t + a: 1 for a in (0, 4, 7, 11)}, **{t + b: -1 for b in (1, 2, 9, 10)}}
def pte(c):
    D = {n: 2 * s for n, s in q_pte(24 * c + 1).items()}; Y = {n: 2 * s for n, s in q_pte(24 * c + 13).items()}
    k = c + 1; nu = 0
    while k % 2 == 0: k //= 2; nu += 1
    return D, Y, 24 * c + 4, c + 2 ** (nu + 1)
def nls(c):   # as in Section 5: same cells
    return pte(c)
tm = lambda a: (-1) ** bin(a).count("1")
def tm_numbers(J):
    r = []; s = [0]
    for j in range(J + 1):
        la2 = (j + 1).bit_length() - 1           # floor(log2(j+1)); floor(la/2) needs floor(log2/2)
        # floor(0.5*log2(j+1)) = largest r with 4^r <= j+1
        rr = 0
        while 4 ** (rr + 1) <= j + 1: rr += 1
        r.append(max(5, rr)); s.append(s[-1] + 2 * 2 ** (r[-1] + 1) + 1)
    return r, s
r_, s_ = tm_numbers(20000)
def tmc(j):
    be = 2 ** (r_[j] + 1); n = lambda i: 2 * i + 1
    return ({n(s_[j] + a): 2 * tm(a) for a in range(be)}, {n(s_[j] + be + a): 2 * tm(a) for a in range(be)}, n(s_[j] + 2 * be), j + 1)

# (C1), (C2)
used = set(); plus = set()
for c in range(3000):
    D, Y, b, cp = pte(c)
    assert len(D) == len(Y) == 8 and set(D.values()) == {2, -2} == set(Y.values())
    S = set(D) | set(Y) | {b}; assert len(S) == 17 and not (S & used); used |= S
    assert min(S) == 24 * c + 1 and max(S) == 24 * c + 24
    for k in range(4): assert sum(n ** k * s for n, s in D.items()) == 0 == sum(n ** k * s for n, s in Y.items())
    assert sum(n ** 4 * s for n, s in D.items()) == 1440
    assert cp > c and cp not in plus; plus.add(cp)
    assert sorted(n - 24 * c for n in D) == [1, 2, 3, 5, 8, 10, 11, 12] and sorted(n - 24 * c for n in Y) == [13, 14, 15, 17, 20, 22, 23, 24] and b == 24 * c + 4
starts = [c for c in range(3000) if c not in plus]
assert starts == [2 ** nu - 1 for nu in range(12) if 2 ** nu - 1 < 3000], starts
print("PTE cells: (C1), (C2) and the chains hold for 0<=c<3000; chain starts", starts)
used = set()
for j in list(range(0, 40)) + [4093, 4094, 4095, 4096, 16382, 16383, 16384]:
    D, Y, b, jp = tmc(j); be = 2 ** (r_[j] + 1)
    S = set(D) | set(Y) | {b}; assert len(S) == 2 * be + 1 and not (S & used); used |= S
    assert min(S) == 2 * s_[j] + 1 and max(S) == 2 * s_[j + 1] - 1
    for k in range(r_[j] + 1): assert sum(n ** k * s for n, s in D.items()) == 0 == sum(n ** k * s for n, s in Y.items())
    assert sum(n ** (r_[j] + 1) * s for n, s in D.items()) != 0
    assert sum(s * s for s in D.values()) == 4 * be
print("Thue-Morse cells: (C1), (C2), (3.13) hold for the tested j; r_4094, r_4095 =", r_[4094], r_[4095], " beta_4095=", 2 ** (r_[4095] + 1))
for j in range(20000):
    be = 2 ** (r_[j] + 1)
    assert be ** 2 >= j + 1 and be ** 2 <= 4096 * (j + 1) and 64 <= be and be ** 2 <= 4096 * (j + 1)
    if j: assert 129 * j <= s_[j] and s_[j] ** 2 <= 129 ** 2 * j ** 3
    if j < 4095: assert be == 64 and s_[j] == 129 * j
s_arr = np.array(s_[:20001], float)
mono = np.all(np.diff(s_arr[1:] / np.arange(1, 20001)) >= -1e-9); assert mono
lam = np.log2(np.arange(20000) + 1.0); rho = 2 ** (-lam ** 2 / 8)
assert np.all(rho[:1000] >= 2.0 ** (-np.arange(1000)))
worst = 0
for j in range(1, 20000):
    th = 1 / (4 * lam[j]); jp = max(np.searchsorted(s_arr, (1 - th) * s_arr[j], side="right") - 1, 0)   # smallest j' with s_{j'+1}>(1-th)s_j
    assert s_arr[jp + 1] > (1 - th) * s_arr[j] and (jp == 0 or s_arr[jp] <= (1 - th) * s_arr[j])
    worst = max(worst, rho[jp] / rho[j])
print("(N1), (N2), (N3) hold for j<20000; max rho_j'/rho_j in (N3) = %.4f (allowed 2, proof 2^(5/8)=%.4f)" % (worst, 2 ** .625))

# Lemma 3.2 (b)
mp.dps = 60
tight = 0
for r in range(0, 7):
    B = 2 ** (r + 1)
    for trial in range(30):
        x0 = mpf(float(rng.uniform(-5, 5))); h = mpf(float(rng.uniform(0.01, 1))); vr = h * B * mpf(float(rng.uniform(0.3, 6)))
        # g(x)=1/(x-p), pole at distance d>vr from the interval
        d = vr * mpf("1.05"); p = x0 + (B - 1) * h + d if trial % 2 else x0 - d
        if trial % 3 == 0: p = x0 + (B - 1) * h * mpf(float(rng.uniform(0, 1))) + 1j * d
        g = lambda x: 1 / (x - p); Mg = 1 / (d - vr)
        lhs = abs(sum(tm(a) * g(x0 + a * h) for a in range(B))); rhs = mpf(2) ** (r * (r + 1) // 2) * mp.factorial(r + 1) * (h / vr) ** (r + 1) * Mg
        assert lhs <= rhs; tight = max(tight, lhs / rhs)
print("Lemma 3.2(b): 210 tests with g=1/(x-p); max quotient %.3f" % tight)

# ---------------- P by its definition (3.2),(3.3) and by (3.5) ----------------
def sub(*terms):  # integer combination of vectors
    out = {}
    for co, v in terms:
        for n, s in v.items(): out[n] = out.get(n, 0) + co * s
    return {n: s for n, s in out.items() if s}
def zpow(z, k):
    p = 1 + 0j
    for n, s in k.items(): p *= (z.get(n, 0) if s > 0 else np.conj(z.get(n, 0))) ** abs(s)
    return p
IS = lambda z, v: np.prod([abs(z.get(n, 0)) ** 2 for n in v])
def P_def(z, cell, cs):
    tot = 0.0
    for c in cs:
        D, Y, b, cp = cell(c); D1, Y1, _, _ = cell(cp)
        R = IS(z, D) * IS(z, Y) * IS(z, Y1) * zpow(z, sub((1, Y1), (-1, Y))).real + IS(z, Y) * IS(z, Y1) * zpow(z, sub((1, Y1), (1, Y), (-1, D))).real \
            - .5 * IS(z, Y) ** 2 * zpow(z, sub((2, Y1), (-1, D))).real - .5 * IS(z, Y1) ** 2 * zpow(z, sub((1, D), (-2, Y))).real
        tot += zpow(z, sub((1, D), (-2, D1))).real + abs(z.get(b, 0)) ** 2 * zpow(z, Y1).real + R
    return -tot
def P_cos(z, cell, cs):
    ph = lambda v: sum(s * np.angle(z.get(n, 1)) for n, s in v.items()); tot = 0
    for c in cs:
        D, Y, b, cp = cell(c); D1, Y1, _, _ = cell(cp); d, y, d1, y1 = ph(D), ph(Y), ph(D1), ph(Y1)
        tot += IS(z, D) * IS(z, D1) ** 2 * np.cos(d - 2 * d1) + abs(z.get(b, 0)) ** 2 * IS(z, Y1) * np.cos(y1) \
            + IS(z, D) * IS(z, Y) ** 2 * IS(z, Y1) ** 2 * (1 - (1 - np.cos(y1 - y)) * (1 - np.cos(y1 + y - d)))
    return -tot
err = 0; scale = 0
for t in range(200):
    cs = range(0, 6); z = {n: (0.8 + 0.4 * rng.random()) * np.exp(2j * np.pi * rng.random()) for n in range(1, 24 * 20)}
    a, b = P_def(z, pte, cs), P_cos(z, pte, cs); err = max(err, abs(a - b) / (1 + abs(a)))
    al, be = rng.uniform(0, 6, 2); z2 = {n: x * np.exp(1j * (al + n * be)) for n, x in z.items()}
    err = max(err, abs(P_def(z2, pte, cs) - a) / (1 + abs(a)))
for t in range(5):
    z = {2 * i + 1: (0.95 + 0.1 * rng.random()) * np.exp(2j * np.pi * rng.random()) for i in range(0, 129 * 4)}
    a, b = P_def(z, tmc, range(3)), P_cos(z, tmc, range(3)); err = max(err, abs(a - b) / (1 + abs(a)))
    al, be = rng.uniform(0, 6, 2); z2 = {n: x * np.exp(1j * (al + n * be)) for n, x in z.items()}
    err = max(err, abs(P_def(z2, tmc, range(3)) - a) / (1 + abs(a)))
print("(3.2)=(3.5) and invariance (iii): max relative error %.1e" % err)

# (3.8): restriction to E, for chains nu=0,1,2 and m=1,2,3
err = 0
for nu in range(3):
    for m in (1, 2, 3):
        ch = [2 ** nu - 1]
        while len(ch) < m + 2: ch.append(pte(ch[-1])[3])
        D = [pte(c)[0] for c in ch]; Y = [pte(c)[1] for c in ch]; bm = pte(ch[m])[2]
        E = set().union(*[set(D[j]) for j in range(m + 1)], *[set(Y[j]) for j in range(m + 2)]) | {bm}
        assert len(E) == 8 * (2 * m + 3) + 1
        for t in range(20):
            z = {n: (0.8 + 0.4 * rng.random()) * np.exp(2j * np.pi * rng.random()) for n in E}
            full = P_def(z, pte, range(0, ch[-1] + 2))
            d = [sum(s * np.angle(z[n]) for n, s in D[j].items()) for j in range(m + 1)]; y = [sum(s * np.angle(z[n]) for n, s in Y[j].items()) for j in range(m + 2)]
            I = lambda v: IS(z, v)
            r = sum(I(D[j]) * I(D[j + 1]) ** 2 * np.cos(d[j] - 2 * d[j + 1]) for j in range(m)) + abs(z[bm]) ** 2 * I(Y[m + 1]) * np.cos(y[m + 1])
            r += sum(I(D[j]) * I(Y[j]) ** 2 * I(Y[j + 1]) ** 2 * (1 - (1 - np.cos(y[j + 1] - y[j])) * (1 - np.cos(y[j + 1] + y[j] - d[j]))) for j in range(m + 1))
            err = max(err, abs(full + r) / (1 + abs(r)))
print("(3.8): max relative error %.1e" % err)

# Lemma 3.1 (ii): d P/d v_{+-n} = g v_n + g' v_{-n} with bounded g: ratio |dP/dv_{+-n}| / |v|_(n) for v_n -> 0 and for random v
def grad_ratio(z, n, cs, h=1e-6):
    r = abs(z[n]); out = []
    for dirn in (1, 1j):
        hh = h * r / np.sqrt(2) * dirn; zp, zm = dict(z), dict(z); zp[n] += hh; zm[n] -= hh
        out.append((P_def(zp, pte, cs) - P_def(zm, pte, cs)) / (2 * h * r))
    return np.hypot(*out) / (np.sqrt(2) * r)
base = {n: (0.8 + 0.4 * rng.random()) * np.exp(2j * np.pi * rng.random()) for n in range(1, 24 * 8)}
for n in (1, 4, 13, 49, 61):
    row = []
    for sc in (1, 1e-1, 1e-2, 1e-4, 1e-6):
        z = dict(base); z[n] *= sc; row.append(grad_ratio(z, n, range(0, 4)))
    print("  mode", n, " |grad_n P|/|v|_(n) for |v|_(n) scaled by 1,.1,.01,1e-4,1e-6:", " ".join("%.3e" % x for x in row))

# ---------------- formulas in the proof of Prop. 3.3 ----------------
def ups(r):                                   # an odd C^2-like truncation: r on |r|<=1.1, bounded by 1.5
    a = abs(r); t = np.clip((a - 1.1) / 0.8, 0, 1); f = np.where(a <= 1.1, a, 1.1 + 0.8 * (t - t ** 3 + 0.5 * t ** 4)); return np.sign(r) * np.where(a > 1.9, 1.5, f)
xs = np.linspace(-4, 4, 100001); assert np.max(np.abs(ups(xs))) <= 1.5 + 1e-12
err = 0
for t in range(100):
    m = int(rng.integers(1, 5)); nu = int(rng.integers(0, 3)); ch = [2 ** nu - 1]
    while len(ch) < m + 2: ch.append(pte(ch[-1])[3])
    D = [pte(c)[0] for c in ch]; Y = [pte(c)[1] for c in ch]; bm = pte(ch[m])[2]
    ka, eps, q, rh = rng.uniform(0.7, 1.3), 1e-3, 48, 0.3; rj = [max(rh, 2.0 ** (-j)) for j in range(m + 2)]
    om = {n: rng.uniform(6, 12) for n in range(1, 24 * (ch[-1] + 1) + 1)}
    Pd, Py = rng.normal(size=m + 1) * 2, rng.normal(size=m + 2) * 2; Xd, Xy = rng.uniform(-9, 9, m + 1), rng.uniform(-9, 9, m + 2)
    def Jt(Pd, Py):
        J = {bm: rh}
        for j in range(m + 1): J.update({n: om[n] * rj[j] + s * rj[j] * float(ups(Pd[j] / rj[j])) for n, s in D[j].items()})
        for j in range(m + 2): J.update({n: om[n] * rj[j] + s * rj[j] * float(ups(Py[j] / rj[j])) for n, s in Y[j].items()})
        return J
    def PE(I, Xd, Xy):     # via angles: choose phi with D_j.phi=d_j, Y_j.phi=y_j
        z = {bm: np.sqrt(I[bm]) + 0j}
        for vec, x in list(zip(D[:m + 1], Xd)) + list(zip(Y, Xy)):
            for n, s in vec.items(): z[n] = np.sqrt(I[n]) * np.exp(1j * x * s / 32)     # sum s*s/32 = 8*4/32 = 1
        return P_def(z, pte, range(0, ch[-1] + 1))
    J = Jt(Pd, Py); J0 = Jt(0 * Pd, 0 * Py)
    for n in J:
        if n != bm:
            j = [i for i in range(m + 2) if n in D[i] or n in Y[i]][0]; assert 3 * rj[j] - 1e-12 <= J[n] <= 15 * rj[j] + 1e-12
    pr = lambda J, v: np.prod([J[n] for n in v])
    def UW(J):
        U = [eps / q * ka ** (8 + 16 - 2) * pr(J, D[j]) * pr(J, D[j + 1]) ** 2 for j in range(m)] + [eps / q * ka ** 7 * rh * pr(J, Y[m + 1])]
        W = [eps / q * ka ** (24 + 16 - 2) * pr(J, D[j]) * pr(J, Y[j]) ** 2 * pr(J, Y[j + 1]) ** 2 for j in range(m + 1)]; return np.array(U), np.array(W)
    U, W = UW(J); U0, W0 = UW(J0)
    e = np.array([Xd[j] - 2 * Xd[j + 1] for j in range(m)] + [Xy[m + 1]]); A = Xy[1:] - Xy[:-1]; B = Xy[1:] + Xy[:-1] - Xd
    V = np.sum(U * (1 - np.cos(e))) + np.sum(W * (1 - np.cos(A)) * (1 - np.cos(B)))
    lhs = -eps / (q * ka ** 2) * (PE({n: ka * x for n, x in J.items()}, Xd, Xy) - PE({n: ka * x for n, x in J0.items()}, 0 * Xd, 0 * Xy))
    rhs = np.sum(U - U0) + np.sum(W - W0) - V
    err = max(err, abs(lhs - rhs) / (np.sum(U) + np.sum(W)))
print("formulas for U_j, W_j, h, V in the proof of Prop. 3.3: max relative error %.1e" % err)

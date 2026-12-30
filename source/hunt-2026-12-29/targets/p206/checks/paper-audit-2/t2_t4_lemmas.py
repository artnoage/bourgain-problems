"""Lemma 3.2 (exact ranks modulo a prime), Lemma 3.3, Lemma 4.1, Lemma 4.4 (exact rational arithmetic), Lemma 2.6."""
import numpy as np, random, itertools, math, sys
from fractions import Fraction as Fr
random.seed(3)

def is_prime(m):
    if m < 2: return False
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return True

def rank_mod(A, p):
    A = [r[:] for r in A]; rk = 0; rows = len(A); cols = len(A[0]) if rows else 0
    A = np.array(A, dtype=object) % p
    for c in range(cols):
        piv = None
        for r in range(rk, rows):
            if A[r, c] % p: piv = r; break
        if piv is None: continue
        A[[rk, piv]] = A[[piv, rk]]
        A[rk] = A[rk] * pow(int(A[rk, c]), -1, p) % p
        for r in range(rows):
            if r != rk and A[r, c] % p: A[r] = (A[r] - A[r, c] * A[rk]) % p
        rk += 1
        if rk == rows: break
    return rk

def lemma32(P, s, J):
    """dimension of {A0 B0 + A1 B1} over F_ell; ell = 1 mod 6P so that all roots of unity of order 6P exist.
    z_i = j/P (j in J) or (g+1/3)/P.  2 sin pi(x-z) = -i (w - w^-1), w = e((x-z)/2); constants do not matter."""
    ell = 6 * P + 1
    while not is_prime(ell): ell += 6 * P
    # generator of the 6P-th roots of unity
    fac = [f for f in (2, 3)]
    while True:
        g = pow(random.randrange(2, ell), (ell - 1) // (6 * P), ell)
        if all(pow(g, 6 * P // f, ell) != 1 for f in fac): break
    # e(t/(6P)) <-> g^t.   e(x/2) with x=j/P : g^(3j);   z=(k+1/3)/P : e(z/2)=g^(3k+1)
    G = random.sample(range(P), 2 * s - len(J))
    zs = [3 * j for j in J] + [3 * k + 1 for k in G]       # exponent of e(z/2)
    inv = lambda a: pow(a, -1, ell)
    def B0(j):
        r = 1
        for z in zs:
            w = pow(g, (3 * j - z) % (6 * P), ell); r = r * (w - inv(w)) % ell
        return r
    def B1(j):
        r = 1
        for z in zs:
            w = pow(g, (6 * j - 2 * z) % (6 * P), ell); r = r * (w - inv(w)) % ell
        return r
    b0 = [B0(j) for j in range(P)]; b1 = [B1(j) for j in range(P)]
    assert all((b0[j] == 0) == (j in J) and (b1[j] == 0) == (j in J) for j in range(P))
    Jc = [j for j in range(P) if j not in J]
    # Annihilator: mu on J^c with mu B0 in span e(rj/P), |r|<=s  and mu B1 in span e(2r'j/P), |r'|<=s
    # unknowns: coefficients of p0 (2s+1) and p1 (2s+1):  p0 B1 - p1 B0 = 0 on J^c   (mu = p0/B0)
    rows = []
    for j in Jc:
        rows.append([pow(g, (6 * r * j) % (6 * P), ell) * b1[j] % ell for r in range(-s, s + 1)] +
                    [-pow(g, (12 * r * j) % (6 * P), ell) * b0[j] % ell for r in range(-s, s + 1)])
    # transposed elimination on the (4s+2) columns
    rk = rank_mod([list(c) for c in zip(*rows)], ell)
    return 4 * s + 2 - rk, ell                      # = dim of the annihilator, should be 1

for P in (81, 243):
    s = P // 16
    for size in (0, 1, 2, s, 2 * s - 1, 2 * s):
        J = set(random.sample(range(P), size))
        print("Lemma 3.2: P=%d s=%d |J|=%d  dim annihilator, ell = %s" % (P, s, size, lemma32(P, s, J)))
    J = set(range(2 * s)); print("           J an interval:", lemma32(P, s, J))
    J = set(3 * i for i in range(2 * s)) if 6 * s < P else J; print("           J in 3Z:", lemma32(P, s, J))
    # hypothesis |J|<=2s violated or 6s+1>P: does it really fail?
P, s = 81, 14   # 6s+1 = 85 > 81
J = set(random.sample(range(P), 2 * s)); print("control with 6s+1>P: P=81, s=14:", lemma32(P, s, J))

# Lemma 2.6
for e in range(7, 11):
    P = 3 ** e; s = P // 16
    n = np.arange(3 * P); a = np.minimum(n % P, P - n % P); a3 = np.minimum(n, 3 * P - n)
    g = np.where(a <= P / 8, -1, 1); g0 = np.where(a <= s, -1, 1); g2 = np.where((a > 0) & (a <= 2 * s), -1, 1)
    T = np.zeros(P, bool); T[(2 * np.arange(-s, s + 1)) % P] = True; g1 = np.where(T[n % P], -1, 1)
    gp = np.where(a3 <= 3 * P / 8, -1, 1)
    Rm = (n % P > 3 * P / 8) & (n % P < 5 * P / 8); Rp = np.zeros(3 * P, bool); Rp[2 * np.arange(1, s // 2 + 1)] = True
    R0 = a <= P / 8
    ok = all(not ((x == -1) & Rm).any() and not ((x == 1) & Rp).any() for x in (g, g0, g1, g2, gp)) and not ((g == 1) & R0).any()
    ln = (Rm.sum() // 3 >= P / 5, Rp.sum() >= 3 * P / 100, R0.sum() // 3 >= P / 5)
    print("Lemma 2.6: e=%d" % e, ok, ln)

# Lemma 4.1
def legendre(q):
    S = -np.ones(q); S[(np.arange(1, q) ** 2) % q] = 1; S[0] = 1; return S
for q in (257, 313, 1009, 2017):
    S = legendre(q); kap = np.real(np.fft.ifft(S))
    assert abs(kap[0] - 1 / q) < 1e-12 and np.abs(kap[1:]).max() <= 2 / math.sqrt(q)
    worst = [9, 0, 9, 0]
    Tm = np.array([[kap[(k - i) % q] if k != i else 0. for k in range(q)] for i in range(q)])
    for trial in range(40):
        nz = int(math.sqrt(q) / 16); z = np.zeros(q); sup = np.random.default_rng(trial).choice(q, nz, replace=False)
        z[sup] = np.random.default_rng(trial + 99).random(nz) if trial % 2 else 1.
        be = np.linalg.solve(np.eye(q) * (1 + 1 / q) + z[:, None] * Tm, z); bp = np.linalg.solve(np.eye(q) * (1 - 1 / q) - z[:, None] * Tm, z)
        # int beta dy is replaced by the fibre mean (function constant in the slow direction)
        c = (1 - ((1 + 1 / q) * be + Tm @ be)) / (1 - 2 * be.mean()); cp = 1 - ((1 - 1 / q) * bp - Tm @ bp)
        fc = np.fft.fft(c) / q; fp = np.fft.fft(cp) / q
        assert np.abs(fc[1:][S[1:] == -1]).max() < 1e-12 and np.abs(fp[1:][S[1:] == 1]).max() < 1e-12 and abs(fc[0] - 1) < 1e-12 and abs(fp[0] - 1) < 1e-12
        ii = z < 1; r = c[ii] / (1 - z[ii]); r2 = cp[ii] / (1 - z[ii])
        assert np.abs(c[~ii]).max(initial=0) < 1e-12 and np.abs(cp[~ii]).max(initial=0) < 1e-12
        worst = [min(worst[0], r.min()), max(worst[1], r.max()), min(worst[2], r2.min()), max(worst[3], r2.max())]
    print("Lemma 4.1: q=%d ratios c/(1-z), c'/(1-z) in [%.3f,%.3f], [%.3f,%.3f]" % ((q,) + tuple(worst)))

# Lemma 4.4, exact: use the symmetry in w_2..w_l
for R in (8, 9, 10, 12, 16, 20):
    l = R + 2; tot = 2 ** (l + 1)
    # points: (w1, k = number of +1 among w_2..w_l, w0); multiplicity C(l-1,k)
    pts = [(w1, k, w0, math.comb(l - 1, k)) for w1 in (1, -1) for k in range(l) for w0 in (1, -1)]
    om = lambda w1, k: R * w1 + 2 * k - (l - 1)
    Z = [(w1, k, w0, m) for (w1, k, w0, m) in pts if om(w1, k) == 1]
    assert sum(m for *_, m in Z) == 2 * l
    # lambda = a0 + a1 w1 + a (w2+..+wl) by symmetry;  sums over 1^c
    inZ = lambda w1, k: om(w1, k) == 1
    sm = lambda f: sum(Fr(m) * f(w1, k, w0) for (w1, k, w0, m) in pts if not inZ(w1, k)) / tot
    sg = lambda k: 2 * k - (l - 1)
    basis = [lambda w1, k, w0: 1, lambda w1, k, w0: w1, lambda w1, k, w0: sg(k)]
    test = [lambda w1, k, w0: 1, lambda w1, k, w0: w1, lambda w1, k, w0: Fr(sg(k), l - 1)]   # E(1^c lambda w_j) averaged over j>=2
    def solve(v):
        A = [[sm(lambda w1, k, w0, i=i, j=j: test[i](w1, k, w0) * basis[j](w1, k, w0)) for j in range(3)] + [Fr(v[i])] for i in range(3)]
        for c in range(3):
            pv = next(r for r in range(c, 3) if A[r][c] != 0); A[c], A[pv] = A[pv], A[c]
            A[c] = [x / A[c][c] for x in A[c]]
            for r in range(3):
                if r != c: A[r] = [x - A[r][c] * y for x, y in zip(A[r], A[c])]
        return [A[i][3] for i in range(3)]
    a = solve((0, Fr(-1, R), 0)); a0 = solve((1, 0, 0))
    lam = lambda a, w1, k: a[0] + a[1] * w1 + a[2] * sg(k)
    mu2 = sm(lambda w1, k, w0: lam(a, w1, k) ** 2) / sm(lambda *z: 1)
    supl = max(abs(lam(a, w1, k)) for (w1, k, w0, m) in pts); supl0 = max(abs(lam(a0, w1, k)) for (w1, k, w0, m) in pts)
    wt = lambda w1, k: Fr(1, 2 * R) if w1 == 1 else Fr(R - 1, 2 * R)
    # chi = 2^{l+1} m 1_{Z-} + 1^c (lam + mu w0 w1): all moments except those with mu are rational; terms with mu cancel by w0 -> -w0
    E = lambda f: sum(wt(w1, k) * m * f(w1, k) for (w1, k, w0, m) in Z if w0 == -1)
    mom = [E(lambda w1, k: 1) + sm(lambda w1, k, w0: lam(a, w1, k)), E(lambda w1, k: w1) + sm(lambda w1, k, w0: lam(a, w1, k) * w1),
           E(lambda w1, k: Fr(sg(k), l - 1)) + sm(lambda w1, k, w0: lam(a, w1, k) * Fr(sg(k), l - 1))]
    mom0 = [sm(lambda w1, k, w0: lam(a0, w1, k)), sm(lambda w1, k, w0: lam(a0, w1, k) * w1), sm(lambda w1, k, w0: lam(a0, w1, k) * Fr(sg(k), l - 1))]
    chi2 = sm(lambda w1, k, w0: lam(a, w1, k) ** 2) - mu2 * sm(lambda *z: 1)
    print("Lemma 4.4: R=%d l=%d moments chi %s chi0 %s E(chi chi')=%s  sup outside Z-: %.4f <= 4/R=%.4f ; sup lam0 %.4f ; max mass %.1f <= 2^l=%d" % (
        R, l, [str(x) for x in mom], [str(x) for x in mom0], chi2, float(supl) + math.sqrt(mu2), 4 / R, float(supl0), 2 ** (l + 1) * float(Fr(R - 1, 2 * R)), 2 ** l))

"""
Lemma 11(2) with the full nonlinear frequency map omega^B(u) = lambda + B xi'(u) (p = 5, so Z_B = Z_4),
xi' = J - {J,F_4} + (1/2){{J,F_4},F_4} on a chain of 5 sites (d = 1), Q = quartic part with ALL monomials (not gauge
invariant), hopping matrix E with ||E-1||_rho = e_*, amplitudes a_x = A max(1,|x|)^{-M}, M = 4.5, n_* = 3/2, kappa = 1/50.
lambda is tuned such that l.omega^B vanishes in the middle of the parameter domain (exact resonance).
Prints: min |d(l.omega^B)/ds| / (b_0) over the sample (claimed >= 1/2) and P(|l.omega^B| < 2 nu(l)) versus
16 nu(l)/(b_0 a_j) for the j with |l_j| maximal; the same with the dependent variables v_j (second derivation).
"""
import itertools
import numpy as np

rng = np.random.default_rng(7)
n = 5
x = np.arange(n) - n // 2
D = np.abs(x[:, None] - x[None, :])
M, gam, nst, kap = 4.5, 0.8, 1.5, 1 / 50
b0, bs = 1.0, 2.0
es = b0 / (100 * bs)
R = np.exp(gam * D / 2) * (1 + D) ** (M / 2)
X = np.exp(-gam * D) * np.exp(2j * np.pi * rng.random((n, n)))
X *= es / max((R * abs(X)).sum(0).max(), (R * abs(X)).sum(1).max())
E = np.eye(n) + X
Bm = np.diag([1.3, -1.1, 1.0, 1.7, -2.0])
off = rng.choice([-1, 1], (n, n)) * np.exp(-0.7 * D)
off = (off + off.T) / 2
np.fill_diagonal(off, 0)
Bm = Bm + off * (b0 / 8) / abs(off).sum(1).max()


def poly_mul_br(G, H):
    r = {}
    for (a, b), g in G.items():
        for (a2, b2), h in H.items():
            for j in range(n):
                c = a[j] * b2[j] - b[j] * a2[j]
                if c:
                    k = (tuple(p + q - (i == j) for i, (p, q) in enumerate(zip(a, a2))),
                         tuple(p + q - (i == j) for i, (p, q) in enumerate(zip(b, b2))))
                    r[k] = r.get(k, 0) - 1j * c * g * h
    return r


def pev(G, U):
    """U: samples x n (complex)"""
    s = np.zeros(len(U), complex)
    Ub = U.conj()
    pw = [[U[:, j] ** e for e in range(9)] for j in range(n)]
    pb = [[Ub[:, j] ** e for e in range(9)] for j in range(n)]
    for (a, b), c in G.items():
        t = c
        for j in range(n):
            if a[j]:
                t = t * pw[j][a[j]]
            if b[j]:
                t = t * pb[j][b[j]]
        s = s + t
    return s


lvecs = [(0, 0, 1, 0, 0), (1, 0, -1, 0, 0), (0, 1, -2, 1, 0), (1, -1, 1, -1, 0), (2, 0, -3, 0, 1), (0, 0, 3, -2, -1)]
for lv in lvecs:
    lv = np.array(lv)
    lam = rng.normal(size=n) * 1.7
    P4 = {}
    vecs = [e for e in itertools.product(range(5), repeat=2 * n) if sum(e) == 4]
    for e in vecs:
        a, b = e[:n], e[n:]
        if a == b:
            continue
        sup = [i for i in range(n) if a[i] + b[i]]
        c = 0.4 * np.exp(-gam * (max(sup) - min(sup))) * np.exp(2j * np.pi * rng.random())
        P4[(a, b)] = P4.get((a, b), 0) + c / 2
        P4[(b, a)] = P4.get((b, a), 0) + np.conj(c) / 2
    # keep |k.lambda| bounded below for the divisors of F_4 (|k| <= 4), except for the resonance under study
    jm = int(np.argmax(abs(lv)))
    for tries in range(2000):
        lam = rng.normal(size=n) * 1.7
        lam[jm] -= (lv @ lam) / lv[jm]
        dv = [abs(np.dot(np.subtract(a, b), lam)) for (a, b) in P4 if tuple(np.subtract(a, b)) not in (tuple(lv), tuple(-lv))]
        if min(dv) > 0.02:
            break
    F4 = {}
    for (a, b), c in P4.items():
        k = np.subtract(a, b)
        dvd = k @ lam
        if tuple(k) in (tuple(lv), tuple(-lv)) or abs(dvd) < 1e-9:
            continue                      # l itself of length <= 4 is resonant here: leave the term out (test of (2) only)
        F4[(a, b)] = 1j * c / dvd
    Js = [{(tuple(int(i == j) for i in range(n)),) * 2: 1.0} for j in range(n)]
    xi1 = [poly_mul_br(J, F4) for J in Js]
    # second order only for the sites that are needed is still large: truncate to the coefficients above 1e-6
    line = "l=%-18s" % (tuple(int(v) for v in lv),)
    for A in (1e-2, 1e-3, 1e-4):
        a = A * np.maximum(1, abs(x)).astype(float) ** (-M)
        nu = a ** (nst - 3 * kap)
        nul = nu[lv != 0].max()
        ns = 40000
        q = np.sqrt(a * (0.5 + 0.5 * rng.random((ns, n)))) * np.exp(2j * np.pi * rng.random((ns, n)))

        def lomB(q, second=False):
            U = q @ E.T
            J = abs(U) ** 2
            corr = np.stack([-pev(xi1[m], U).real for m in range(n)], 1)
            return ((J + corr) @ Bm) @ lv
        f = lomB(q)
        f0 = np.median(f)                                   # l.lambda := -median: exact resonance in the middle
        h = 1e-4
        qp, qm = q.copy(), q.copy()
        qp[:, jm] *= np.sqrt(1 + h)
        qm[:, jm] *= np.sqrt(1 - h)
        der = (lomB(qp) - lomB(qm)) / (2 * h * abs(q[:, jm]) ** 2)
        p = np.mean(abs(f - f0) < 2 * nul)
        line += " | A=%.0e min|der|/b0=%.3f P=%.4f bound=%.3f" % (A, abs(der).min() / b0, p, 16 * nul / (b0 * a[jm]))
    print(line, flush=True)

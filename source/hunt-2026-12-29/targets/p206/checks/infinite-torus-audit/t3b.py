"""Lemma 4.1: direct 3D quadrature of m(xi1,xi2,xi3) = m^I + m^II, marginals m_1,...,m_4 computed from the 3D density,
then e(psi)-e(-psi)-a(psi).  Independent of the closed formulas used in the text and in check_lemmaC.py."""
import numpy as np
rng = np.random.default_rng(11)
h = 0.025; L = 6.0
X = np.arange(-round(L / h), round(L / h) + 1) * h; n = len(X); c0 = n // 2
def bump(x):
    y = np.zeros_like(x); k = np.abs(x) < 1; y[k] = np.exp(-1 / (1 - x[k] ** 2)); return y
r = bump(X / .5); r /= r.sum() * h
wgt = np.pi * (1 + X ** 2) ** 2
def conv(f, g): return np.convolve(f, g, 'same') * h
for trial in range(1):
    # odd a(psi) as function of xi = cot psi: random trigonometric polynomial cut off at |xi|<=2 (Lipschitz), constraint imposed
    xs = X.copy(); a = np.zeros(n)
    for k in range(1, 7): a += rng.normal() * np.sin(k * np.pi * xs / 2.0) * (k ** -.3)
    a[np.abs(X) > 2] = 0
    beta = np.where(np.abs(X) <= 2, np.sin(np.pi * X / 2), 0)
    lin = lambda f: (X * f / wgt).sum() * h
    a -= beta * lin(a) / lin(beta); a /= np.abs(a).max()
    at = a / wgt
    print("constraint int xi at dxi =", (X * at).sum() * h)
    atp = np.maximum(at, 0)
    hh = conv(conv(at, r), r)
    I = np.cumsum(hh) * h; I = .5 * (I + I[::-1])
    R0 = 1.1 * np.abs(I).max() * np.where(np.abs(X) <= 3, 1, np.where(np.abs(X) >= 4, 0, .5 * (1 + np.cos(np.pi * (np.abs(X) - 3)))))
    Bp = I + R0; Bm = R0; b0 = R0.sum() * h
    assert Bp.min() > -1e-9
    for eps in (.25, .15, .1):
        sg = X; rho = np.zeros(n); k = (sg > eps) & (sg < 2 * eps); rho[k] = np.exp(-1 / (1 - ((sg[k] - 1.5 * eps) / (.5 * eps)) ** 2)); rho /= rho.sum() * h
        q = np.where(rho > 0, rho / (2 * b0 * np.where(sg == 0, 1, sg)), 0)
        m1 = np.zeros(n); m2 = np.zeros(n); m3 = np.zeros(n); m4 = np.zeros(n); supviol = 0; msup = 0
        idx = np.arange(n) - c0
        for i1 in range(n):
            if atp[i1] == 0 and Bp[i1] == 0: continue
            # sigma = -xi1 - xi2 -> index
            js = -idx[i1] - idx + c0; ok = (js >= 0) & (js < n)
            qv = np.where(ok, q[np.clip(js, 0, n - 1)], 0)
            M = atp[i1] * np.outer(r, r) + Bp[i1] * np.outer(qv, Bm)     # M[xi2, xi3]
            msup = max(msup, M.max())
            m1[i1] += M.sum() * h * h; m2 += M.sum(1) * h * h; m3 += M.sum(0) * h * h
            # xi4 = -(xi1+xi2+xi3): for fixed xi2 the vector over xi3 is shifted
            for i2 in np.nonzero((M > 1e-10).any(1))[0]:
                j4 = -(idx[i1] + idx[i2] + idx) + c0; k4 = (j4 >= 0) & (j4 < n) & (M[i2] > 1e-10)
                m4[j4[k4]] += M[i2][k4] * h * h
                supviol = max(supviol, np.abs(X[i2]), (np.abs(X[j4[k4]]).max() if k4.any() else 0), (np.abs(X[M[i2] > 1e-10]).max() if (M[i2] > 1e-10).any() else 0))
        S = m1 + m2 + m3 + m4; e = wgt * S
        dif = e - e[::-1] - a
        print(f"  trial {trial} eps {eps:.2f}: sup|e(psi)-e(-psi)-a| = {np.abs(dif).max():.4f}   sup e = {e.max():.1f}  min e = {e.min():.1e}  largest |xi_i| on support = {supviol:.3f}  sup m = {msup:.2f}  O[mI] err = {np.abs((atp - atp[::-1]) - at).max():.1e}")

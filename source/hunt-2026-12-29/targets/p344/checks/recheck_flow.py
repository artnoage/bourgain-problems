"""Floating point observations for the two flow identities of the paper. They prove nothing.

G1  (4.3): d_i u_i = mu sum_l d_l H_il + beta_i eps s^2 J_i, |H_il| <= 2 u_i, for the augmented wave of 4.1
G2  (10.8): the same in the coordinates x = N^T y, with the labels gc = N^{-T}(g - g_i^0)
G3  (10.1), (10.2), (10.3): the function phi, and the majorants of averages and suprema
One scalar component; the sum over all words j is taken in closed form, sum_j prod g_l g'_l / mu^2 = 1/(1 - g.g'/mu^2).
"""
import numpy as np

rng = np.random.default_rng(344)
NN = 5                                                    # N = n+1 >= 4 in the density c (1+v^2)^(-N-1)
v, wt = np.polynomial.legendre.leggauss(600)
v, wt = 40 * v, 40 * wt
dens = (1 + v ** 2) ** (-NN - 1.0)
dens /= np.sum(dens * wt)


def component(n, r, i, size, i0=None):
    a = rng.normal(size=(n, n)) * 0.03
    B = (a + a.T) / 2
    B[:r, r:] = 0
    B[r:, :r] = 0
    for j in range(r, n):
        B[j, j] += 1
    beta = rng.uniform(0.1, 1)
    z = rng.normal(size=(7, n)) * size
    g0 = rng.normal(size=n) * 0.03
    lab = z @ B + g0
    w = z[:, i] / beta + 2 * z @ g0 + np.einsum("ij,jk,ik->i", z, B, z) + 0.02
    co = rng.normal(size=7) + 1j * rng.normal(size=7)
    return B, beta, z, lab, w, co


def flow_test(freq, lab, w, co, beta, i, mu, es2, n):
    """freq: frequencies in the variable used for the derivatives, lab: labels used in the words"""
    words = 1 / (1 - lab @ lab.T / mu ** 2)
    assert np.all(np.sum(lab ** 2, axis=1) < mu ** 2)
    dw = (w[:, None] - w[None, :]) / es2
    osc = np.exp(2j * np.pi * dw[..., None] * v)
    b0 = np.sum(osc * dens * wt, -1)
    b1 = np.sum(2j * np.pi * dw[..., None] * osc * dens * wt, -1)
    cc = co[:, None] * co.conj()[None, :]
    dif = freq[:, None, :] - freq[None, :, :]

    def field(sym, x):
        return np.sum(cc * sym * np.exp(2j * np.pi * dif @ x)).real

    def u(x):
        return field(words * b0, x)

    def H(l, x):
        return -2 * beta * field(lab[:, None, l] / mu * words * b0, x)

    err, e = 0.0, 1e-5 * np.eye(n)
    for _ in range(15):
        x = rng.normal(size=n) * 3
        lhs = (u(x + e[i]) - u(x - e[i])) / 2e-5
        rhs = mu * sum((H(l, x + e[l]) - H(l, x - e[l])) / 2e-5 for l in range(n)) + beta * es2 * field(words * b1, x)
        err = max(err, abs(lhs - rhs) / (1 + abs(lhs) + abs(u(x))))
        assert all(abs(H(l, x)) <= 2 * u(x) + 1e-9 for l in range(n))
    return err


def g1():
    worst = 0
    for n in (2, 3, 4):
        for r in range(1, n + 1):
            for i in range(r):
                B, beta, z, lab, w, co = component(n, r, i, 0.05)
                worst = max(worst, flow_test(z, lab, w, co, beta, i, 0.9, max(0.3, np.ptp(w) / 2), n))
    assert worst < 1e-6
    print("G1 ok: (4.3), largest relative error %.0e" % worst)


def g2():
    worst = 0
    for n in (3, 4, 5):
        for i in range(n):
            B, beta, z, lab, w, co = component(n, n, i, 0.05)
            betas = rng.uniform(0.1, 1, size=n)
            betas[i] = beta
            gs = rng.normal(size=(n, n)) * 0.03
            gs[i] = lab[0]                                # g_i^0 is a label that occurs in the wave
            N = np.eye(n) + 2 * betas[:, None] * gs
            gc = (lab - gs[i]) @ np.linalg.inv(N)         # rows N^{-T}(g-g0)
            zeta = z @ N.T
            assert np.allclose(zeta[:, i] - zeta[0, i], (z - z[0]) @ (np.eye(n)[i] + 2 * beta * gs[i]))
            mu = 1.7 * np.sqrt(np.max(np.sum(gc ** 2, axis=1)))
            worst = max(worst, flow_test(zeta, gc, w, co, beta, i, mu, max(0.3, np.ptp(w) / 2), n))
    assert worst < 1e-6
    print("G2 ok: (10.8) in the coordinates x = N^T y, largest relative error %.0e" % worst)


def g3():
    t = np.linspace(-400, 400, 800001)
    psi = np.sinc(t / 8) ** 8                             # spectrum in [-1/2, 1/2]
    cum = np.cumsum(psi)
    cum /= cum[-1]
    eta, ep, h = 0.3, 0.05, 400.0
    nu = np.linspace(-0.5, 1.5, 200001)
    hat = lambda x: np.sqrt(h) * (1 + ep) * (np.interp(h * (x + ep), t, cum) - np.interp(h * (x - 1 - ep), t, cum))
    dens2 = hat(nu) ** 2 / h
    low = np.min(dens2[(nu >= 0) & (nu <= 1)])
    tot = np.sum(dens2) * (nu[1] - nu[0])
    assert low >= 1 and tot <= 1 + eta
    worst2 = worst3 = 0
    for _ in range(300):
        z, co = rng.uniform(-3, 3, size=6), rng.normal(size=6) + 1j * rng.normal(size=6)
        f2 = np.abs(np.exp(2j * np.pi * np.outer(nu, z)) @ co) ** 2
        on = (nu >= 0) & (nu <= 1)
        d = nu[1] - nu[0]
        worst2 = max(worst2, np.sum(f2[on]) * d / (np.sum(f2 * dens2) * d))
        small = 0.05 * z
        der = np.abs(np.exp(2j * np.pi * np.outer(nu[on], small - small[0])) @ (co * 2j * np.pi * (small - small[0]))) ** 2
        val = np.abs(np.exp(2j * np.pi * np.outer(nu[on], small)) @ co) ** 2
        worst3 = max(worst3, np.max(val) / ((1 + eta) * val[0] + (1 + 1 / eta) * np.sum(der) * d))
    assert worst2 <= 1 + 1e-4 and worst3 <= 1
    print("G3 ok: (10.1) with h = %g: minimum on [0,1] %.4f, integral %.4f <= %.1f; (10.2) and (10.3): largest ratios %.3f, %.3f"
          % (h, low, tot, 1 + eta, worst2, worst3))


for f in (g1, g2, g3):
    f()
print("ALL OBSERVATIONS CONSISTENT")

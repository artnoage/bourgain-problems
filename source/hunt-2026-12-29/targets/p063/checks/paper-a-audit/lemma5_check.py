"""Floating point test of the Parseval identity (6.6) and of formula (6.4) (Lemma 5). Not a proof."""
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(1)
e = lambda t: np.exp(2j * np.pi * t)


def bump(s):
    out = np.zeros_like(s, dtype=float)
    m = np.abs(s) < 1
    out[m] = np.exp(1 - 1 / (1 - s[m]**2))
    return out


# ---------- (6.6)
print("Parseval identity (6.6): |lhs-rhs|, |lhs|")
sg = np.linspace(-1, 1, 401); ds = sg[1] - sg[0]
zg = np.linspace(-60, 60, 6001); dz = zg[1] - zg[0]
for a in (1.7, 0.4, -0.8, -2.3):
    co = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    fr = rng.uniform(-3, 3, size=(3, 3))
    G = [lambda s, i=i: bump(s) * sum(co[i, k] * e(fr[i, k] * s) for k in range(3)) for i in range(3)]
    tg = np.linspace(-2.2, 2.2, 1761); dt = tg[1] - tg[0]
    S, T = np.meshgrid(sg, tg, indexing='ij')
    lhs = np.sum(G[0](S + a * T) * G[1](S + T) * G[2](S)) * ds * dt
    hat = lambda i, z: (np.exp(-2j * np.pi * np.outer(z, sg)) @ G[i](sg)) * ds
    rhs = np.sum(hat(0, zg) * hat(1, -a * zg) * hat(2, (a - 1) * zg)) * dz
    print("  a = %5.2f   %.2e   %.4f" % (a, abs(lhs - rhs), abs(lhs)))

# ---------- (6.4)


def c_theta(a):
    tg = np.linspace(-2.05, 2.05, 821)
    S, T = np.meshgrid(sg, tg, indexing='ij')
    return np.sum(bump(S + a * T) * bump(S + T) * bump(S)) * ds * (tg[1] - tg[0])


def test(alpha, dalpha, lam, r, y0, wfun, ylo, yhi, ny):
    """F^i(x) = g_i(x) e(omega_i x), gaussians g_i, frequencies in the resonant ratio at y0."""
    k0 = np.array([1.0, -dalpha(y0), dalpha(y0) - 1])
    om = lam * k0
    cen = np.array([alpha(y0), y0, 0.0])
    g = lambda i, u: np.exp(-4 * (u - cen[i])**2)
    yg = np.linspace(ylo, yhi, ny); dy = yg[1] - yg[0]
    xg = np.linspace(-1.6, 1.6, 65); dx = xg[1] - xg[0]
    X, Y = np.meshgrid(xg, yg, indexing='ij')
    ph = om[0] * alpha(Y) + om[1] * Y
    La = np.sum(g(0, X + alpha(Y)) * g(1, X + Y) * g(2, X) * e(ph) * wfun(Y)) * dx * dy
    # main term
    xi, wi = leggauss(60)
    s = xi; th = bump(s) * wi
    zc = r * lam                      # zeta concentrates near r*lambda
    zz = np.linspace(zc - 14, zc + 14, 561); dzz = zz[1] - zz[0]
    tot = 0
    for y in yg:
        wy = wfun(np.array([y]))[0]
        if wy == 0:
            continue
        a = dalpha(y)
        pis = [xg + alpha(y), xg + y, xg]
        kap = [1.0, -a, a - 1]
        P = 1
        for i in range(3):
            A = g(i, pis[i][:, None] + r * s[None, :]) * th[None, :]
            B = e(np.outer(s, r * om[i] - kap[i] * zz))
            P = P * (A @ B)
        tot += wy / c_theta_tab(a) * np.sum(P) * dzz * dx * e(om[0] * alpha(y) + om[1] * y)
    return La, tot * dy


atab = np.linspace(0.2, 3, 1401)
ctab = np.array([c_theta(a) for a in np.linspace(0.2, 3, 57)])
from numpy import interp
import numpy.polynomial.chebyshev as ch
cf = ch.Chebyshev.fit(np.linspace(0.2, 3, 57), ctab, 20)
c_theta_tab = lambda a: cf(a)

w1 = lambda y: bump((y - 0.7) / 0.35)
print("formula (6.4), alpha = y^2, w smooth bump on (0.35,1.05), resonant wave packets at y0 = 0.7")
print("   lambda     r     M=lam*r   |Lambda|    |E|      (1+lam r) omega(2r) + sup|w(.+z)-w|")
yy = np.linspace(-0.5, 2, 5001)
for lam, r in ((50, .2), (50, .1), (50, .05), (50, .025), (200, .05), (200, .025), (200, .0125), (800, .0125), (800, .006)):
    ny = 1400 if lam <= 200 else 4200
    La, M = test(lambda y: y**2, lambda y: 2 * y, lam, r, 0.7, w1, 0.35, 1.05, ny)
    om2 = 2 * 2 * r
    wmod = np.sqrt(np.sum((w1(yy + 2 * r) - w1(yy))**2) * (yy[1] - yy[0]))
    print("  %6d  %6.4f   %6.2f   %.5f   %.5f   %.4f" % (lam, r, lam * r, abs(La), abs(La - M), (1 + lam * r) * om2 + wmod))

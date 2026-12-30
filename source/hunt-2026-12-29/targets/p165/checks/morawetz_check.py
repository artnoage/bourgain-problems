# Independent high-accuracy check of the localized interaction Morawetz identity of Lemma 4 (with forcing) and of each
# error-term rewriting.  v, F explicit entire functions, zeta an explicit smooth bump, Gauss-Legendre quadrature on panels.
import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as sp

x = sp.symbols('x', real=True)
rng = np.random.default_rng(7)

def randfun(seed, scale):
    r = np.random.default_rng(seed)
    re = sum(sp.Float(r.normal()) * sp.cos(sp.Float(k * 0.9) * x + sp.Float(r.uniform(0, 6))) for k in range(1, 7))
    im = sum(sp.Float(r.normal()) * sp.sin(sp.Float(k * 0.7) * x + sp.Float(r.uniform(0, 6))) for k in range(1, 7))
    return scale * re, scale * im

for p in (5.0, 5.25, 2.5):
    vr, vi = randfun(1, 0.45)
    fr, fi = randfun(2, 0.8)
    # zeta: C^infty bump, =1 on |x|<=1, 0 for |x|>=3 (values and derivatives via sympy)
    s = (sp.Abs(x) - 1) / 2
    lam = lambda e: sp.lambdify(x, e, 'numpy')
    v0 = [lam(sp.diff(vr, x, k)) for k in range(5)]
    v1 = [lam(sp.diff(vi, x, k)) for k in range(5)]
    F0 = [lam(sp.diff(fr, x, k)) for k in range(2)]
    F1 = [lam(sp.diff(fi, x, k)) for k in range(2)]
    y = sp.symbols('y', positive=True)
    h = sp.exp(-1 / (1 - y)) / (sp.exp(-1 / (1 - y)) + sp.exp(-1 / y))      # y in (0,1): 1 -> 0
    hs = [sp.lambdify(y, sp.diff(h, y, k), 'numpy') for k in range(3)]

    def zeta(xx, k):
        out = np.zeros_like(xx)
        a = np.abs(xx)
        if k == 0:
            out[a <= 1] = 1.0
        m = (a > 1 + 1e-9) & (a < 3 - 1e-9)
        yy = (a[m] - 1) / 2
        val = hs[k](yy) * (0.5) ** k
        if k == 1:
            val = val * np.sign(xx[m])
        out[m] = val
        out[~np.isfinite(out)] = 0
        return out

    # panels so that the double integral with sgn(y-x) is computed exactly up to quadrature error
    npan, ng = 240, 16
    gx, gw = leggauss(ng)
    edges = np.linspace(-3, 3, npan + 1)
    X = np.concatenate([(edges[i] + edges[i + 1]) / 2 + (edges[i + 1] - edges[i]) / 2 * gx for i in range(npan)])
    W = np.concatenate([(edges[i + 1] - edges[i]) / 2 * gw for i in range(npan)])
    # antiderivative matrix inside a panel (Legendre collocation)
    V = np.polynomial.legendre.legvander(gx, ng - 1)
    Vinv = np.linalg.inv(V)
    I = np.zeros((ng, ng))
    for k in range(ng):
        c = np.zeros(ng); c[k] = 1
        ci = np.polynomial.legendre.legint(c, lbnd=-1)
        I[:, k] = np.polynomial.legendre.legval(gx, ci)
    A = I @ Vinv   # values -> integral from -1 to node

    def cum(f):   # int_{-3}^{x} f
        out = np.zeros_like(f); tot = 0
        for i in range(npan):
            sl = slice(i * ng, (i + 1) * ng); hh = (edges[i + 1] - edges[i]) / 2
            out[sl] = tot + hh * (A @ f[sl]); tot += np.sum(W[sl] * f[sl])
        return out, tot

    def dbl(a, b):   # iint sgn(y-x) a(x) b(y) dx dy
        c, tot = cum(a)
        return np.sum(W * b * (2 * c - tot))

    v = [v0[k](X) + 1j * v1[k](X) for k in range(5)]
    F = [F0[k](X) + 1j * F1[k](X) for k in range(2)]
    z0, z1, z2 = zeta(X, 0), zeta(X, 1), zeta(X, 2)
    av = np.abs(v[0])
    f0 = av ** (p - 1) * v[0]
    f1 = av ** (p - 1) * v[1] + (p - 1) * av ** (p - 3) * np.real(np.conj(v[0]) * v[1]) * v[0]
    vt = 1j * v[2] - 1j * f0 - 1j * F[0]
    vxt = 1j * v[3] - 1j * f1 - 1j * F[1]
    rho = av ** 2; rx = 2 * np.real(np.conj(v[0]) * v[1]); rxx = 2 * np.abs(v[1]) ** 2 + 2 * np.real(np.conj(v[0]) * v[2])
    j = np.imag(np.conj(v[0]) * v[1])
    rt = 2 * np.real(np.conj(v[0]) * vt); jt = np.imag(np.conj(vt) * v[1] + np.conj(v[0]) * vxt)
    lhs = dbl(z0 * rt, z0 * j) + dbl(z0 * rho, z0 * jt)
    kap = 2 * (p - 1) / (p + 1)
    T = 2 * np.abs(v[1]) ** 2 - rxx / 2 + (p - 1) / (p + 1) * av ** (p + 1)
    H = np.real(np.conj(v[0]) * F[0])
    Hx = np.real(np.conj(v[1]) * F[0] + np.conj(v[0]) * F[1])
    G = 2 * np.real(np.conj(v[1]) * F[0]) - Hx
    N = 2 * dbl(z0 * np.imag(np.conj(v[0]) * F[0]), z0 * j) + dbl(z0 * rho, z0 * G)
    main = np.sum(W * z0 ** 2 * (2 * rx ** 2 + kap * av ** (p + 3))) - 0.5 * np.sum(W * (2 * z1 ** 2 + 2 * z0 * z2) * rho ** 2)
    rhs = main + 2 * dbl(z1 * j, z0 * j) + dbl(z0 * rho, z1 * T) + N
    # rewriting of the rho_yy part: -1/2 int sgn(y-x) z'(y) rho_yy dy = z'(x) rho_x(x) + 1/2 int sgn(y-x) z''(y) rho_y dy
    A1 = dbl(z0 * rho, -0.5 * z1 * rxx)
    A2 = np.sum(W * z0 * rho * z1 * rx) + 0.5 * dbl(z0 * rho, z2 * rx)
    # rewriting of G part
    B1 = dbl(z0 * rho, z0 * G)
    B2 = 2 * dbl(z0 * rho, z0 * np.real(np.conj(v[1]) * F[0])) + 2 * np.sum(W * z0 ** 2 * rho * H) + dbl(z0 * rho, z1 * H)
    print(f"p={p}: d/dt M = {lhs:.12f}  formula = {rhs:.12f}  diff {lhs-rhs:.2e};  rho_yy rewriting diff {A1-A2:.2e};  G rewriting diff {B1-B2:.2e}")

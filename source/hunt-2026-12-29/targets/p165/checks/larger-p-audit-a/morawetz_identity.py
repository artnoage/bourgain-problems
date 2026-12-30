"""Audit A: numerical test (floating point, NOT a proof) of the localized interaction Morawetz identity
of Lemma 4, with cut-offs and with the forcing F = P_{<=d}(|V|^{p-1}V) - |v|^{p-1}v.

No time stepping: v_t is computed from the equation  v_t = i v_xx - i P_{<=d}(|V|^{p-1}V), and
dM/dt is evaluated (1) directly by the chain rule, (2) with the formula of the text.
Also a second, 'two-particle' form of the main term is evaluated (used in the second derivation).
"""
import numpy as np

rng = np.random.default_rng(12345)


def setup(N=2**14, Lx=40.0):
    x = np.arange(N) * Lx / N - Lx / 2
    k = 2 * np.pi * np.fft.fftfreq(N, d=Lx / N)
    return x, k, Lx


def smoothstep(s):
    # C^infty transition 0->1 on [0,1]
    s = np.clip(s, 0, 1)
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        a = np.where(s > 0, np.exp(-1 / np.where(s > 0, s, 1)), 0.0)
        b = np.where(s < 1, np.exp(-1 / np.where(s < 1, 1 - s, 1)), 0.0)
    return a / (a + b)


def rho(xi):
    return 1 - smoothstep((np.abs(xi) - 1) / 0.125)


def D(f, k, m=1):
    return np.fft.ifft((1j * k) ** m * np.fft.fft(f))


def antider(f, k, Lx, x):
    """int_{-Lx/2}^x f for f smooth, supported inside the box"""
    fh = np.fft.fft(f)
    mean = fh[0] / len(f)
    kk = np.where(k == 0, 1, k)
    gh = np.where(k == 0, 0, fh / (1j * kk))
    g = np.fft.ifft(gh) + mean * (x + Lx / 2)
    return g - g[0]


def dbl(f, g, k, Lx, x):
    """iint sgn(y-x) f(x) g(y) dx dy"""
    h = Lx / len(x)
    A = antider(f, k, Lx, x)
    tot = np.sum(f) * h
    return np.sum(g * (2 * A - tot)) * h


def test(p, d, amp, seed):
    rng = np.random.default_rng(seed)
    x, k, Lx = setup()
    h = Lx / len(x)
    # random V with frequencies up to 4d and a slowly decaying spectrum
    spec = (rng.normal(size=len(x)) + 1j * rng.normal(size=len(x))) * (np.abs(k) < 4 * d) / np.sqrt(1 + k**2)
    V = np.fft.ifft(spec)
    V *= amp / np.sqrt(np.mean(np.abs(V)**2))
    V = V + 0.7 * amp * np.exp(0.9j * 2 * np.pi * 3 * x / Lx)
    P = lambda f: np.fft.ifft(rho(k / d) * np.fft.fft(f))
    v = P(V)
    nl = P(np.abs(V) ** (p - 1) * V)
    F = nl - np.abs(v) ** (p - 1) * v
    vx, vxx = D(v, k), D(v, k, 2)
    vt = 1j * vxx - 1j * nl
    vtx = D(vt, k)
    # cut-off: 1 on [-2,2], support in [-3.5,3.5], not symmetric on purpose
    z = smoothstep((x + 3.5) / 1.5) * (1 - smoothstep((x - 2.0) / 1.2))
    z1, z2 = D(z, k).real, D(z, k, 2).real
    r = np.abs(v) ** 2
    rx = 2 * (np.conj(v) * vx).real
    rxx = 2 * (np.abs(vx) ** 2 + (np.conj(v) * vxx).real)
    j = (np.conj(v) * vx).imag
    rt = 2 * (np.conj(v) * vt).real
    jt = (np.conj(vt) * vx + np.conj(v) * vtx).imag
    DD = lambda f, g: dbl(f, g, k, Lx, x).real
    I = lambda f: (np.sum(f) * h).real
    direct = DD(z * rt, z * j) + DD(z * r, z * jt)
    kappa = 2 * (p - 1) / (p + 1)
    T = 2 * np.abs(vx) ** 2 - 0.5 * rxx + (p - 1) / (p + 1) * np.abs(v) ** (p + 1)
    zz1 = 2 * z * z1
    main = I(z**2 * (2 * rx**2 + kappa * np.abs(v) ** (p + 3)))
    e1 = I(zz1 * r * rx)
    e2 = 2 * DD(z1 * j, z * j)
    e3 = DD(z * r, z1 * T)
    vF = np.conj(v) * F
    # G = 2 Re(conj(v_x)F) - d_x Re(conj(v)F); integrated by parts as in the text
    n1 = 2 * DD(z * vF.imag, z * j)
    n2 = 2 * DD(z * r, z * (np.conj(vx) * F).real) + 2 * I(z**2 * r * vF.real) + DD(z * r, z1 * vF.real)
    formula = main + e1 + e2 + e3 + n1 + n2
    # second form of e3 (part -1/2 d_x^2 rho)
    e3b = 2 * DD(z * r, z1 * np.abs(vx) ** 2) + (p - 1) / (p + 1) * DD(z * r, z1 * np.abs(v) ** (p + 1)) \
        + I(z * r * z1 * rx) + 0.5 * DD(z * r, z2 * rx)
    # size of the terms
    return direct, formula, main, e1, e2, e3, e3b, n1, n2, np.min(np.abs(v))


if __name__ == '__main__':
    for p in (5.0, 5.3, 5.7, 6.0):
        for d, amp, seed in ((6.0, 0.6, 1), (12.0, 0.9, 2), (9.0, 1.3, 3)):
            r = test(p, d, amp, seed)
            print(f'p={p} d={d}: direct={r[0]:.10e} formula={r[1]:.10e} rel.diff={(r[0]-r[1])/abs(r[0]):.1e}  main={r[2]:.3e} e1={r[3]:.2e} e2={r[4]:.2e} e3={r[5]:.3e} e3(by parts)={r[6]:.3e} n1={r[7]:.2e} n2={r[8]:.2e}')

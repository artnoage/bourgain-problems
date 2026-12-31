"""Audit A of NOTE-MARYLAND-MODEL.md.  D = 2: h by inverting N in the complex domain (double precision).

Checks: h_n^- - h_n^+ = -2 i g for several n, odd symmetry, (2.2) for a few vectors k. Not a proof."""
import numpy as np

g, eps = 1.0, 0.8
M = 48
x = (np.arange(M) + 0.5) / M
c = 2 * eps * (np.cos(2 * np.pi * x)[:, None] + np.cos(2 * np.pi * x)[None, :])
c = c.ravel()


def N(E):
    # 1/2 + (1/pi) int arctan((E-c)/g), analytic branch  arctan(s) = (1/2i)[log(1+is)-log(1-is)]
    s = (E - c) / g
    return 0.5 + np.mean((np.log(1 + 1j * s) - np.log(1 - 1j * s)) / 2j) / np.pi


def dN(E):
    return np.mean(g / (g * g + (E - c) ** 2)) / np.pi


def h_real(v):
    lo, hi = -1e7, 1e7
    # work with 1/E-like substitution near the pole: bisection in s = E/(1+|E|)
    f = lambda s: N(s / (1 - abs(s))).real - v
    a, b = -1 + 1e-9, 1 - 1e-9
    for _ in range(70):
        m = (a + b) / 2
        if f(m) < 0:
            a = m
        else:
            b = m
    s = (a + b) / 2
    return s / (1 - abs(s))


def h_line(im, npts):
    """h(t + i im), t = (j+1/2)/npts, by continuation in the imaginary part, Newton in E."""
    t = (np.arange(npts) + 0.5) / npts
    out = np.zeros(npts, complex)
    for j, tt in enumerate(t):
        E = complex(h_real(tt))
        for s in np.linspace(0, im, 13)[1:]:
            target = tt + 1j * s
            for _ in range(60):
                # Newton for 1/E-type robustness near the pole
                F = N(E) - target
                F = F - round(F.real)
                step = F / dN(E)
                # equation in w = 1/E when |E| is large
                if abs(E) > 6 * eps * 2:
                    w = 1 / E
                    w = w + step * w * w
                    E = 1 / w
                else:
                    E = E - step
                if abs(step) < 1e-13 * (1 + abs(E) ** 2):
                    break
        out[j] = E
    return t, out


delta = 0.03
npts = 200
lines = {s: h_line(s, npts) for s in (delta, -delta, delta / 2, -delta / 2)}
t = lines[delta][0]
print("oddness on the real line:", max(abs(h_real(v) + h_real(1 - v)) / (1 + abs(h_real(v))) for v in (0.1, 0.23, 0.37, 0.49)))
for n in (0, 1, 2, 5):
    coef = {}
    for s in (delta / 2, -delta / 2):
        coef[s] = np.mean(lines[s][1] * np.exp(-2j * np.pi * n * (t + 1j * s)))
    print(f"n={n}: h_n^- - h_n^+ = {coef[-delta/2]-coef[delta/2]:.8f}   (expected {-2j*g})")

om = np.array([np.sqrt(2) - 1, np.sqrt(3) - 1])
rng = np.random.default_rng(3)


def interp(s):
    # trigonometric interpolation on the line Im = s
    y = np.fft.fft(lines[s][1]) / npts
    fr = np.fft.fftfreq(npts, 1 / npts)
    return lambda tt: np.sum(y[None, :] * np.exp(2j * np.pi * fr[None, :] * (np.asarray(tt)[:, None] - 0.5 / npts)), axis=1)


H = {s: interp(s) for s in lines}
q = np.exp(-np.pi * delta)
allok = True
tt = np.arange(300) / 300
for trial in range(12):
    n = int(rng.integers(2, 6))
    pts = rng.integers(-6, 7, size=(n, 2))
    pts = np.unique(pts, axis=0)
    n = len(pts)
    k = rng.choice([-2, -1, 1, 2], size=n)
    al = pts @ om
    sig = max(abs(np.sum(k * np.exp(2j * np.pi * nn * al))) for nn in range(n))
    G = {}
    for s in H:
        F = sum(kk * H[s]((tt + a) % 1) for kk, a in zip(k, al))
        P = np.prod([np.sin(np.pi * (tt + 1j * s + a)) for a in al], axis=0)
        G[s] = np.max(np.abs(F * P))
    up = max(G[delta], G[-delta]) / sig
    low = max(G[delta / 2], G[-delta / 2]) / sig
    lowb = g * np.exp(-np.pi * delta * (n - 1)) * np.sinh(np.pi * delta / 2) ** n
    ok = low >= lowb
    allok &= bool(ok)
    print(f"N={n} k={k.tolist()} sup_delta/sigma={up:.3g}  sup_(delta/2)/sigma={low:.3g} >= {lowb:.3g}  {'OK' if ok else 'FAIL'}")
print("ALL OK" if allok else "SOME FAIL")

# Condition (A1) for the candidate of the hidden case: largest gap of the spectrum, and slope 2 pi of L(e,.) on [.18,.20]
# for all grid points e with dist(e, [min Sigma, max Sigma]) <= r.  Evidence, not proof.
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal

f = np.load(__file__.rsplit('/', 1)[0] + '/irr_0.032661_80.npz')
c, b, om = f['c'], f['b'], float(f['om'])
K = [k for k in range(1, 46) if c[k - 1] != 0 or b[k - 1] != 0]


def v(z):
    out = np.zeros(z.shape, complex)
    for k in K:
        out += 2 * c[k - 1] * np.cos(2 * np.pi * k * z) + 2 * b[k - 1] * np.sin(2 * np.pi * k * z)
    return out


N = 6000
allev = []
for x0 in (0.1234, 0.377, 0.7001):
    ev = eigvalsh_tridiagonal(v(np.modf(x0 + np.arange(N) * om)[0] + 0j).real, np.ones(N - 1))
    allev.append(ev)
allev = np.sort(np.concatenate(allev))
g = np.diff(allev)
i = np.argsort(g)[::-1][:5]
lo, hi = allev[0], allev[-1]
print("box spectra in [%.4f, %.4f]; largest spacings: %s" % (lo, hi, ", ".join("(%.3f,%.3f) %.4f" % (allev[j], allev[j + 1], g[j]) for j in i)))


def run(e, y, M=256, it=2000):
    x = np.arange(M) / M
    k = np.fft.fftfreq(M, 1 / M)
    T = e[:, None] - v(x + 1j * y)[None, :]
    sh = np.exp(-2j * np.pi * k * om)
    tau = np.zeros_like(T)
    dl = 1
    for n in range(it):
        new = np.fft.ifft(np.fft.fft(1 / (T - tau), axis=1) * sh, axis=1)
        dl = np.abs(new - tau).max()
        tau = new
        if dl < 1e-13:
            break
    m = T - tau
    gg = -m * np.exp(2j * np.pi * x)[None, :]
    ph = np.unwrap(np.angle(gg), axis=1)
    w = np.round((ph[:, -1] - ph[:, 0] + np.angle(gg[:, 0] / gg[:, -1])) / (2 * np.pi))
    return np.log(np.abs(gg)).mean(1) - 2 * np.pi * y, w, dl, n, np.abs(m).min(), ph.mean(1) / (2 * np.pi)


for r, step in ((0.6, 0.05), (0.8, 0.1)):
    re = np.arange(lo - r, hi + r + 1e-9, step)
    im = np.linspace(-r, r, 25)
    E = (re[:, None] + 1j * im[None, :]).ravel()
    d = np.abs(E - np.clip(E.real, lo, hi))
    E = E[d <= r + 1e-12]
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 61)
    E = np.concatenate([E, lo + r * np.exp(1j * th), hi - r * np.exp(1j * th), np.arange(lo, hi, step) + 1j * r, np.arange(lo, hi, step) - 1j * r])
    ref = None
    for y in (0.18, 0.19, 0.20):
        l, w, dl, n, mm, a = run(E, y, it=400)
        if ref is None:
            ref = l
        print("r=%.1f y=%.2f: %d points, winding %s, iterations %d, last change %.0e, min|m| %.2f, max|ell(y)-ell(.18)| %.1e, ell-log 2 in [%.4f, %.4f]"
              % (r, y, len(E), np.unique(w), n, dl, mm, np.abs(l - ref).max(), (l - np.log(2)).min(), (l - np.log(2)).max()))

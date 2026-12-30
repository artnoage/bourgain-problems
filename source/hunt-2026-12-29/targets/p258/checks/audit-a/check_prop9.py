# Numerical checks for Proposition 9, case B
import numpy as np
from numpy.polynomial import legendre
rng = np.random.default_rng(3)


def Phi(v, n=200000):
    ph = (np.arange(n) + 0.5) * 2 * np.pi / n
    return np.mean(1 / np.sqrt(1 - v * np.sin(2 * ph) + v * v * np.sin(ph) ** 2)), np.mean(1 / (1 - v * np.sin(2 * ph) + v * v * np.sin(ph) ** 2))


print("Phi(v), mean of |U|^-2:")
for v in (0.0, 0.1, 0.5, 1.0, np.sqrt(2), 3.0, -1.0):
    print("  v=%.3f  Phi=%.10f   mean|U|^-2=%.12f" % ((v,) + Phi(v)))

# check of (3.1), (3.2) on random potentials
for trial in range(3):
    k = rng.uniform(0.3, 2.8)
    E = 2 * np.cos(k)
    V = rng.uniform(-2, 2, size=30)
    psi = [rng.normal(), rng.normal()]
    for n in range(1, 30):
        psi.append((E - V[n]) * psi[n] - psi[n - 1])
    ze = [psi[n + 1] - np.exp(-1j * k) * psi[n] for n in range(30)]
    err = 0
    for n in range(1, 30):
        xi = np.exp(1j * k) * ze[n - 1]
        err = max(err, abs(ze[n] - (xi - V[n] / np.sin(k) * xi.imag)) / abs(ze[n]))
        R2 = psi[n] ** 2 + psi[n + 1] ** 2
        assert (1 - abs(np.cos(k))) * R2 <= abs(ze[n]) ** 2 * (1 + 1e-12) and abs(ze[n]) ** 2 <= 2 * R2 * (1 + 1e-12)
    print("  (3.1) relative error", err)


def zeta_m(ks, vals, K):
    """zeta_i(k), i = 0..m, for block values vals[1..m] at K, K^2, ..."""
    m = len(vals)
    z = np.ones_like(ks, dtype=complex)
    out = [z.copy()]
    prev = 0
    for i in range(1, m + 1):
        g = K ** i - prev
        prev = K ** i
        xi = np.exp(1j * ((g * ks) % (2 * np.pi))) * z
        z = xi - vals[i - 1] / np.sin(ks) * xi.imag
        out.append(z.copy())
    return out


k1, k2 = np.pi / 4, 3 * np.pi / 4
for lam in (1.0, 0.5):
    vmin, vmax = lam, lam / np.sin(k1)
    q0 = max(Phi(v, 20000)[0] for v in np.linspace(vmin, vmax, 20))
    print("lambda=%.2f: q0=%.5f, q=(1+q0)/2=%.5f" % (lam, q0, (1 + q0) / 2))
    for K in (10, 30, 60):
        for signs in range(3):
            mm = 4 if K <= 30 else 3
            vals = lam * rng.choice([-1, 1], size=mm)
            npts = int(min(6e7, max(2e6, (k2 - k1) * K ** mm / (2 * np.pi) * 60)))
            tot = np.zeros(mm + 1)
            chunk = 4000000
            edges = np.arange(0, npts, chunk)
            for s in edges:
                idx = np.arange(s, min(s + chunk, npts))
                ks = k1 + (idx + 0.5) * (k2 - k1) / npts
                zz = zeta_m(ks, vals, K)
                for i in range(mm + 1):
                    tot[i] += np.sum(1 / np.abs(zz[i]))
            tot *= (k2 - k1) / npts
            print("   K=%d vals=%s  integrals: %s  ratios: %s" % (K, vals, np.round(tot, 5), np.round(tot[1:] / tot[:-1], 5)))

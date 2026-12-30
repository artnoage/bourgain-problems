"""Numerical sanity check (not part of the proof): finite-scale density of the stationary measure
in the adapted coordinates, for energies in the bulk, near E = 0, and at the edge."""
import numpy as np

def adapted(E, lam):
    c = abs(E) / 2
    kappa = max(np.sqrt(abs(1 - c * c)), lam ** (2 / 3))
    kappa = min(kappa, 1.0)
    out = []
    for v in (lam, -lam):
        out.append(np.array([[c - v, (c * c - 1 - v * c) / kappa], [kappa, c]]))
    return kappa, out

def act(g, th):
    x, y = np.cos(th), np.sin(th)
    X = g[0, 0] * x + g[0, 1] * y
    Y = g[1, 0] * x + g[1, 1] * y
    return np.mod(np.arctan2(Y, X), np.pi)

def stationary(E, lam, M=1 << 15, tol=1e-12, itmax=400000):
    kappa, G = adapted(E, lam)
    edges = np.arange(M + 1) * np.pi / M
    f = np.ones(M) / M                       # cell masses
    # push forward mass via the inverse images of the cell edges and the cumulative function
    invs = [np.linalg.inv(g) for g in G]
    pre = [act(gi, edges[:-1]) for gi in invs]
    def step(f):
        F = np.concatenate([[0], np.cumsum(f)])
        tot = np.zeros(M)
        for p in pre:
            Fp = np.interp(p, edges, F)
            d = np.roll(Fp, -1) - Fp
            d[d < -1e-15] += F[-1]
            tot += 0.5 * d
        return tot / tot.sum()
    for it in range(itmax):
        f1 = step(f)
        if it % 200 == 0 and np.abs(f1 - f).sum() < tol:
            break
        f = f1
    return kappa, f * M / np.pi, it          # density w.r.t. d theta on [0, pi)

if __name__ == "__main__":
    for lam in (0.1, 0.03, 0.01):
        l43 = lam ** (4 / 3)
        for name, E in [("0", 0.0), ("lam^2", lam ** 2), ("1", 1.0), ("golden", (np.sqrt(5) - 1) / 2), ("2-20l43", 2 - 20 * l43 if 20 * l43 < 1 else 1.5), ("2-l43", 2 - l43), ("2", 2.0),
                        ("2+l43", 2 + l43), ("2+lam/2", 2 + lam / 2), ("2+lam", 2 + lam)]:
            kappa, f, it = stationary(E, lam, M=1 << 13, itmax=60000, tol=1e-10)
            print(f"lam={lam:5.3f} E={name:8s} kappa={kappa:.4f} max density={f.max():8.3f} min={f.min():.2e} it={it}")

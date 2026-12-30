"""Independent test of (6.2), (6.3) and of the endpoint statements of Section 6.
nu_E is computed deterministically (iteration of the distribution function on a grid, cubic interpolation).
N(E) is computed from the independent identity N(E) = nu_E(tan x > 0) (negative pivots of the LDL^t factorisation)."""
import numpy as np

PI = np.pi


class Nu:
    def __init__(self, E, lam, n=2**14, tol=1e-13, itmax=60000):
        self.E, self.lam, self.n = E, lam, n
        x = np.arange(n) * PI / n
        ys = []
        for v in (1.0, -1.0):
            a = E - lam * v
            y = x - PI / 2 + np.arctan2(a * np.sin(x) ** 2, 1 - a * np.sin(x) * np.cos(x))
            ys.append(y)
        # interpolation weights (periodic, cubic Lagrange)
        self.x = x
        W = []
        for y in ys:
            s = y / (PI / n)
            i = np.floor(s).astype(int)
            u = s - i
            w = np.stack([-u * (u - 1) * (u - 2) / 6, (u + 1) * (u - 1) * (u - 2) / 2,
                          -(u + 1) * u * (u - 2) / 2, (u + 1) * u * (u - 1) / 6])
            idx = np.stack([(i - 1) % n, i % n, (i + 1) % n, (i + 2) % n])
            W.append((w, idx, y))
        G = np.zeros(n)
        for it in range(itmax):
            new = -x / PI
            for w, idx, y in W:
                g = (w * G[idx]).sum(0) + y / PI
                new = new + 0.5 * (g - g[0])
            d = np.abs(new - G).max()
            G = new
            if d < tol:
                break
        self.it, self.res = it, d
        self.G = G

    def cdf(self, x):
        """lifted distribution function, F(x+pi)=F(x)+1, F(0)=0"""
        n = self.n
        s = x / (PI / n)
        i = np.floor(s).astype(int)
        u = s - i
        G = self.G
        g = (-u * (u - 1) * (u - 2) / 6 * G[(i - 1) % n] + (u + 1) * (u - 1) * (u - 2) / 2 * G[i % n]
             - (u + 1) * u * (u - 2) / 2 * G[(i + 1) % n] + (u + 1) * u * (u - 1) / 6 * G[(i + 2) % n])
        return g + x / PI

    def N(self):
        return float(self.cdf(np.array([PI / 2]))[0])

    def dens(self):
        G, n = self.G, self.n
        h = PI / n
        return (8 * (np.roll(G, -1) - np.roll(G, 1)) - (np.roll(G, -2) - np.roll(G, 2))) / (12 * h) + 1 / PI

    def Phi(self, t):
        """nu(tan <= t)"""
        return self.cdf(np.arctan(t)) - self.cdf(np.array([-PI / 2]))[0]


def rhs(nuEp, nuE, E, h, lam):
    """right side of (6.2): P(E - lam V <= tan th + tan th' < E - lam V + h)"""
    f = nuEp.dens()
    n = nuEp.n
    x = nuEp.x + 0.0
    x = np.where(x > PI / 2, x - PI, x)
    ok = np.abs(np.abs(x) - PI / 2) > 1e-9
    t = np.tan(np.where(ok, x, 0.0))
    tot = 0.0
    for v in (1.0, -1.0):
        c = E - lam * v
        val = np.where(ok, nuE.Phi(c + h - t) - nuE.Phi(c - t), 0.0)
        tot += 0.5 * np.sum(val * f) * PI / n
    return tot


def deriv(nuE, E, lam, h=1e-4):
    return (rhs(nuE, nuE, E - h, 2 * h, lam)) / (2 * h)


if __name__ == "__main__":
    print("increments: N(E')-N(E) against formula (6.2)")
    for lam, E, Ep in [(0.3, 0.7, 1.0), (0.3, -0.4, 1.7), (0.2, 0.0, 0.05), (0.2, 1.8, 2.15), (0.1, 0.3, 0.9), (0.5, 0.0, 2.0)]:
        a, b = Nu(E, lam), Nu(Ep, lam)
        print(f"lam={lam} E={E} E'={Ep}: N(E')-N(E)={b.N()-a.N():.8f}  formula={rhs(b, a, E, Ep-E, lam):.8f}"
              f"   (iterations {a.it},{b.it})  max density {a.dens().max():.3f},{b.dens().max():.3f}")
    print("derivative: finite difference of N against (6.3)")
    for lam, E in [(0.1, 0.5), (0.1, 0.1), (0.1, 0.0), (0.1, 1.5), (0.1, 1.95), (0.1, 2.0), (0.1, 2.05), (0.1, 2.0999)]:
        h = 1e-3
        a, b, c = Nu(E - h, lam), Nu(E, lam), Nu(E + h, lam)
        print(f"lam={lam} E={E}: FD={(c.N()-a.N())/(2*h):.7f}  formula={deriv(b, E, lam):.7f}   ||f||_2={np.sqrt((b.dens()**2).mean()*PI):.4f}"
              f"  sup f={b.dens().max():.4f}")

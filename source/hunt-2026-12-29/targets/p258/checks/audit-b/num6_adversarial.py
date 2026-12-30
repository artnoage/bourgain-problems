"""Adversarial test of (3.4)/(3.5): zeta_0 = 1, zeta_i = U_{V_i/sin k}(e^{i g_i k} zeta_{i-1}).
At every step i the value V_i in a finite set with c0 <= |V_i| <= C0 is chosen greedily so that the
integral of 1/|zeta_i| over [k1,k2] is as LARGE as possible (worst case for the claim).
Printed: ratios of consecutive integrals, compared with q0 = max Phi(v), c0 <= |v| <= C0/sigma.
Second part: the same with the choice that minimises the measure of {|zeta_m| >= 1}.
Numerics only, not a proof."""
import numpy as np

def Phi(v, n=200000):
    p = (np.arange(n) + .5) * 2 * np.pi / n
    return np.mean(1 / np.sqrt(1 - v * np.sin(2 * p) + v * v * np.sin(p) ** 2))

def run(K, m, vals, k1=0.8, k2=2.3, pts=24):
    n = int(pts * K ** m * (k2 - k1) / (2 * np.pi)) + 20001
    n = min(n, 24_000_000)
    k = k1 + (np.arange(n) + .5) * (k2 - k1) / n
    s = np.sin(k)
    z = np.ones(n, dtype=complex)
    old = np.mean(1 / np.abs(z))
    ratios, choice = [], []
    for i in range(1, m + 1):
        g = K if i == 1 else K ** i - K ** (i - 1)
        xi = np.exp(1j * g * k) * z
        best = None
        for v in vals:
            w = xi - (v / s) * xi.imag
            val = np.mean(1 / np.abs(w))
            if best is None or val > best[0]:
                best = (val, v, w)
        ratios.append(best[0] / old)
        choice.append(best[1])
        old, z = best[0], best[2]
    return ratios, choice, np.mean(np.abs(z) < 1), n

if __name__ == "__main__":
    c0, C0 = 0.5, 2.0
    vals = [-2, -1.5, -1, -.75, -.5, .5, .75, 1, 1.5, 2]
    sig = min(np.sin(0.8), np.sin(2.3))
    q0 = max(Phi(v) for v in np.linspace(c0, C0 / sig, 60))
    print("q0 = max Phi = %.5f  (Phi(c0)=%.5f, Phi(C0/sigma)=%.5f)" % (q0, Phi(c0), Phi(C0 / sig)))
    for K, m in [(4, 10), (6, 8), (8, 7), (12, 6), (16, 5), (32, 4)]:
        r, c, bad, n = run(K, m, vals)
        print("K=%2d m=%2d pts=%9d ratios" % (K, m, n), np.round(r, 4), "V:", c, "|{|zeta_m|<1}|/|I| = %.3f" % bad)

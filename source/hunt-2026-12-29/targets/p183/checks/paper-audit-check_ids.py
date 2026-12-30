"""N(E) = nu_E(tan x > 0) (Sturm), N'(E) formula of Theorem 3, Monte Carlo of eigenvalue counting. Ulam discretisation."""
import numpy as np, scipy.sparse as sp
def stationary(E, l, n=2**13, its=None):
    # cells [i h,(i+1)h) of R/pi Z, mass uniformly spread in the image interval
    h = np.pi/n; x = np.arange(n+1)*h
    rows, cols, vals = [], [], []
    for v in (1, -1):
        c = E - l*v
        X, Y = np.cos(x), np.sin(x)
        a, b = c*X - Y, X
        ph = np.unwrap(np.arctan2(b, a)*2)/2      # continuous lift of the image angle (degree one on P^1)
        lo, hi = ph[:-1], ph[1:]
        assert np.all(hi > lo)
        lo_i = np.floor(lo/h).astype(int); hi_i = np.floor(hi/h - 1e-12).astype(int)
        for i in range(n):
            L = hi[i]-lo[i]
            ks = np.arange(lo_i[i], hi_i[i]+1)
            ov = np.minimum(hi[i], (ks+1)*h) - np.maximum(lo[i], ks*h)
            ov = np.maximum(ov, 0)
            rows.append(ks % n); cols.append(np.full(len(ks), i)); vals.append(.5*ov/L)
    P = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    m = np.full(n, 1/n)
    for k in range(20000):
        m2 = P @ m; m2 /= m2.sum()
        if k % 20 == 0 and np.abs(m2-m).sum() < 1e-12: break
        m = m2
    return m2/h, h, k
def N_from(f, h): n = len(f); return f[:n//2].sum()*h
def Nprime(f, h, E, l):
    n = len(f); x = (np.arange(n)+.5)*h; t = np.tan(x); tot = 0
    # integrate over x with fine sub-sampling
    for v in (1, -1):
        for sub in (np.arange(16)+.5)/16:
            xx = (np.arange(n)+sub)*h; u = E - l*v - np.tan(xx)
            y = np.arctan(u) % np.pi; g = f[np.minimum((y/h).astype(int), n-1)]/(1+u*u)
            tot += .5*(f*g).sum()*h/16
    return tot
def mc(E1, E2, l, L=4*10**6, seed=0):
    rng = np.random.default_rng(seed); K = 400
    a1 = np.zeros(K); a2 = np.zeros(K); c1 = c2 = 0
    for j in range(L//K*1):
        V = rng.integers(0, 2, K)*2-1
        d1 = l*V-E1+a1; d2 = l*V-E2+a2
        c1 += (d1 < 0).sum(); c2 += (d2 < 0).sum(); a1 = -1/d1; a2 = -1/d2
    n = (L//K)*K; return c1/n, c2/n
if __name__ == "__main__":
    for l in (0.5, 0.3):
        print("lambda", l)
        for E in (0.0, 0.7, 1.4, 2-l, 1.9, 2.0, 2+l-0.05, 2+l):
            dE = 0.01
            f, h, k = stationary(E, l); fp, _, _ = stationary(min(E+dE, 2+l), l); fm, _, _ = stationary(E-dE, l)
            top = min(E+dE, 2+l)
            num = (N_from(fp, h)-N_from(fm, h))/(top-(E-dE))
            print(f"E={E:.3f} N={N_from(f,h):.5f}  dN/dE numerically={num:.5f}  formula={Nprime(f,h,E,l):.5f}  ||f||_2={np.sqrt((f**2).sum()*h):.3f} its={k}")
        c = mc(0.5, 1.0, l); fa, h, _ = stationary(0.5, l); fb, h, _ = stationary(1.0, l)
        print("  Monte Carlo N(0.5),N(1.0):", c, " Ulam:", N_from(fa, h), N_from(fb, h))

"""Stricter test of Section 5.4 of the audit (independent proof for V = lambda mu^2).
(1) Thouless formula against the direct growth: gamma from int log|E-E'| dnu(E') with nu computed by Sturm counts
    of a finite section at a FAR AWAY place (same Mirsky statistics) versus (1/N) log|psi_E(N+1)| on [1,N].
    If step 2 and step 4 are right the two functions of E agree in L^1 up to a small error.
(2) A counter test: for the shuffled potential (same density of ones, other pattern law) the two must DISAGREE.
Numerics only, not a proof."""
import numpy as np
from numba import njit, prange

def musq(a, n):
    """mu^2 on a+1..a+n by a segmented sieve."""
    s = np.ones(n, dtype=np.int8)
    top = int((a + n) ** .5) + 1
    pr = np.ones(top + 1, dtype=bool); pr[:2] = False
    for i in range(2, int(top ** .5) + 1):
        if pr[i]: pr[i * i::i] = False
    for p in np.nonzero(pr)[0]:
        q = int(p) * int(p)
        s[(-(a + 1)) % q::q] = 0
    return s

@njit(parallel=True)
def growth(V, Es):
    out = np.zeros(len(Es))
    for j in prange(len(Es)):
        E = Es[j]; a = 1.0; b = 0.0; L = 0.0
        for n in range(len(V)):
            a, b = (E - V[n]) * a - b, a
            if n % 16 == 0:
                r = (a * a + b * b) ** .5; L += np.log(r); a /= r; b /= r
        out[j] = (L + np.log((a * a + b * b) ** .5)) / len(V)
    return out

@njit(parallel=True)
def sturm(V, xs):
    """number of eigenvalues < x of the finite Jacobi matrix, for each x"""
    out = np.zeros(len(xs))
    for j in prange(len(xs)):
        x = xs[j]; c = 0; d = 1.0
        for n in range(len(V)):
            d = V[n] - x - (1.0 / d if n > 0 else 0.0)
            if d == 0.0: d = 1e-300
            if d < 0: c += 1
        out[j] = c / len(V)
    return out

if __name__ == "__main__":
    lam = 1.0
    N = 2_000_000
    A = 10 ** 12
    V1 = lam * musq(0, N).astype(float)
    V2 = lam * musq(A, N).astype(float)
    print("density of squarefree: %.6f (near 0), %.6f (near 10^12), 6/pi^2=%.6f" % (V1.mean() / lam, V2.mean() / lam, 6 / np.pi ** 2))
    rng = np.random.default_rng(1)
    V3 = V2.copy(); rng.shuffle(V3)
    grid = np.linspace(-2 - lam - .01, 2 + lam + .01, 6001)
    mid = .5 * (grid[1:] + grid[:-1])
    h = grid[1] - grid[0]
    Es = np.linspace(-1.9, 2.8, 236)
    g1 = growth(V1, Es)
    def logpot(V):
        F = sturm(V, grid); w = np.diff(F)
        res = np.zeros(len(Es))
        # exact integral of log|E-E'| over each small cell with constant density
        def G(u): 
            au = np.abs(u); return np.where(au > 0, u * np.log(np.where(au > 0, au, 1)) - u, 0.0)
        for i, E in enumerate(Es):
            res[i] = np.sum(w * (G(grid[1:] - E) - G(grid[:-1] - E)) / h)
        return res, w.sum()
    t2, m2 = logpot(V2); t3, m3 = logpot(V3)
    print("mass of dk on the grid: %.6f %.6f" % (m2, m3))
    print("mean |growth on [1,N] - log potential of dk from 10^12+[1,N]| = %.5f   (mean growth %.5f, min %.5f)" % (np.mean(np.abs(g1 - t2)), g1.mean(), g1.min()))
    print("same with the shuffled potential                             = %.5f   (mean %.5f)" % (np.mean(np.abs(g1 - t3)), t3.mean()))
    g2 = growth(V2, Es)
    print("mean |growth on [1,N] - growth on 10^12+[1,N]|               = %.5f" % np.mean(np.abs(g1 - g2)))

"""Pairs k = e_i - e_j (sum zero, |k|_1 = 2): compare the gap g = |E_i-E_j| with the largest component of the
gradient, G = max_x |phi_i(x)^2 - phi_j(x)^2|.  Question: can G be much smaller than g ?
(a) random potentials; (b) mirror-symmetric potentials (double-humped states).  Wronskian identity used as a check:
W(x)-W(x-1) = (E_j-E_i) phi_i(x) phi_j(x), W(x) = phi_i(x)phi_j(x+1)-phi_i(x+1)phi_j(x).  Illustration only."""
import numpy as np
rng = np.random.default_rng(3)
def run(n, sym, trials, B=2.0):
    worst = np.inf; mg = np.inf; werr = 0
    for _ in range(trials):
        V = rng.uniform(-B, B, n)
        if sym: V = np.where(np.arange(n) < n//2, V, V[::-1])
        H = np.diag(V)+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)
        E, P = np.linalg.eigh(H)
        S = P**2
        for i in range(n):
            for j in range(i+1, n):
                g = E[j]-E[i]
                if g < 1e-9: continue
                G = np.abs(S[:, i]-S[:, j]).max()
                mg = min(mg, g); worst = min(worst, G/g)
        i, j = 0, 1
        a = np.concatenate([[0], P[:, i], [0]]); b = np.concatenate([[0], P[:, j], [0]])
        W = a[:-1]*b[1:]-a[1:]*b[:-1]
        werr = max(werr, np.abs((W[1:]-W[:-1]) - (E[j]-E[i])*a[1:-1]*b[1:-1]).max())
    return worst, mg, werr
for n, sym, tr in ((12, False, 2000), (20, False, 1000), (12, True, 2000), (20, True, 1000), (30, True, 500)):
    w, mg, we = run(n, sym, tr)
    print(f"n={n} symmetric={sym}: min over pairs of G/gap = {w:.3f}; smallest gap met {mg:.1e}; Wronskian error {we:.1e}")

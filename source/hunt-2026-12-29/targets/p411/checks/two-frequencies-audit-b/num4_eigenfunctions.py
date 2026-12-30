"""Attempts to break Theorem 1: two almost Mathieu particles on a box, decay of all eigenvectors; independent, nearly equal and equal frequencies."""
import numpy as np, scipy.linalg as sl, sys
g = (np.sqrt(5) - 1) / 2; s2 = np.sqrt(2) - 1
def H2(L, lam, w, th, U):
    n = np.arange(-L, L + 1); m = len(n); D = np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)
    h1 = D + np.diag(2 * lam[0] * np.cos(2 * np.pi * (th[0] + n * w[0]))); h2 = D + np.diag(2 * lam[1] * np.cos(2 * np.pi * (th[1] + n * w[1])))
    N1, N2 = np.meshgrid(n, n, indexing='ij')
    return np.kron(h1, np.eye(m)) + np.kron(np.eye(m), h2) + np.diag(U(N1, N2).ravel()), N1.ravel(), N2.ravel()
def stats(L, lam, w, th, U):
    H, N1, N2 = H2(L, lam, w, th, U); e, V = sl.eigh(H, driver='evd'); res = []
    for j in range(len(e)):
        p = np.abs(V[:, j]); c = np.argmax(p); d = np.maximum(abs(N1 - N1[c]), abs(N2 - N2[c]))
        # smallest radius that contains mass 1-1e-6
        o = np.argsort(d); cum = np.cumsum(p[o] ** 2); res.append(d[o][np.searchsorted(cum, 1 - 1e-6)])
    res = np.array(res); near0 = int(np.sum(abs(e) < 1e-6))
    gaps = np.diff(e); return dict(max_radius=int(res.max()), mean_radius=round(res.mean(), 2), n=len(e), E_near_0=near0, min_gap=float(gaps.min()), max_radius_near0=int(res[abs(e) < 1e-3].max()) if np.any(abs(e) < 1e-3) else None)
L = int(sys.argv[1]) if len(sys.argv) > 1 else 20
zero = lambda a, b: 0. * a
diag = lambda a, b: .05 * (a == b); anti = lambda a, b: .05 * np.exp(-abs(a - b)); per = lambda a, b: .05 * ((a + b) % 2)
for lam in ((2., 2.), (1.5, 1.5)):
    for nm, w in (("independent", (g, s2)), ("near, |w1-w2| = 1e-2", (g, g + 1e-2 * np.sqrt(3) / 2)), ("equal", (g, g))):
        for thn, th in (("theta2 = theta1+1/2", (.137, .637)), ("generic", (.137, .271))):
            for un, U in (("U=0", zero), ("contact .05", diag), ("exp .05", anti), ("period 2 .05", per)):
                print("lam", lam, "|", nm, "|", thn, "|", un, "|", stats(L, lam, w, th, U), flush=True)

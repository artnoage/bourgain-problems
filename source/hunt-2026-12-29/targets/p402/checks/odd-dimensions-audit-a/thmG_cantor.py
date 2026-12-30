# Theorem G, p=1, d=2 (and d=3 with product quadrature), Lambda = Cantor-type set in S^1 (two pieces, on opposite arcs of length 1).
# True neighbourhoods Lambda(r) in S^d are used (dist in R^{d+1}), not product sets.
import numpy as np, sys
from thmG_circle import chi
def cantor(level, a, alph=(0, 2), L=1.0):
    x = np.array([0.0]); s = 1.0
    for _ in range(level):
        s /= a; x = np.concatenate([x + k * s for k in alph])
    return L * x, L * s
def lam_points(a, alph, r):
    lev = 1
    while a ** -lev > r / 4: lev += 1
    x, s = cantor(lev, a, alph)
    x = np.concatenate([x, x + s])          # both end points
    x = np.unique(np.concatenate([x - 0.5, x - 0.5 + np.pi]))
    return x
def nodes_1d(dist, lo, hi, step):
    n = int(np.ceil((hi - lo) / step)); g = lo + (np.arange(n) + 0.5) * (hi - lo) / n
    return g, (hi - lo) / n
def opnorm(A):
    return np.linalg.norm(A, 2) if min(A.shape) < 1500 else power(A)
def power(A, it=60):
    v = np.random.default_rng(0).normal(size=A.shape[1]) + 0j
    for _ in range(it):
        w = A @ v; v = (w.conj() @ A).conj(); s = np.linalg.norm(v); v /= s
    return np.sqrt(s)
def run(a, alph, h, rho, C1=1.0, ppw=5.0):
    r = C1 * h ** rho
    lam = lam_points(a, alph, r)
    step = h / ppw
    M = int(2 * np.pi / step); th = 2 * np.pi * (np.arange(M) + 0.5) / M; dth = 2 * np.pi / M
    def dist_circle(t):      # angular distance to lambda set
        i = np.searchsorted(lam, t); best = np.full(t.shape, 9.0)
        for sh in (-2 * np.pi, 0, 2 * np.pi):
            tt = t + sh; i = np.clip(np.searchsorted(lam, tt), 1, len(lam) - 1)
            best = np.minimum(best, np.minimum(np.abs(tt - lam[i - 1]), np.abs(tt - lam[i])))
        return best
    dd = dist_circle(th)
    X1 = th[2 * np.sin(np.minimum(dd, np.pi) / 2) <= r]
    D2 = 2 - 2 * np.cos(X1[:, None] - X1[None, :])
    B1 = (2 * np.pi * h) ** -0.5 * np.exp(1j / h * np.log(np.maximum(D2, 1e-300))) * chi(D2) * dth
    n1 = opnorm(B1)
    # d=2 : z in (-r,r)
    nz = 8
    z, w = np.polynomial.legendre.leggauss(nz); z = z * r; w = w * r
    pts = []; wt = []
    for zi, wi in zip(z, w):
        b = np.sqrt(1 - zi ** 2)
        # dist^2((b e^{i th}, z), e^{i lam}) = 2-2 b cos(th-lam)
        ok = 2 - 2 * b * np.cos(np.minimum(dd, np.pi)) <= r * r
        t = th[ok]; pts.append(np.stack([b * np.cos(t), b * np.sin(t), np.full(t.shape, zi)], 1)); wt.append(np.full(t.shape, wi * dth))
    P = np.concatenate(pts); W = np.concatenate(wt)
    D2 = np.maximum(2 - 2 * P @ P.T, 0)
    B2 = (2 * np.pi * h) ** -1.0 * np.exp(1j / h * np.log(np.maximum(D2, 1e-300))) * chi(D2) * np.sqrt(W)[:, None] * np.sqrt(W)[None, :]
    n2 = opnorm(B2)
    return n1, n2, len(X1), len(P), r
if __name__ == "__main__":
    for (a, alph, name) in ((3, (0, 2), "delta=0.63"), (4, (0, 3), "delta=0.5"), (2, (0, 1), "arc, delta=1")):
        for rho in (1.0, 0.75):
            prev = None
            for h in (1/27, 1/81, 1/243, 1/729):
                if a == 2 and h < 1/300: print(f"{name} rho={rho} h=1/729: skipped (needs more memory than available)"); continue
                n1, n2, m1, m2, r = run(a, alph, h, rho)
                q = n2 / (h ** -0.5 * r * n1)
                s = f"{name} rho={rho} h=1/{round(1/h)}: N1={n1:.4f} N2={n2:.5f}  N2/(h^-1/2 r N1)={q:.4f}  sizes {m1},{m2}"
                if prev: s += f"  local exponents: N1 {np.log(n1/prev[0])/np.log(1/3):.3f}, N2 {np.log(n2/prev[1])/np.log(1/3):.3f}, difference {np.log(n2*prev[0]/(prev[1]*n1))/np.log(1/3):.3f} (Theorem: 1/2-(1-rho)={0.5-(1-rho):.2f} at this rho)"
                print(s); sys.stdout.flush(); prev = (n1, n2)

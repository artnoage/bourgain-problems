# Lemma 2.2, third and sharpest test.  Solve for rho = 0 by least squares while V_x, V_q >= v0 is enforced by a penalty.
#   LEMMA    2p >= d : the lemma says rho >= c v0^2, so the solver must get stuck at a positive value of rho.
#   CONTROL  2p <  d : configurations with rho = 0 and V_x, V_q >= v0 exist, so the solver should find them (rho ~ 1e-9 or less).
# Volumes are normalised by the norms of the rows, so that v0 is meaningful in every dimension.
import numpy as np, sys
from scipy.optimize import least_squares
rng = np.random.default_rng(7)
R = 3.0

def lift(P):
    A = np.concatenate([P, (P ** 2).sum(1, keepdims=True), np.ones((len(P), 1))], 1)
    return A / np.linalg.norm(A, axis=1, keepdims=True)

def vol(P):
    return np.prod(np.linalg.svd(lift(P), compute_uv=False))

def cross(X, Q):
    m = ((X[:, None] - Q[None]) ** 2).sum(-1)
    return m, m * m[0, 0] / (m[:, :1] * m[:1, :]) - 1

def residual(z, N, d, v0):
    X, Q = z[:N * d].reshape(N, d), z[N * d:].reshape(N, d)
    m, c = cross(X, Q)
    pen = [max(0.0, np.log(v0 / max(vol(X), 1e-300))), max(0.0, np.log(v0 / max(vol(Q), 1e-300)))]
    box = np.maximum(0, np.concatenate([np.linalg.norm(X, axis=1), np.linalg.norm(Q, axis=1)]) - R)
    sep = np.maximum(0, 1 / R - np.sqrt(m)).ravel()
    return np.concatenate([c[1:, 1:].ravel(), pen, box, sep])

def run(d, p, label, v0, trials):
    N = p + 2; best = []
    for _ in range(trials):
        z = rng.normal(size=2 * N * d) * 1.0
        try:
            s = least_squares(residual, z, args=(N, d, v0), method="trf", max_nfev=400, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        except Exception:
            continue
        X, Q = s.x[:N * d].reshape(N, d), s.x[N * d:].reshape(N, d)
        m, c = cross(X, Q); a, b = vol(X), vol(Q)
        ok = a >= 0.9 * v0 and b >= 0.9 * v0 and np.sqrt(m.min()) >= 0.9 / R and max(np.linalg.norm(X, axis=1).max(), np.linalg.norm(Q, axis=1).max()) <= 1.1 * R
        if ok: best.append((np.abs(c).max(), a, b))
    best.sort()
    q = [f"{t[0]:.2e}" for t in best[:3]]
    print(f"{label} d={d} p={p} n+1={N} points, V_x,V_q >= {v0:g}: {len(best)}/{trials} admissible runs; smallest rho: {', '.join(q)}"
          + (f";  rho/(V_x V_q) of the best run = {best[0][0] / (best[0][1] * best[0][2]):.2e}" if best else ""), flush=True)

if __name__ == "__main__":
    for v0 in (1e-1, 1e-2, 1e-3):
        for d in range(2, 7): run(d, (d + 1) // 2, "LEMMA  ", v0, 40)
        for d in range(3, 7): run(d, (d - 1) // 2, "CONTROL", v0, 40)

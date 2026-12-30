"""Cheap attacks on Lemma A.3 and on Lemma 4 of the addendum to [B] (numerics, not a proof).

(1) V = m + t cos x with t = 3 pi^2/8: with the even coefficients alone 1+E is singular
    (Remark 2).  With the odd coefficients i <= Jstar added, Lemma A.3 claims bounded
    solutions e, e' of |B e + B' e' - eps| <= 1/16 for all sign vectors eps supported in
    j <= J, with a bound which does not depend on J and N.  We compute the smallest
    possible sup-norm by linear programming.
(2) V = A + G^2 (x-pi/2)^2 with A antisymmetric: 1+E must be invertible for large G.
"""
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(1)


def spectrum(Vfun, Nbas, Nx=6000):
    x = (np.arange(Nx) + 0.5) * np.pi / Nx
    w = np.pi / Nx
    phi = np.sqrt(2 / np.pi) * np.sin(np.outer(np.arange(1, Nbas + 1), x))
    H = (phi * (Vfun(x) * w)) @ phi.T
    H = 0.5 * (H + H.T) + np.diag(np.arange(1, Nbas + 1, dtype=float) ** 2)
    ev, U = np.linalg.eigh(H)
    return x, w, ev, (U.T @ phi)


def matrices(Vfun, N, Nbas=400, shift=0.0):
    x, w, ev, psi = spectrum(Vfun, Nbas)
    ev = ev + shift
    assert ev[0] > 0
    lam = np.sqrt(ev[:N])
    p2 = psi[:N] ** 2 * w
    i = np.arange(1, N + 1)
    ce = np.cos(2 * np.outer(x, i))
    co = np.cos(np.outer(x, 2 * i - 1))
    B = -(2 * i) * (p2 @ ce) / lam[:, None]
    Bp = -(2 * i) * (p2 @ co) / lam[:, None]
    return B, Bp


def best_residual(B, Bp, eps, J, Js, bound):
    """smallest sup-norm of the residual with |e|,|e'| <= bound; None if every solver fails"""
    N = B.shape[0]
    A = np.hstack([B[:, :J], Bp[:, :Js]]) if Js > 0 else B[:, :J]
    n = A.shape[1]
    one = np.ones((N, 1))
    G = np.vstack([np.hstack([A, -one]), np.hstack([-A, -one])])
    h = np.concatenate([eps, -eps])
    c = np.zeros(n + 1)
    c[-1] = 1.0
    for method in ("highs", "highs-ds", "highs-ipm"):
        r = linprog(c, A_ub=G, b_ub=h, bounds=[(-bound, bound)] * n + [(0, None)], method=method)
        if r.status == 0:
            z = r.x[:-1]
            return max(np.abs(A @ z - eps).max(), 0.0)   # recomputed, not the solver's value
    return None


def min_sup_norm(B, Bp, eps, J, Js, tol=1 / 16, big=200.0):
    """smallest bound for |e|,|e'| with residual <= tol, by bisection.
    Returns inf only if the residual stays > tol with |e|,|e'| <= big, and nan if a solver fails."""
    r = best_residual(B, Bp, eps, J, Js, big)
    if r is None:
        return np.nan
    if r > tol:
        return np.inf
    lo, hi = 0.0, big
    while hi - lo > 0.01 * max(1.0, lo):
        mid = 0.5 * (lo + hi) if hi < 8 else np.sqrt(max(lo, 0.5) * hi)
        r = best_residual(B, Bp, eps, J, Js, mid)
        if r is None:
            return np.nan
        lo, hi = (lo, mid) if r <= tol else (mid, hi)
    return hi


def report(B, Bp, J, Js, trials=12):
    vals = []
    for _ in range(trials):
        eps = np.zeros(B.shape[0])
        eps[:J] = rng.choice([-1, 0, 1], size=J)
        vals.append(min_sup_norm(B, Bp, eps, J, Js))
    vals = np.array(vals)
    fin = vals[np.isfinite(vals)]
    return "worst finite sup-norm %s | residual > 1/16 even with |e|,|e'|<=200: %d of %d | solver failures: %d" % (
        "%.3f" % fin.max() if len(fin) else "  -  ", int(np.isinf(vals).sum()), trials, int(np.isnan(vals).sum()))


print("(1) V = 6 + (3 pi^2/8) cos x: smallest sup-norm of (e,e') over random sign vectors")
t = 3 * np.pi ** 2 / 8
B, Bp = matrices(lambda x: 6 + t * np.cos(x), 80)
print("    smallest singular value of B (even only), N=80: %.2e" % np.linalg.svd(B)[1][-1])
for J in (10, 20, 40):
    for Js in (0, 1, 2, 4, 10):
        print("    J=%2d  odd parameters i<=%2d : %s" % (J, Js, report(B, Bp, J, Js)))

print("(1b) a rough large potential in the case (F)")
c = rng.normal(size=12)
rough = lambda x: 25 + 8 * np.sign(np.sin(5 * x + 1)) + sum(c[k] * 3 * np.cos((k + 1) * x) for k in range(12))
B, Bp = matrices(rough, 80)
print("    smallest singular value of B (even only): %.3e" % np.linalg.svd(B)[1][-1])
for J in (10, 20, 40):
    print("    J=%2d  odd parameters i<=10 : %s" % (J, report(B, Bp, J, 10)))

print("(2) Lemma 4 of the addendum to [B]: S = G^2 (x-pi/2)^2, V = A + S with A antisymmetric, w_m the dual functions of psi_j(S)^2.")
print("    M_mj = int psi_j(V)^2 w_m dx; the lemma needs sup_m |c_m - ...|, i.e. r = sup_m sum_j |M_mj - delta_mj| < 1, r <= C a^2 G^(-2/3).")


def cosine_moments(Vfun, N, Nbas, Nx=9000):
    x, w, ev, psi = spectrum(Vfun, Nbas, Nx)
    return (psi[:N] ** 2 * w) @ np.cos(2 * np.outer(x, np.arange(1, N + 1)))


for name, A in (("A = 3 cos x", lambda x: 3 * np.cos(x)), ("A = 6 sign(pi/2-x)", lambda x: 6 * np.sign(np.pi / 2 - x))):
    for G in (5, 10, 20, 40):
        row = []
        for N in (120, 180):
            CS = cosine_moments(lambda x: G ** 2 * (x - np.pi / 2) ** 2, N, 500)
            CV = cosine_moments(lambda x: A(x) + G ** 2 * (x - np.pi / 2) ** 2, N, 500)
            Mt = np.linalg.solve(CS.T, CV.T).T      # M^T = C(V) C(S)^{-1}
            h = N // 2                               # rows and columns away from the cut-off
            R = np.abs(Mt - np.eye(N))[:h, :h]
            row.append((R.sum(0).max(), R.max()))
        print("    %-20s G=%2d  r (N=120): %.4f  r (N=180): %.4f   largest entry %.2e  r*G^(2/3): %.3f"
              % (name, G, row[0][0], row[1][0], row[1][1], row[1][0] * G ** (2 / 3)))

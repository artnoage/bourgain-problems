"""
Lower tail of the smallest singular value for q=2 near the worst known deterministic
potential (V = 0, energies e and -e, M_{-e} = -M_e), and search for bad potentials.
Double precision; the tail thresholds stay far above rounding errors. Evidence only.
"""
import math
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(5)


def Jq(q):
    return 2 * q * (int(math.floor(math.log2(q))) + 1)


def smin_batch(e, M, V):
    """V: (n, J) ; returns smallest singular value of (psi_i(j)^2)_{j<=J}"""
    n, J = V.shape
    q = len(e)
    p0 = np.broadcast_to(np.array(M, float), (n, q)).copy()
    p1 = np.ones((n, q))
    A = np.empty((n, J, q))
    for j in range(J):
        A[:, j, :] = p1 ** 2
        p0, p1 = p1, (np.array(e)[None, :] - V[:, j][:, None]) * p1 - p0
    G = np.einsum('nji,njk->nik', A, A)
    if q == 2:
        # det/trace is accurate enough when the ratio is not tiny; use svd for the small ones
        s = np.linalg.svd(A, compute_uv=False)[:, -1]
    else:
        s = np.linalg.svd(A, compute_uv=False)[:, -1]
    return s


print("== lower tail, q=2, J=8, energies +-0.5, M=+-0.4, V uniform on [-B,B] ==")
for B in (0.2, 1.0):
    n, tot = 400000, 10
    allv = []
    for _ in range(tot):
        V = rng.uniform(-B, B, size=(n, 8))
        allv.append(smin_batch([0.5, -0.5], [0.4, -0.4], V))
    s = np.sort(np.concatenate(allv))
    print(" B=%.1f  samples %d  min s = %.3e" % (B, len(s), s[0]))
    qs = [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1]
    xs = [s[int(p * len(s))] for p in qs]
    print("   quantiles:", ["P=%.0e: %.3g" % (p, x) for p, x in zip(qs, xs)])
    print("   local tail exponents d log P / d log s:",
          [round((math.log(qs[i + 1]) - math.log(qs[i])) / (math.log(xs[i + 1]) - math.log(xs[i])), 2) for i in range(len(qs) - 1)])

print("== minimisation of s over v in [-1,1]^(J-1), Nelder-Mead/L-BFGS from random starts ==")
for q in (2, 3, 4):
    J = Jq(q)
    for kind in ("generic", "+-pairs"):
        if kind == "generic":
            e = np.array([-1.3, 0.2, 0.9, 1.7])[:q]
            M = np.array([0.5, -0.3, 0.8, 0.1])[:q]
        else:
            e = np.array([0.5, -0.5, 1.2, -1.2])[:q]
            M = np.array([0.4, -0.4, 0.9, -0.9])[:q]
        best = np.inf
        sols = []
        def f(x):
            V = np.clip(np.tanh(x), -1, 1)[None, :]
            return math.log(max(smin_batch(e, M, V)[0], 1e-300))
        for st in range(30):
            x0 = rng.normal(size=J) * (0.6 if st else 0.0)
            r = minimize(f, x0, method="L-BFGS-B", options=dict(maxiter=400))
            sols.append(r.fun)
        sols.sort()
        print(" q=%d J=%d %-8s log10 of the minima found: %s" % (q, J, kind, [round(x / math.log(10), 2) for x in sols[:6]]))

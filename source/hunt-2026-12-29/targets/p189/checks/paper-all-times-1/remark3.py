"""Remark 3 of Section 11.4: four sites forming a unit square inside a larger box in Z^2.
Minimise over the four potentials on the square the max-norm of the gradient of l_a+l_b-l_c-l_d, for the four
eigenfunctions living on the square, for random (fixed) potentials outside."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5)

def ham(L, V):
    n = L * L
    H = np.zeros((n, n))
    for i in range(L):
        for j in range(L):
            a = i * L + j
            if i + 1 < L:
                b = a + L; H[a, b] = H[b, a] = 1
            if j + 1 < L:
                b = a + 1; H[a, b] = H[b, a] = 1
    H[np.diag_indices(n)] = V
    return H

def four(L, V, sq):
    lam, U = np.linalg.eigh(ham(L, V))
    w = (U[sq, :] ** 2).sum(axis=0)
    idx = np.argsort(-w)[:4]
    return lam[idx], U[:, idx], w[idx]

def best(lam, U):
    # best signs: split of the four into two pairs with smallest gradient
    out = []
    for (a, b, c, d) in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        g = U[:, a] ** 2 + U[:, b] ** 2 - U[:, c] ** 2 - U[:, d] ** 2
        out.append((np.abs(g).max(), lam[a] + lam[b] - lam[c] - lam[d]))
    return min(out)

for L, W in ((2, 10.), (6, 10.), (6, 30.), (6, 130.), (7, 130.)):
    res = []
    for trial in range(6):
        V0 = rng.uniform(0, W, L * L)
        i0 = L // 2 - 1
        sq = [i0 * L + i0, i0 * L + i0 + 1, (i0 + 1) * L + i0 + 1, (i0 + 1) * L + i0]
        def fun(v):
            V = V0.copy(); V[sq] = v
            lam, U, w = four(L, V, sq)
            return best(lam, U)[0]
        m = 9.
        for st in range(12):
            p, q = rng.uniform(0, W, 2)
            if st % 2: q = p + rng.normal() * 2
            r = minimize(fun, np.array([p, q, p, q]) + 0.01 * rng.normal(size=4), method='Nelder-Mead',
                         options=dict(maxiter=4000, xatol=1e-13, fatol=1e-16))
            m = min(m, r.fun)
        res.append(m)
    print('L=%d W=%g  min over 4 potentials of max|gradient|: ' % (L, W), ['%.2e' % x for x in res], flush=True)

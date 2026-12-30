"""
Thin-plank criterion for Lemma 6.1.  For v_l = exp(-|pi_l(y-q)|^2/w^2), pi_l = orthogonal projection onto the thin directions,
   P_t(prod v_l^a)(0) / prod (P_t v_l(0))^a  ~  c(w) exp( -( |q|^2 - a sum_l |pi_l q|^2 )/(4t) ),
which is bounded in q iff  a * lambda_max(sum_l pi_l) <= 1.  Exactly transversal case: sum pi_l = (k-1) I, i.e. a <= 1/(k-1).
Here: maximum of a*lambda_max over the perturbations of size mu that test_lemma61.py allows.
"""
import numpy as np
from scipy.optimize import minimize

def normals(n, f, T):
    c = [j for j in range(n) if j not in f]
    A = np.zeros((len(c), n)); A[np.arange(len(c)), c] = 1.0
    for q, j in enumerate(f):
        A[:, j] = -T[q]
    return A

def crit(n, fam, mu, x):
    S = np.zeros((n, n)); i = 0
    for f in fam:
        m = n - len(f); d = x[i:i + len(f) * m].reshape(len(f), m); i += len(f) * m
        T = mu * d / np.maximum(1.0, np.linalg.norm(d, axis=1, keepdims=True))
        A = normals(n, f, T); S += A.T @ np.linalg.solve(A @ A.T, A)
    return np.linalg.eigvalsh(S)[-1]

rng = np.random.default_rng(0)
print('lambda_max(sum pi_l) over all admitted perturbations; bounded iff a*lambda_max <= 1')
for name, n, fam, avals in (('n=3 k=3 tubes', 3, [[0], [1], [2]], (.35, .45)), ('n=3 k=2 planks(0,1)+tube', 3, [[0, 1], [2]], (.7, .9)),
                            ('n=4 k=3 planks(0,1)+2 tubes', 4, [[0, 1], [2], [3]], (.35, .45))):
    N = sum(len(f) * (n - len(f)) for f in fam)
    for mu in (.02, .1, .3):
        best = max(-minimize(lambda x: -crit(n, fam, mu, x), rng.normal(size=N) * 2, method='Nelder-Mead',
                             options=dict(maxiter=6000, maxfev=6000, xatol=1e-7, fatol=1e-10)).fun for _ in range(12))
        print('%-28s mu=%.2f lambda_max=%.4f : ' % (name, mu, best) + ', '.join('a=%.2f -> %.3f %s' % (a, a * best, 'bounded' if a * best <= 1 else 'UNBOUNDED') for a in avals))

"""Kramers coins of forced.py: are they in G and M?  smallest distance of two eigenvalues of D(k)C over the torus (grid + local search),
principal minors m_13, m_14, m_23, m_24, and distance of the levels."""
import numpy as np
from scipy.optimize import minimize
from walk import *
rng = np.random.default_rng(5)
V = np.zeros((4, 4)); V[1, 0] = 1; V[0, 1] = -1; V[3, 2] = 1; V[2, 3] = -1
def ev(C, k):
    d = np.exp(1j * np.array([k[0], -k[0], k[1], -k[1]]))
    return np.linalg.eigvals(d[:, None] * C)
def gap(C, k):
    e = ev(C, k); return min(abs(e[i] - e[j]) for i in range(4) for j in range(i))
for t in range(4):
    A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); A = A + A.conj().T
    X = 1j * A; X = (X + V @ X.conj() @ V.T) / 2
    lam, Q = np.linalg.eig(X); C = Q @ np.diag(np.exp(lam)) @ np.linalg.inv(Q)
    g = np.linspace(0, 2 * np.pi, 121)[:-1]
    vals = sorted((gap(C, (a, b)), a, b) for a in g for b in g)
    best = min(minimize(lambda k: gap(C, k), v[1:], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12)).fun for v in vals[:40:4])
    m = [abs(np.linalg.det(C[np.ix_(I, I)])) for I in ((0, 2), (0, 3), (1, 2), (1, 3))]
    print('Kramers coin %d: min over the torus of the distance of two eigenvalues %.4f; |m_13|,|m_14|,|m_23|,|m_24| = %s' % (t, best, np.round(m, 4)))

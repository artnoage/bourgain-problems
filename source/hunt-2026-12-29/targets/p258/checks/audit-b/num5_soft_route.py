"""Illustration (not proof): L^1(dE) convergence of (1/N) log|psi_E(N+1)| for V = mu^2 (squarefree indicator),
and total variation distance of pattern frequencies of mu^2 on [1,N] from their limit (N = 2*10^7 as reference)."""
import numpy as np
from sympy import primerange
from numba import njit, prange

NN = 2*10**7
sq = np.ones(NN+1, dtype=np.int8); sq[0] = 0
for p in primerange(2, int(NN**.5)+1):
    sq[p*p::p*p] = 0

@njit(parallel=True)
def logpsi(V, lam, Es, marks):
    out = np.zeros((len(Es), len(marks)))
    for e in prange(len(Es)):
        E = Es[e]; a = 0.0; b = 1.0; L = 0.0; j = 0
        for i in range(1, marks[-1]+1):
            a, b = b, (E-lam*V[i])*b-a
            r2 = a*a+b*b
            if r2 > 1e200 or r2 < 1e-200:
                r = r2**.5; a /= r; b /= r; L += np.log(r)
            if i == marks[j]:
                out[e, j] = (L+np.log(abs(b)))/i; j += 1
    return out

marks = np.array([10**3, 10**4, 10**5, 10**6, 10**7])
# midpoint grid with random shifts inside the cells: Monte Carlo estimate of the integral over I=[-1.9,1.9]
rng = np.random.default_rng(3)
M = 512
Es = -1.9+3.8*(np.arange(M)+rng.random(M))/M
for lam in (1.0, 2.5):
    A = logpsi(sq, lam, Es, marks)
    ref = A[:, -1]
    print('lam', lam, ' ||(1/N)log|psi_E(N+1)| - ref||_L1(I) for N=10^3..10^6:', np.round(3.8*np.abs(A[:, :-1]-ref[:, None]).mean(0), 5),
          ' min ref', round(ref.min(), 4), ' mean ref', round(ref.mean(), 4))

for w in (5, 9, 13):
    code = np.zeros(NN-w, dtype=np.int64)
    for j in range(w): code += (sq[1+j:NN-w+1+j].astype(np.int64) << j)
    refc = np.bincount(code, minlength=1 << w)/len(code)
    row = []
    for N in (10**3, 10**4, 10**5, 10**6):
        f = np.bincount(code[:N], minlength=1 << w)/N
        row.append(0.5*np.abs(f-refc).sum())
    print('TV distance of patterns of length', w, 'for N=10^3..10^6:', np.round(row, 5))

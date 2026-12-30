"""continue the largest branch found (seed 2) to large lambda"""
import sys, time
import numpy as np
import t3b_homotopy_lib as H
from t3_twovar import *
seed = int(sys.argv[1]); start = sys.argv[2]; lam0 = float(sys.argv[3])
H.rng = np.random.default_rng(5000 + seed)
S = np.load(start); M = len(S)


def real_basis(S, xi):
    th = lambda v: np.conj(S @ v)
    B = [xi / np.linalg.norm(xi)]
    r = np.random.default_rng(3)
    while len(B) < M:
        v = r.normal(size=M) + 1j * r.normal(size=M)
        v = v + th(v)
        for _ in range(2):
            for b in B:
                v = v - np.real(np.vdot(b, v)) * b
        if np.linalg.norm(v) > 1e-6:
            B.append(v / np.linalg.norm(v))
    return np.array(B).T


# recover E from S xi = conj(xi): row x gives E
best = None
for E in np.linspace(-1, 1, 200001):
    pass
    break
# S(e1+e2+e4+e5) - conj = S (E+i) e_0 - (E-i) e_0  -> solve for E
u = np.zeros(M, complex); u[[1, 2, 4, 5]] = 1
lhs = S @ u - u
# S e0 (E+i) - (E-i) e0 = lhs   linear in E
a = S[:, 0].copy(); a[0] -= 1
b = 1j * S[:, 0].copy(); b[0] += 1j
E = float(np.real(np.vdot(a, lhs - b) / np.vdot(a, a)))
xi = xi_vec(M, E)
print('E', E, 'residual', np.abs(S @ xi - xi.conj()).max())
Q = real_basis(S, xi)
assert np.abs(make_S(Q) - S).max() < 1e-7
lam = lam0
t0 = time.time()
while lam < 3e5:
    best, Q, E = H.optimise(Q, E, M, lam, 20000, 2500)
    print(f'seed {seed} lambda={lam:9.0f}: sup R >= {best:.4e} lambda*R = {lam * best:8.3f}  lambda^(1/2) R = {lam ** .5 * best:7.3f}  lambda*R/log(lambda) = {lam * best / np.log(lam):.3f} E={E:.3f} [{time.time() - t0:.0f} s]', flush=True)
    np.save(f'branch_{seed}_{int(lam)}.npy', make_S(Q))
    lam *= 2

# Illustration (not a proof) of the remark on the Gaussian cotype 2 constant (Finding 8 / Section 9 of AUDIT-TREES-WITH-LINEAR-CONDITIONS.md):
# F = R^k with the unit ball B = conv{+-eps_1,...,+-eps_m}, eps_j random sign vectors, log m = R = k/log k.
# ||g||_F = min sum|c_j| subject to sum c_j eps_j = g (linear program).
import numpy as np, sys, time
from scipy.optimize import linprog
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
reps = int(sys.argv[2]) if len(sys.argv) > 2 else 20
print('%3s %7s %6s %9s %9s %9s %11s %14s %10s' % ('k', 'm', 'log2m', 'E|g|_F', 'E|g|_inf', 'min|e_i|', 'sqrt(k)/E', 'sqrt(1+log2m)', 'quotient'))
for k in [6, 8, 12, 16, 20, 24, 28, 32, 36, 40]:
    R = k / np.log(k); m = int(np.ceil(np.exp(R)))
    E = rng.integers(0, 2, size=(m, k)) * 2. - 1
    if np.linalg.matrix_rank(E) < k:
        print(k, m, 'rank deficient, skipped'); continue
    def norm(z):
        r = linprog(np.ones(2 * m), A_eq=np.hstack([E.T, -E.T]), b_eq=z, bounds=(0, None), method='highs')
        assert r.status == 0; return r.fun
    t0 = time.time()
    G = rng.normal(size=(reps, k)); a = np.mean([norm(g) for g in G]); b = np.mean(np.max(np.abs(G), axis=1))
    mi = min(norm(np.eye(k)[i]) for i in range(min(k, 6)))
    l = np.log(2 * m)
    print('%3d %7d %6.2f %9.4f %9.4f %9.4f %11.4f %14.4f %10.4f' % (k, m, l, a, b, mi, np.sqrt(k) / a, np.sqrt(1 + l), np.sqrt(k) / a / np.sqrt(1 + l)), flush=True)

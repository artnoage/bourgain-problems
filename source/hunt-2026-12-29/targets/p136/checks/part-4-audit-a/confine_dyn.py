"""
Sanity test of the mechanism (not a proof): 13 modes of Z^2, G with (DC), F6 = all S=0 sextics of the box with coefficients
of modulus 1 (random phases).  Scaled system (20.1).  Trivial time eta^{-2}.  Integrate to eta^{-3}.
 (1) lambda = 1  : the actions should stay close to their initial values far beyond eta^{-2} (convexity)
 (2) lambda = 0  : the same F6 moves the actions by O(1) within the time ~ eta^{-2}
"""
import numpy as np, time
from energy_test import *
from energy_dyn import run

modes = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if a * a + b * b <= 4]
L = len(modes); A = np.array(modes); w0 = np.array([om(n) for n in modes])
rng = np.random.default_rng(21)
N6, M6 = tuples(modes, 3)
S = (A[N6][:, :, :, None] * A[N6][:, :, None, :]).sum(1) - (A[M6][:, :, :, None] * A[M6][:, :, None, :]).sum(1)
res = (np.abs(S).sum((1, 2)) == 0)
nontr = np.array([sorted(a) != sorted(b) for a, b in zip(N6[res].tolist(), M6[res].tolist())])
R = np.where(res)[0][nontr]
f = symmetrized_random(N6[R], M6[R], rng); f = f / np.abs(f)
N4, M4 = tuples(modes, 2)
v0 = rng.normal(size=L) + 1j * rng.normal(size=L); v0 *= 2.0 / np.abs(v0).sum()
print("number of (ordered) resonant sextics", len(R), " |J(0)|_2 =", np.sqrt((np.abs(v0) ** 4).sum()))
for lam in (1.0, 0.0):
    c4 = np.full(len(N4), lam / 2, complex)
    for eta in (0.2, 0.1, 0.05):
        T = eta ** -3; h = 0.02; ns = int(T / h); nout = max(1, ns // 4000)
        t0 = time.time()
        o = run(v0.astype(np.complex128), w0, N4, M4, c4, N6[R], M6[R], f.astype(np.complex128), eta, h, ns, nout)
        J = np.abs(o) ** 2; tt = np.arange(len(o)) * nout * h
        d = np.sqrt(((J - J[0]) ** 2).sum(1))
        line = "  ".join("t<=%s: %.4f" % (nm, d[tt <= tm * 1.0001].max()) for nm, tm in (("1/eta", 1 / eta), ("eta^-2", eta ** -2), ("eta^-2.5", eta ** -2.5), ("eta^-3", eta ** -3)))
        print("lambda %.0f eta %.3f: max |J(t)-J(0)|_2 for  %s   (mass err %.1e, %.0f s)" % (lam, eta, line, abs(J.sum(1) - J[0].sum()).max(), time.time() - t0), flush=True)

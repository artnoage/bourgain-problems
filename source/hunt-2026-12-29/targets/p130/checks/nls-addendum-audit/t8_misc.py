"""(a) (H1') on a small ball around V (uniformity in v): e chosen at V, tested at V' with |V'-V|_inf<=delta.
(b) V_1 symmetric but only kappa_1'>0 : (ND) at V=t cos x, t=3pi^2/8 (not covered by (F) or (S))."""
import numpy as np, common as cm
rng = np.random.default_rng(3)
A = 700; N = 250; Js = 100
V1 = lambda x: 8 * np.cos(x) - 6 * np.cos(3 * x) + 5 * np.sin(2 * x)
c0 = cm.cos_integrals_numeric(V1, 2 * A)
def BB(c):
    lam, U = cm.eig(c, A)
    return cm.split(cm.Bmat(U, N, 2 * N + 1), N)
B, Bp = BB(c0)
E = B - np.eye(N)
M = np.hstack([B, Bp])
for delta in (0.02, 0.1, 0.5):
    w = 0; w0 = 0
    for t in range(4):
        eps = rng.integers(-1, 2, size=N).astype(float)
        eps2 = eps.copy(); eps2[:Js] = 0
        r = np.zeros(N); r[:Js] = (eps - E @ eps2)[:Js]
        x = np.linalg.lstsq(M, r, rcond=None)[0]
        e = eps2.copy(); e[:Js] = x[:Js]; ep = np.zeros(N); ep[:Js] = x[N:N + Js]
        w0 = max(w0, np.abs(B @ e + Bp @ ep - eps).max())
        # random perturbation: sum of cosines with |.|_1 = delta
        a = rng.normal(size=60) / np.arange(1, 61); a *= delta / np.abs(a).sum()
        c = c0.copy(); c[1:61] += a * np.pi / 2
        B2, Bp2 = BB(c)
        w = max(w, np.abs(B2 @ e + Bp2 @ ep - eps).max())
    print('delta=%.2f: max_j |z_j(V)-eps_j| = %.4f, at V'': %.4f' % (delta, w0, w))
t0 = 3 * np.pi ** 2 / 8
c = np.zeros(2 * A + 1); c[1] = t0 * np.pi / 2
B, Bp = BB(c)
u, s, vt = np.linalg.svd(B)      # B^T c = 0: left singular vector
cc = u[:, -1]
print('smallest s.v. of B %.2e; sum_j c_j B''_j1 = %.4f (|c|_1=%.3f); smallest s.v. of (B | B''_1): %.4f' %
      (s[-1], cc @ Bp[:, 0], np.abs(cc).sum(), np.linalg.svd(np.hstack([B, Bp[:, :1]]), compute_uv=False)[-1]))
print('c =', np.round(cc[:8], 4))

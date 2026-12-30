"""Direct check of (4.3) and (4.9) in the sector form   hat g_m(k) (1 + lambda_k t_m(k)) = tilde h_m(k),
hat g_m from (2.15) (with M_+), tilde h_m from (4.9), t_m(k) = 2 pi int J_m(kr) (V tilde D(k)^{-1}(J_m(k.) e_1))_1 r dr.
Also the version of tilde h_m that starts from (4.2):  hat f - [V tilde D^{-1} tilde R f]^ , and three values of c_*."""
import numpy as np
from scipy.special import jv
from lin import Lin

L = Lin(Rmax=24.0, p=16, hmax=1.0)
r, w, n = L.r, L.w, L.n
W2 = np.concatenate([w * r, w * r]); S3 = np.concatenate([np.ones(n), -np.ones(n)])
rng = np.random.default_rng(11)
worst = 0
for cst in [L.c_star, L.c_star + 0.3 - 0.1j, L.c_star - 0.7]:
    L.c_star = cst
    for m in range(0, 5):
        F = np.zeros(2 * n, complex)
        for a in (0.3, 0.7, 1.3):
            for j in range(3):
                u = r ** (m + 2 * j) * np.exp(-a * r ** 2)
                u /= np.sqrt(np.sum(w * r * u ** 2))
                c = rng.normal(size=4)
                F[:n] += (c[0] + 1j * c[1]) * u
                F[n:] += (c[2] + 1j * c[3]) * u
        if m == 0:
            F[n:] = np.conj(F[:n])
        for k in (0.02, 0.1, 0.3, 0.6, 1.0):
            J = jv(m, k * r)
            e = np.concatenate([J, np.zeros(n)]).astype(complex)
            psi = np.linalg.solve(L.D(k, m, +1), e)
            g = (-1j) ** m * 2 * np.pi * np.sum(W2 * F * S3 * psi)
            Dt = L.Dt(k, m)
            pt = np.linalg.solve(Dt, e)
            h = (-1j) ** m * 2 * np.pi * np.sum(W2 * F * S3 * pt)
            t = 2 * np.pi * np.sum(w * r * J * L.V(pt)[:n])
            # (4.2) directly
            RF = np.concatenate([L.Rtilde(k, m) @ F[:n], -L.Rcal(k, m) @ F[n:]])
            h2 = (-1j) ** m * 2 * np.pi * np.sum(w * r * J * (F[:n] - L.V(np.linalg.solve(Dt, RF))[:n]))
            e1 = abs(g * (1 + L.lam(k) * t) - h) / abs(h)
            e2 = abs(h2 - h) / abs(h)
            worst = max(worst, e1, e2)
            if cst == L.c_star and k in (0.02, 1.0) and m < 3:
                print('c_*=%s m=%d k=%.2f  rel. error (4.3): %.1e   (4.9) vs (4.2): %.1e' % (np.round(cst, 3), m, k, e1, e2))
print('largest relative error over all cases:', worst)

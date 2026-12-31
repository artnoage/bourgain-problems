"""Many-gap solver for the integral equations (44.8)-(44.12), written from scratch.
Unknowns on g_n (n in E, n > 0; the gap g_{-n} is the mirror image):
   c_n = pi n + dc_n, delta_n, chi_n(t_q) = 1 + xi_nq,  t_q = c_n + delta_n cos(theta_q), theta_q = (q-1/2) pi/Q
   v = rho_n chi_n,  Gamma = rho_n Xi_n.
Quantities computed without cancellation:
   r_n + 3/4 I_n = (3/pi) int v (s - pi n chi_n) ds + <G_(n)>_n ,  s - pi n chi_n = dc_n + delta_n cos - pi n xi
Returns  dV3/dI_n = 8 (r_n + 3/4 I_n).
"""
import numpy as np
from numba import njit, prange
PI = np.pi

@njit(parallel=True, fastmath=False, cache=True)
def sweep(n, dc, de, F, th_c, w, xi_out, W_out):
    """for density F_kq (function = rho_k * F_k on g_k), computes at the nodes of g_n
       A_nq = (1/pi) sum_{k != n} int F rho/((sigma - t) q_n(sigma)) dsigma
       B_nq = (1/pi) sum_{k != n} int F rho/(sigma - t) dsigma   (sums over k in +-E)"""
    Np = n.shape[0]; Q = th_c.shape[0]
    for i in prange(Np):
        ni = n[i]
        for q in range(Q):
            a = 0.0; b = 0.0
            tq = de[i] * th_c[q]
            for k in range(Np):
                dk2 = de[k] * de[k]
                nk = n[k]
                # +k
                if k != i:
                    base = PI * (nk - ni) + (dc[k] - dc[i])
                    for p in range(Q):
                        u = base + de[k] * th_c[p]          # sigma - c_n
                        qn = np.sqrt(u * u - de[i] * de[i])
                        if u < 0: qn = -qn
                        g = w[p] * dk2 * F[k, p] / (u - tq)
                        b += g; a += g / qn
                # -k  (mirror image; F is even)
                base = -PI * (nk + ni) - (dc[k] + dc[i])
                for p in range(Q):
                    u = base - de[k] * th_c[p]
                    qn = -np.sqrt(u * u - de[i] * de[i])
                    g = w[p] * dk2 * F[k, p] / (u - tq)
                    b += g; a += g / qn
            xi_out[i, q] = a / PI
            W_out[i, q] = b / PI

def solve(n, I, Q=6, tol=1e-15, itmax=60, verbose=False):
    n = np.asarray(n, dtype=float); I = np.asarray(I, dtype=float); Np = len(n)
    th = (np.arange(Q) + 0.5) * PI / Q
    ct, st = np.cos(th), np.sin(th)
    w = (PI / Q) * st ** 2
    dc = np.zeros(Np); xi = np.zeros((Np, Q)); W = np.zeros((Np, Q))
    de = np.sqrt(I / (2 * PI * n))
    A = np.zeros((Np, Q)); B = np.zeros((Np, Q))
    for it in range(itmax):
        sweep(n, dc, de, 1 + xi, ct, w, A, B)
        dcn = -B.mean(axis=1)
        xin = A.copy()
        t = PI * n[:, None] + dcn[:, None] + de[:, None] * ct[None, :]
        den = np.sqrt(I / (4 / PI * (w[None, :] * (1 + xin) * t).sum(axis=1)))
        err = max(np.max(np.abs(dcn - dc)), np.max(np.abs(den / de - 1)), np.max(np.abs(xin - xi)))
        dc, xi, de = dcn, xin, den
        if err < tol: break
    if verbose: print("  v-equations: iterations", it + 1, "err", err)
    # Gamma = rho Xi
    chi = 1 + xi
    V = (st[None, :] * chi) ** 2                       # v^2 = delta^2 V
    m = np.arange(1, Q)
    Am = (2.0 / Q) * V @ np.cos(np.outer(th, m))       # Chebyshev coefficients of V
    D = (Am @ np.sin(np.outer(m, th))) / st[None, :]   # <(V(s)-V(t))/(s-t)> * delta
    X0 = -3 * PI * n[:, None] * de[:, None] * D
    X = X0.copy()
    for it in range(itmax):
        sweep(n, dc, de, X, ct, w, A, B)
        Xn = X0 + A
        err = np.max(np.abs(Xn - X)) / np.max(np.abs(X))
        X = Xn
        if err < tol: break
    sweep(n, dc, de, X, ct, w, A, B)
    if verbose: print("  Gamma-equations: iterations", it + 1, "err", err)
    Gavg = B.mean(axis=1)
    main = 3 / PI * de ** 2 * (w[None, :] * chi * (dc[:, None] + de[:, None] * ct[None, :] - PI * n[:, None] * xi)).sum(axis=1)
    dV3 = 8 * (main + Gavg)
    return dict(dV3=dV3, dc=dc, de=de, xi=xi, X=X, main=main, Gavg=Gavg, w=w, ct=ct, st=st)

def leading(n, I):
    """third order Taylor polynomial of V_3 (derived by hand in the audit): dV3/dI_n up to O(I^3)"""
    n = np.asarray(n, float); I = np.asarray(I, float)
    out = 9 * I ** 2 / (16 * PI ** 3 * n ** 3)
    for i in range(len(n)):
        k = np.arange(len(n)) != i
        d2 = (n[k] ** 2 - n[i] ** 2) ** 2
        out[i] += -6 / PI ** 3 * I[i] * np.sum(n[k] * I[k] / d2) - 3 * n[i] / PI ** 3 * np.sum(I[k] ** 2 / d2)
    return out

if __name__ == "__main__":
    # comparison with testB_curve.py (high precision, other algorithm)
    for E, I, ref in [([1], [.3], [0.001628143434]), ([2], [1.5], [0.005093315232]), ([1, 2], [.3, .2], [-0.001364270165, -0.003121574157]),
                      ([1, 3], [.8, .5], [0.007547731586, -0.003925693641]),
                      ([1, 2, 3], [.4, .3, .6], [-0.00591353717, -0.01274825939, -0.005032539838]),
                      ([2, 3, 7], [1.0, .7, 2.0], [-0.01935717331, -0.02390649973, -0.001222754591])]:
        s = solve(E, I, Q=16)
        print(E, I, "dV3:", s['dV3'], " ref:", np.array(ref), " max diff %.2e" % np.max(np.abs(s['dV3'] - ref)), " leading order:", leading(E, I))

"""Second, independent method: everything in the plane of the quasi-momentum w (comb domain).
Slits Gamma_k = pi k + i[-H_k,H_k], k in +-E.   L(w) = lambda(w) - w^2,  G(w) = E(z(w)) - w^3.
On both sides of Gamma_k:  Im L = -2 pi k y,  Re G = r_k + 3 pi k y^2;  L, G -> 0 at infinity.
L = sum L_k,  G = sum G_k  (L_k, G_k analytic outside Gamma_k).  <f>_k = mean over the arcsine law on [-H_k,H_k].
Exact formulas (derived in the audit):
   I_n            = 2 pi n H_n^2 + 2 <y Im L_(n)(pi n+iy)>_n
   r_n            = -(3 pi n/2) H_n^2 + <Re G_(n)(pi n+iy)>_n
   r_n + 3/4 I_n  = <Re G_(n)(pi n+iy)>_n + (3/2) <y Im L_(n)(pi n+iy)>_n
No root q_n, no positions c_n, no function v and no nonlinear system for v is needed; given the heights H everything is linear.
Density form: L_k(w) = (1/2 pi) int m_k(y) dy/(w - pi k - i y),  m_k(y) = -2 sqrt(H^2-y^2) <(phi(x)-phi(y))/(x-y)>,  phi = -2 pi k y - Im L_(k)
              G_k(w) = (1/2 pi i) int j_k(y) dy/(pi k + i y - w), j_k(y) = 2 sqrt(H^2-y^2) <(phi(x)-phi(y))/(x-y)>, phi = 3 pi k y^2 - Re G_(k)
"""
import numpy as np
from numba import njit, prange
PI = np.pi

@njit(parallel=True, cache=True)
def fields(n, H, F, ct, w, kind, out):
    """F_kp : density / sqrt(H^2-y^2).  kind 0: returns Im L_(n)(pi n + i y_q); kind 1: Re G_(n)(pi n + i y_q)
       densities of the slits -k: L even -> m_{-k}(y) = -m_k(-y) = -m_k(y);  G odd -> G_{-k}(w) = -G_k(-w)"""
    Np = n.shape[0]; Q = ct.shape[0]
    for i in prange(Np):
        for q in range(Q):
            yq = H[i] * ct[q]; s = 0.0
            for k in range(Np):
                hk2 = H[k] * H[k]
                for p in range(Q):
                    yp = H[k] * ct[p]
                    g = w[p] * hk2 * F[k, p]
                    for sg in (1, -1):
                        if sg == 1 and k == i: continue
                        dx = PI * (n[i] - sg * n[k])
                        dy = yq - yp
                        den = dx * dx + dy * dy
                        if kind == 0:
                            # (1/2pi) m /(dx + i dy): imaginary part -dy/den
                            s += sg * g * (-dy) / den / (2 * PI)
                        else:
                            # (1/(2 pi i)) j /(-(dx + i dy)) = (i/(2 pi)) j /(dx+i dy): real part  dy/den
                            # slit -k: G_{-k}(w) = -G_k(-w); by symmetry density j_{-k}(y) = -j_k(y)*(-1)... see below
                            s += sg * g * dy / den / (2 * PI)
            out[i, q] = s

def cheb_matrix(Q):
    th = (np.arange(Q) + 0.5) * PI / Q
    m = np.arange(1, Q)
    # <(f(x)-f(y))/(x-y)> * H for f = sum a_m cos(m theta):  sum a_m sin(m theta)/sin(theta)
    C = (2.0 / Q) * np.cos(np.outer(m, th))                 # a_m = C f
    S = np.sin(np.outer(th, m)) / np.sin(th)[:, None]
    return th, S @ C

def solve(n, I, Q=6, tol=1e-15, itmax=80, verbose=False):
    n = np.asarray(n, float); I = np.asarray(I, float); Np = len(n)
    th, DD = cheb_matrix(Q); ct, st = np.cos(th), np.sin(th); w = PI / Q * st ** 2
    H = np.sqrt(I / (2 * PI * n)); B = np.zeros((Np, Q))
    m = 4 * PI * n[:, None] * np.ones((1, Q))
    for it in range(itmax):
        fields(n, H, m, ct, w, 0, B)
        y = H[:, None] * ct[None, :]
        phi = -2 * PI * n[:, None] * y - B
        mn = -2 * (phi @ DD.T) / H[:, None]
        corr = 2 * (y * B).mean(axis=1)
        Hn = H * np.sqrt(I / (2 * PI * n * H ** 2 + corr))
        err = max(np.max(np.abs(mn / m - 1)), np.max(np.abs(Hn / H - 1)))
        m, H = mn, Hn
        if err < tol: break
    fields(n, H, m, ct, w, 0, B); y = H[:, None] * ct[None, :]
    if verbose: print("  L: iterations", it + 1, err)
    X = np.zeros((Np, Q)); A = np.zeros((Np, Q))
    for it in range(itmax):
        fields(n, H, X, ct, w, 1, A)
        phi = 3 * PI * n[:, None] * y ** 2 - A
        Xn = 2 * (phi @ DD.T) / H[:, None]
        err = np.max(np.abs(Xn - X)) / np.max(np.abs(Xn)); X = Xn
        if err < tol: break
    fields(n, H, X, ct, w, 1, A)
    if verbose: print("  G: iterations", it + 1, err)
    t1 = A.mean(axis=1); t2 = 1.5 * (y * B).mean(axis=1)
    return dict(dV3=8 * (t1 + t2), H=H, r=t1 - 1.5 * PI * n * H ** 2, t1=t1, t2=t2, m=m, X=X)

if __name__ == "__main__":
    import chain
    for E, I, ref in [([1], [.3], [0.001628143434]), ([2], [1.5], [0.005093315232]), ([1, 2], [.3, .2], [-0.001364270165, -0.003121574157]),
                      ([1, 3], [.8, .5], [0.007547731586, -0.003925693641]),
                      ([1, 2, 3], [.4, .3, .6], [-0.00591353717, -0.01274825939, -0.005032539838]),
                      ([2, 3, 7], [1.0, .7, 2.0], [-0.01935717331, -0.02390649973, -0.001222754591])]:
        s = solve(E, I, Q=24)
        print(E, I, "w-plane dV3:", s['dV3'], " high precision curve:", np.array(ref), " max diff %.2e" % np.max(np.abs(s['dV3'] - ref)))

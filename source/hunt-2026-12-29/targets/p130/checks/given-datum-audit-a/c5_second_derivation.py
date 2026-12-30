"""Second derivation of the centre step, numerical illustration (three sites, first steps of the iteration):
 (1) the pair (x_{n+1}-x_n, c^(n)) is the limit of the contraction (xi,c) -> -(a,b)(x_n+xi, c), (a,b) = Phi_n - id;
     compared with (2.13), Phi_n^{-1}(x_n,0);
 (2) sizes: the part of degree <=1 which the shift creates from Q_n, compared with the error term E (both quadratic in the
     perturbation) and with r_n."""
import numpy as np
from c3_kam_point import KAM
from c3b_run import rich_V

def demo(seed, eps):
    rng = np.random.default_rng(seed)
    n = 3; kam = KAM(n, 20, 2, [1.0, 0.4, 0.15]); I = kam.I
    om = rng.uniform(0, 1, 3); V = rich_V(kam, eps, rng, 4, 2); x = rng.uniform(0, 2*np.pi, n)
    i0 = kam.ix[(0,)*n]; ie = [kam.ix[e] for e in kam.e]; deg = np.array([sum(m) for m in kam.M])
    H = V.copy()
    print("seed %d, eps=%.0e, omega=%s, min divisor |l|<=6: %.3f" % (seed, eps, np.array2string(om, precision=3),
          min(abs(a*om[0]+b*om[1]+c*om[2]) for a in range(-6, 7) for b in range(-6, 7) for c in range(-6, 7) if 0 < abs(a)+abs(b)+abs(c) <= 6)))
    def size(A, sel):
        Ah = kam.hat(A); out = 0
        for i in np.nonzero(sel)[0]:
            m = kam.M[i]; w = min([I[j] for j in range(n) if m[j]] or [I.min()])
            B = np.abs(Ah[i]).copy()
            if sum(m) == 0: B[(0,)*n] = 0
            out += B.sum()/w
        return out
    for it in range(3):
        H[i0] -= H[i0].mean()
        Hh = kam.hat(H); ldo = sum(kam.l[j]*om[j] for j in range(n))
        sel = (kam.absl > 0) & (~kam.nyq); ld = np.where(sel, ldo, 1.0)
        Yh = np.zeros_like(Hh)
        for i in [i0]+ie: Yh[i] = np.where(sel, Hh[i]/(1j*ld), 0)
        F = kam.real(Yh); mod = kam.modes(F)
        r = size(H, deg <= 1); q = size(H, deg >= 2)
        full = H.copy()
        for j in range(n): full[ie[j]] += om[j]*I[j]
        full = kam.lie(full, F)
        # E = H o Phi - N - Z - X - Q   (X = 0 here)
        E = full.copy()
        for j in range(n): E[ie[j]] -= om[j]*I[j]+Hh[ie[j]][(0,)*n].real
        E[deg >= 2] -= H[deg >= 2]
        X, C = kam.flow(mod, x[None, :], np.zeros((1, n)), -1.0)
        # contraction
        xi = np.zeros((1, n)); c = np.zeros((1, n)); hist = []
        for k in range(12):
            a, b = kam.flow(mod, x[None, :]+xi, c, 1.0)
            xi2 = -(a-x[None, :]-xi); c2 = -(b-c)
            d = max(np.abs(xi2-xi).max(), np.abs(c2-c).max()); xi, c = xi2, c2; hist.append(d)
            if d < 1e-17: break
        rho = max(1e-3, r**0.5)
        # contribution of Q_n through the shift, before the factor of the scaling is applied:  (S Q_n)_{<=1}
        Qn = H.copy(); Qn[deg <= 1] = 0
        SQ = kam.shift(Qn, C[0], rho); SE = kam.shift(E, C[0], rho)
        print("  n=%d r=%.1e q=%.1e |c|=%.1e | contraction: %s ; |xi-(x_{n+1}-x_n)|=%.0e |c-c_n|=%.0e | (S Q_n)_{<=1}: %.1e  E: %.1e  rho^{-1}E_{<=1}: %.1e  r*q/min div: %.1e"
              % (it, r, q, np.abs(C).max(), " ".join("%.0e" % h for h in hist[:6]), np.abs(xi-(X-x[None, :])).max(), np.abs(c-C).max(),
                 size(SQ, deg <= 1), size(E, deg <= 1), size(SE, deg <= 1), r*q/np.abs(ldo[sel & (kam.absl <= 6)]).min()))
        new = kam.shift(full, C[0], rho)
        om = om+np.array([Hh[ie[j]][(0,)*n].real/I[j] for j in range(n)])
        for j in range(n): new[ie[j]] -= om[j]*I[j]
        H = new; x = X[0]
for s in (0, 1, 2): demo(s, 1e-3)

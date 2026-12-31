"""Uniformity of the constants of Prop. 53.3 for many gaps, own program. All N gaps open.
Printed: min and max eigenvalue of -D^2H^*; C0 needed in (53.5); extreme values of k*phi_k; min |rho_k|/(gamma_k^2/8);
worst quotient of (53.4); max |J_nk| k (n-k)^2 (Step 4)."""
import numpy as np, sys, fg_np, time
def report(name, I, n=40, steps=6):
    t0 = time.time(); N = len(I); k = np.arange(1, N+1)
    g = fg_np.path(np.array(I, float), n=n, steps=steps).quant()
    ev = np.linalg.eigvalsh(-(g.Hess+g.Hess.T)/2)
    asym = np.max(np.abs(g.Hess-g.Hess.T))
    gam = 2*g.d
    xm, xp = g.xm, g.xp
    C1 = np.max(k**2/xm); C2 = np.max(xp/k**2); C4 = np.max(gam/np.sqrt(k)); C3 = 0
    for i in range(N):
        for j in range(i+1, N): C3 = max(C3, ((j+1)**2-(i+1)**2)/(xm[j]-xp[i]))
    kphi = k[:, None]*g.phi
    r53 = -g.rho*g.sig/g.mom2
    J = np.abs(g.K).copy(); q = 0
    for a in range(N):
        for b in range(N):
            if a != b: q = max(q, J[a, b]*(b+1)*(a-b)**2)
    print("%-34s N=%2d |I|=%8.3g  C0>=%.3g  k*phi in [%.3f,%.3f]  min -rho/(gam^2/8)=%.4f  min (53.4) quotient=%.6f  max J k(n-k)^2=%.2e  eig(-D2H*) in [%.4f, %.4f] asym=%.0e res=%.0e (%.0fs)"
          % (name, N, np.linalg.norm(I), max(C1, C2, C3, C4), kphi.min(), kphi.max(), np.min(-g.rho/(gam**2/8)), r53.min(), q, ev[0], ev[-1], asym, g.res, time.time()-t0), flush=True)
    return g
if __name__ == "__main__":
    rng = np.random.default_rng(5)
    for N in (5, 10, 20, 30):
        k = np.arange(1, N+1)
        report("I_n = 0.05 (gamma ~ sqrt n)", np.full(N, 0.05))
        report("I_n = 1    (gamma ~ sqrt n)", np.full(N, 1.0), steps=8)
        r = np.where(rng.random(N) < 0.5, 1e-10, 0.5); report("half of the gaps tiny (1e-10)", r, steps=8)
        report("I_n = 1/n^(1/2+)", 1/k**0.55, steps=8)

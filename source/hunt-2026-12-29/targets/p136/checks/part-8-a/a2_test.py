# Test of (A2) in 45.3 with the true V_3 of KdV (finite-gap solver of freq.py) on the actual chain for p=2 (B=64):
# Phi_3(P) = V_3(kappa J~(P)) / (24 B kappa^2), J~ with the truncation of 45.2.
# gradient from (44.5)/(44.12); Hessian by central differences of the gradient; both compared with (45.8).
# The points P go through the region |P_k|/rho_k in (1.1, 1.9), where Upsilon_0'' is not zero.
import numpy as np, sys, time
from freq import FG
from freq_chain import setup

def ups(r):
    a = np.abs(r); x = np.clip((a-1.1)/0.8, 0, 1)
    # Upsilon_0 = r for |r|<=1.1, then slope 1-S(x), S = 10x^3-15x^4+6x^5; the maximum is 1.1+0.4 = 1.5
    f = np.where(a <= 1.1, a, 1.1+0.8*(x-(2.5*x**4-3*x**5+x**6)))
    return np.sign(r)*f, np.where(a <= 1.1, 1.0, 1-(10*x**3-15*x**4+6*x**5))

def theta(x, m):
    t = [x]
    for j in range(m+1): t.append(min(t[-1], 2.0**-j-t[-1]))
    return t

rng = np.random.default_rng(5)
for m in (1, 2):
    B, L, D, Y, b, rho, E = setup(m); pos = {q: i for i, q in enumerate(E)}
    S = D+Y; rk = np.array([rho(j) for j in range(m+1)]+[rho(j) for j in range(m+2)]); n = len(S)
    J0 = np.zeros(len(E)); Mx = np.zeros((len(E), n))
    for k, s in enumerate(S):
        for q, c in s.items(): J0[pos[q]] = 6*rk[k]; Mx[pos[q], k] = c
    J0[pos[b]] = 1e-3*rho(m)
    assert np.allclose(Mx.T@Mx, 4*B*np.eye(n)) and np.allclose(Mx.T@J0, 0)
    v0 = np.array([2.0**-j for j in range(m+1)]+[0.0]*(m+2)); vN = np.array([2.0**-j for j in range(m+1)]+theta(.5, m))
    print("p=2, m=%d: %d modes, %d variables P" % (m, len(E), n))
    for kappa in (1e-2, 1e-3):
        def grad(P, want=False):
            y, dy = ups(P/rk)
            Jt = J0+Mx@(rk*y)
            s = FG(E, q=6).solve(kappa*Jt)
            g = (Mx.T@s.dV3b)*dy/(24*B*kappa)
            return (g, s.V3/(24*B*kappa**2)) if want else g
        pts = [("P=v_0/|v_0|", v0/np.linalg.norm(v0)), ("P=v_N/|v_N|", vN/np.linalg.norm(vN))]
        for q in range(2): pts.append(("random, |P_k|/rho_k in (1.1,1.9)", rk*rng.uniform(1.15, 1.85, n)*rng.choice([-1, 1], n)))
        for lab, P in pts:
            t0 = time.time(); g, F = grad(P, True); H = np.zeros((n, n)); h = 1e-3
            for k in range(n):
                e = np.zeros(n); e[k] = h*rk[k]
                H[:, k] = (grad(P+e)-grad(P-e))/(2*h*rk[k])
            e = rng.normal(size=n)*rk*1e-3
            fd = (grad(P+e, True)[1]-grad(P-e, True)[1])/2
            print("  kappa=%.0e %-34s max|dPhi/dP_k|/(kappa^.5 rho_k)=%.1e  |Hess|/kappa^.5=%.1e  |Hess|/kappa=%.1e  asym=%.0e  |Phi|/kappa=%.1e  FD of V_3: %.6e / %.6e  (%.0fs)"
                  % (kappa, lab, (np.abs(g)/rk).max()/kappa**.5, np.linalg.norm(H, 2)/kappa**.5, np.linalg.norm(H, 2)/kappa,
                     np.abs(H-H.T).max()/np.abs(H).max(), abs(F)/kappa, fd, g@e, time.time()-t0), flush=True)

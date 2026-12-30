"""Item (e), third version. Reduced energy of the chain of 10.9:
   sum_l R|X_{l+1}-X_l| + sum_l 1/2[S(f(e_{l-1},psi_l))+S(f(e_l,psi_l))],  psi_{l,b}=phi_b-phi_b° in [-1,1],
   f(e,psi)=-(A_1+A_2)+A_1(1-cos psi_1)+A_2(1-cos psi_2),  A_1=1, A_2=2 sin^2(alpha).
Hypothesis (ii) of 10.9 is now satisfied: ell is so large that rounding to the lattice changes directions by <= 0.01 delta_e.
Lattice differences in integers, kinks with 60 digits, scaled variables, exact gradient, KKT residual reported."""
import numpy as np, mpmath as mp
from scipy.optimize import minimize
mp.mp.dps = 60
R, mu, vs = 1/16., 1e-3, 2e-3
xg, wg = np.polynomial.legendre.leggauss(40)
qg = np.pi/2+(xg+1)*np.pi/4; wq = wg*np.pi/4; s2 = np.sin(qg)**2
def S_dS(f):
    c = mu*(1+vs*f)*s2; v = np.sqrt(c/10)
    for _ in range(60):
        m = (1-v*v)*(1-9*v*v)**3
        dm = -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
        dv = (10*v*v-c*m)/(20*v-c*dm); v = v-dv
        if np.max(np.abs(dv)) < 1e-17: break
    m = (1-v*v)*(1-9*v*v)**3; dm = -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
    return 2*np.dot(wq, v), 2*np.dot(wq, mu*vs*s2*m/(20*v-c*dm))
def run(N, k1, k2, c6, a0=0.05, starts=6):
    ast = min(1.0, 2*np.sin(a0)**2); unit = ast*vs*np.sqrt(mu)
    de = c6*k1*unit
    al = [mp.mpf(a0)+l*mp.mpf(de) for l in range(N+1)]
    ell = mp.mpf(100)*2*mp.pi/(mp.mpf(k1)*mp.mpf(de))
    X = [(mp.mpf(0), mp.mpf(0))]
    for l in range(N): X.append((X[-1][0]+ell*mp.cos(al[l]), X[-1][1]+ell*mp.sin(al[l])))
    n = [(mp.nint(mp.mpf(k1)*x/(2*mp.pi)), mp.nint(mp.mpf(k2)*y/(2*mp.pi))) for x, y in X]
    v = [((n[l+1][0]-n[l][0])*2*mp.pi/mp.mpf(k1), (n[l+1][1]-n[l][1])*2*mp.pi/mp.mpf(k2)) for l in range(N)]
    L = [mp.sqrt(a*a+b*b) for a, b in v]; u = [(v[l][0]/L[l], v[l][1]/L[l]) for l in range(N)]
    kink = np.array([[float(u[l-1][b]-u[l][b]) for b in (0, 1)] for l in range(1, N)])
    uf = np.array([[float(c) for c in w] for w in u]); Lf = np.array([float(x) for x in L])
    A = np.array([[1.0, 2*np.sin(float(a))**2] for a in al]); kap = np.array([k1, k2])
    round_err = max(float(abs(mp.atan2(u[l][1], u[l][0])-al[l])) for l in range(N))/de
    def fun(z):
        psi = z.reshape(N-1, 2); d = np.vstack([[0, 0], psi/kap, [0, 0]]); w = np.diff(d, axis=0)
        par = np.sum(w*uf, axis=1); perp = w-par[:, None]*uf
        val = R*np.sum(kink*psi/kap)+R*np.sum(np.sum(perp**2, axis=1)/(2*Lf))
        gd = R*kink/kap; h = R*perp/Lf[:, None]; gd = gd+(h[:-1]-h[1:])/kap
        for i in range(N-1):
            for a in (A[i], A[i+1]):
                s, ds = S_dS(-a.sum()+np.dot(a, 1-np.cos(psi[i]))); val += 0.5*(s-S0[tuple(a)]); gd[i] += 0.5*ds*a*np.sin(psi[i])
        return val/unit, (gd/unit).ravel()
    S0 = {tuple(a): S_dS(-a.sum())[0] for a in A}
    rng = np.random.default_rng(1); sols = []
    for t in range(starts):
        z0 = np.zeros(2*(N-1)) if t == 0 else rng.uniform(-1, 1, 2*(N-1))
        r = minimize(fun, z0, jac=True, method='L-BFGS-B', bounds=[(-1, 1)]*(2*(N-1)), options=dict(maxiter=5000, ftol=1e-16, gtol=1e-12))
        g = r.jac.copy(); g[(r.x >= 1-1e-12) & (g < 0)] = 0; g[(r.x <= -1+1e-12) & (g > 0)] = 0
        sols.append((r.fun, r.x, np.max(np.abs(g))))
    best = min(sols, key=lambda s: s[0]); spread = max(np.max(np.abs(s[1]-best[1])) for s in sols)
    pred = max(np.max(np.arcsin(np.minimum(1, R*np.abs(kink[:, b])/(kap[b]*0.316228*vs*np.sqrt(mu)*A[1:N, b])))) for b in (0, 1))
    return np.max(np.abs(best[1])), min(pred, 1.0), best[2], spread, round_err
s, ds = S_dS(-1.0); print("S'(f)/(vs sqrt mu) =", ds/(vs*np.sqrt(mu)), " (10.21): 0.316")
bad = 0
for c6 in (0.05, 1, 10, 20, 23, 25, 35, 42, 44, 100):
    for k1, k2 in ((0.01, 0.1), (0.02, 0.2)):
        for N in (3, 5, 8, 12):
            m, p, kkt, sp, re = run(N, k1, k2, c6)
            ok = abs(m-p) <= 0.02*p; bad += (not ok)
            print(f"c6={c6:<6} k=({k1},{k2}) N={N:<3} max|psi|={m:.5f} predicted={p:.5f} within 2%:{ok} interior<0.5:{m<0.5} KKT={kkt:.1e} spread={sp:.1e} rounding/de={re:.1e}")
print("deviations from prediction:", bad)

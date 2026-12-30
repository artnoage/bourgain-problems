"""Item (e): a short chain of crossings in the reduced energy  E(X_1..X_{N-1}) = sum_l R|X_{l+1}-X_l|
 + sum_l [S^-_{e_{l-1}}(X_l)+S^+_{e_l}(X_l)], calibrated so that delta_e obeys the condition
 delta_e <= c6*kap1*a_**vs*sqrt(mu) of (10.18)/(10.26) (c6 a small explicit constant), as opposed to an
arbitrary choice. Verifies Step 1 of 10.9 numerically: the minimum over the gates |phi_b-phi_b°|<=1 is
attained in the interior (|phi_b-phi_b°|<0.5)."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
R = 1/16.
def Sfun(f, mu, vs):
    def vf(q):
        g = lambda v: 10*v*v-mu*(1-v*v)*(1-9*v*v)**3*(1+vs*f)*np.sin(q)**2
        return brentq(g, 0, 1/6.) if np.sin(q) > 0 else 0.0
    return 2*quad(vf, np.pi/2, np.pi, epsabs=1e-13, epsrel=1e-11, limit=200)[0]
class Chain:
    def __init__(s, mu=1e-3, vs=2e-3):
        s.mu, s.vs = mu, vs; s._c = {}
    def Sf(s, f):
        k = round(f, 9)
        if k not in s._c: s._c[k] = Sfun(f, s.mu, s.vs)
        return s._c[k]
    def gain_unit(s, a_star):
        return 0.003*a_star*s.vs*np.sqrt(s.mu)
def run(ch, N, kap1, kap2, ell, alpha0, c6=0.05, dstep_frac=1.0):
    A1 = 1.0
    A2 = lambda a: 2*np.sin(a)**2
    a_star0 = min(1.0, A2(alpha0))
    G = ch.gain_unit(a_star0)
    # condition (10.18)/(10.26)-style bound on delta_e from kap1, a_star, vs, mu
    delta_e_max = c6*kap1*a_star0*ch.vs*np.sqrt(ch.mu)
    de = dstep_frac*delta_e_max
    alphas = alpha0+de*np.arange(N+1)
    Xhat = np.zeros((N+1, 2))
    for l in range(N):
        a = 0.5*(alphas[l]+alphas[l+1]); Xhat[l+1] = Xhat[l]+ell*np.array([np.cos(a), np.sin(a)])
    def to_lattice(X, kb):
        return (np.round((kb*X-np.pi)/(2*np.pi))*2*np.pi+np.pi)/kb
    Xdeg = np.array([[to_lattice(X[0], kap1), to_lattice(X[1], kap2)] for X in Xhat])
    Xdeg[0], Xdeg[N] = Xhat[0], Xhat[N]
    def cost(d):
        X = Xdeg.copy(); X[1:N] += d.reshape(N-1, 2)
        val = sum(R*np.linalg.norm(X[l+1]-X[l]) for l in range(N))
        for l in range(1, N):
            p1, p2 = kap1*X[l][0], kap2*X[l][1]
            for a in (alphas[l-1], alphas[l]):
                a2 = A2(a); f = -(A1+a2)+A1*(1+np.cos(p1))+a2*(1+np.cos(p2))
                val += 0.5*ch.Sf(f)
        return val
    best = None
    rng = np.random.default_rng(N)
    for trial in range(20):
        d0 = np.zeros(2*(N-1)) if trial == 0 else (rng.uniform(-1, 1, (N-1, 2))*np.array([1/kap1, 1/kap2])).ravel()*0.9
        bnds = [(-1.0/kap1, 1.0/kap1), (-1.0/kap2, 1.0/kap2)]*(N-1)
        r = minimize(cost, d0, method='L-BFGS-B', bounds=bnds, options={'maxiter': 2000, 'ftol': 1e-16, 'gtol': 1e-14})
        if best is None or r.fun < best[0]: best = (r.fun, r.x)
    d = best[1].reshape(N-1, 2)
    shift = np.array([[kap1*d[i, 0], kap2*d[i, 1]] for i in range(N-1)])
    return best[0], shift, de, delta_e_max, G
print("Calibrated chain test (delta_e set to a fraction of the bound c6*kap1*a_* *vs*sqrt(mu) required by (10.18)/(10.26)):")
ch = Chain()
ok_all = True
for N in (3, 5, 8, 12):
    for kap1, kap2, ell in ((0.01, 0.1, 80), (0.02, 0.2, 40)):
        for frac in (0.5, 1.0):
            val, shift, de, dem, G = run(ch, N, kap1, kap2, ell, alpha0=0.05, dstep_frac=frac)
            m = float(np.max(np.abs(shift)))
            ok = m < 0.5
            ok_all &= ok
            print(f"N={N} kap1={kap1} kap2={kap2} frac={frac}: delta_e={de:.2e} (bound {dem:.2e}), max|phi shift|={m:.4f}  interior<0.5: {ok}")
print("ALL interior:", ok_all)
print("\nStress test: delta_e much larger than the bound (should push the minimizer to the gate boundary for some chains):")
for N in (3, 6):
    val, shift, de, dem, G = run(ch, N, 0.02, 0.2, 40, alpha0=0.05, dstep_frac=50.0)
    m = float(np.max(np.abs(shift)))
    print(f"N={N} delta_e={de:.2e} (bound {dem:.2e}, ratio={de/dem:.0f}x): max|phi shift|={m:.4f}")

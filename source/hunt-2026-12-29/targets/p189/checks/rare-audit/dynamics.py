"""
(1) Identity (1.4) along numerical solutions of (0.1) on a finite chain (free ends) with an n-barrier in the middle.
(2) scaling: sup_t |(N_y+U)(t)-(N_y+U)(0)| and sup |R| when (eps,lam) -> (eps,lam)/2.
"""
import random, math
import numpy as np
from gmpy2 import mpq
from scipy.integrate import solve_ivp
from lemma1 import Barrier

class Fast:
    """fast evaluation of a polynomial from Lemma 1"""
    def __init__(self, F, S):
        self.a = np.array([m[0] for m in F], dtype=int).reshape(-1, S)
        self.b = np.array([m[1] for m in F], dtype=int).reshape(-1, S)
        self.c = np.array([complex(float(c[0]), float(c[1])) for c in F.values()])
    def __call__(self, u):
        if len(self.c) == 0: return 0.0
        t = np.prod(u[None, :]**self.a, axis=1)*np.prod(np.conj(u)[None, :]**self.b, axis=1)
        v = np.dot(self.c, t)
        return v

def rhs_factory(V, eps, lam, p):
    def f(u):
        s = np.zeros_like(u)
        s[1:] += u[:-1]; s[:-1] += u[1:]
        return -1j*(V*u+eps*s+lam*np.abs(u)**(2*p)*u)
    return f

def run(n, p, eps, lam, u0, V, y, Delta, T, npts=200):
    L = len(V)
    S = 2*n+2
    I = np.arange(y-n, y+n+2)
    B = Barrier(n, p, [mpq(v) for v in V[I]], mpq(eps), mpq(lam), mpq(Delta))
    U = Fast(B.U, S); R = Fast(B.R, S)
    f = rhs_factory(V, eps, lam, p)
    def g(t, w):
        u = w[:L]
        return np.concatenate([f(u), [R(u[I]), abs(R(u[I]))]])
    w0 = np.concatenate([u0.astype(complex), [0, 0]])
    ts = np.linspace(0, T, npts)
    sol = solve_ivp(g, (0, T), w0, method='DOP853', rtol=1e-13, atol=1e-15, t_eval=ts)
    us = sol.y[:L]
    N = np.sum(np.abs(us[:y+1])**2, axis=0)
    Uv = np.array([U(us[I, k]).real for k in range(us.shape[1])])
    Rv = np.array([R(us[I, k]).real for k in range(us.shape[1])])
    Ri = max(abs(U(us[I, k]).imag)+abs(R(us[I, k]).imag) for k in range(us.shape[1]))
    err = np.max(np.abs((N+Uv)-(N+Uv)[0]-sol.y[L].real))
    norm_err = np.max(np.abs(np.sum(np.abs(us)**2, axis=0)-np.sum(np.abs(u0)**2)))
    return dict(err=err, norm_err=norm_err, imag=Ri, osc_N=np.ptp(N), osc_NU=np.ptp(N+Uv), maxR=np.max(np.abs(Rv)),
                maxU=np.max(np.abs(Uv)), m=np.max(np.sum(np.abs(us[I])**2, axis=0)))

def chain(n, L, rng, a=0.0, Delta=1.0, tolfrac=1.0):
    """Bernoulli-like chain with an n-barrier in the middle, with deviations up to Delta/(4n) inside"""
    V = np.array([a+Delta*rng.integers(0, 2) for _ in range(L)], dtype=float)
    y = L//2-1
    V[y-n+1:y+1] = a+Delta; V[y+1:y+n+1] = a
    V[y-n+1:y+n+1] += tolfrac*Delta/(4*n)*(2*rng.random(2*n)-1)
    return V, y

if __name__ == '__main__':
    rng = np.random.default_rng(3)
    print("(1) identity (1.4) along solutions, not small parameters")
    for n in (1, 2, 3):
        for p in (1, 2, 3):
            if n == 3 and p == 3: pass
            V, y = chain(n, 20, rng)
            u0 = (rng.normal(size=20)+1j*rng.normal(size=20))*0.5
            r = run(n, p, 0.11, -0.13, u0, V, y, 1.0, 30.0)
            print(f"n={n} p={p}: max defect of (1.4) integrated = {r['err']:.2e}; Im parts {r['imag']:.1e}; norm defect {r['norm_err']:.1e}; osc N_y={r['osc_N']:.3e}, osc(N_y+U)={r['osc_NU']:.3e}", flush=True)
    print("(2) scaling of the remainder; single site datum inside the barrier (x=y), and spread datum")
    for n in (1, 2, 3):
        for datum in ('site y', 'site y+1', 'random'):
            V, y = chain(n, 20, np.random.default_rng(10+n))
            if datum == 'site y': u0 = np.zeros(20, complex); u0[y] = 1
            elif datum == 'site y+1': u0 = np.zeros(20, complex); u0[y+1] = 1
            else:
                r0 = np.random.default_rng(5); u0 = (r0.normal(size=20)+1j*r0.normal(size=20)); u0 /= np.linalg.norm(u0)
            prev = None
            for h in (0.08, 0.04, 0.02, 0.01):
                r = run(n, 1, h, h, u0, V, y, 1.0, 40.0, 400)
                line = f"n={n} {datum:8s} eps=lam={h:5.3f}: osc N_y={r['osc_N']:.2e}  max|U|={r['maxU']:.2e}  max|R|={r['maxR']:.2e}  osc(N_y+U)={r['osc_NU']:.2e}"
                if prev: line += f"   ratios: U {prev['maxU']/r['maxU']:.2f}  R {prev['maxR']/r['maxR']:.2f} (2^(n+1)={2**(n+1)})"
                print(line, flush=True); prev = r

"""
Norm ||F||_rho = (1/rho) sup { |grad ceil(F)(z)| : z>=0, |z|<=rho } for the polynomials of Lemma 1,
computed by a monotone fixed point iteration from several starting points (lower bound for the sup, normally sharp),
and comparison with Claim 3, (1.5).  Floating point.
Also the pointwise ratios |U(u)|/(Y m/8), |R(u)|/(Delta Y^{n+1} m) at random and optimised u.
"""
import sys, random, math
import numpy as np
from gmpy2 import mpq
from lemma1 import Barrier, make_V, evaluate

def ceil_arrays(F):
    if not F: return None, None
    ex = np.array([[a[x]+b[x] for x in range(len(a))] for (a, b) in F], dtype=int)
    co = np.array([math.hypot(float(c[0]), float(c[1])) for c in F.values()])
    return ex, co

def grad(ex, co, z):
    S = ex.shape[1]
    g = np.zeros(S)
    # products with care for zeros
    pw = np.where(ex > 0, z[None, :]**np.maximum(ex, 0), 1.0)
    for x in range(S):
        sel = ex[:, x] > 0
        if not sel.any(): continue
        q = pw[sel].copy()
        q[:, x] = z[x]**(ex[sel, x]-1)
        g[x] = np.sum(co[sel]*ex[sel, x]*np.prod(q, axis=1))
    return g

def norm(F, rho, rng, starts=12, iters=400):
    ex, co = ceil_arrays(F)
    if ex is None: return 0.0
    S = ex.shape[1]
    best = 0.0
    for st in range(starts):
        z = rng.random(S)**(1+3*(st % 3)); z *= rho/np.linalg.norm(z)
        val = np.linalg.norm(grad(ex, co, z))
        step = 0.5
        for it in range(iters):
            # numerical gradient of |grad f|^2 via D^2 f . grad f using finite differences along grad f
            g = grad(ex, co, z)
            h = 1e-6*rho/(np.linalg.norm(g)+1e-300)
            Hg = (grad(ex, co, z+h*g)-grad(ex, co, z))/h
            w = z/rho + step*Hg/(np.linalg.norm(Hg)+1e-300)
            w = np.maximum(w, 0); w *= rho/np.linalg.norm(w)
            v = np.linalg.norm(grad(ex, co, w))
            if v > val: z, val = w, v
            else:
                step *= 0.5
                if step < 1e-7: break
        best = max(best, val/rho)
    return best

if __name__ == '__main__':
    rng = random.Random(7); nrg = np.random.default_rng(7)
    cases = [(1,1),(2,1),(3,1),(4,1),(5,1),(1,2),(2,2),(3,2),(4,2),(1,3),(2,3),(3,3),(1,5),(2,5)]
    if len(sys.argv) > 1: cases = [tuple(map(int, c.split(','))) for c in sys.argv[1:]]
    Delta = mpq(1)
    print(" n p mode    max_s ||Psi_s||/(g Y^(s-1)/s^2)   max_m ||U_m||/(Y^m/(8m^2))   ||R||/(Delta Y^(n+1))   K_eff=(||R||/Delta)^(1/(n+1)) Delta/(p n (eps+lam rho^2p))")
    for (n, p) in cases:
        for mode in ('inner', 'alt'):
            Y = 0.5
            small = mpq(1, 10000*n*p)*Delta        # |eps|+|lam| rho^{2p}, so that Y = 1/2
            eps = small/2; rho = 1.0; lam = small/2  # rho=1
            V = make_V(n, mpq(0), Delta, mode, rng)
            B = Barrier(n, p, V, eps, lam, Delta)
            g = float(4*eps+2*lam)
            r1 = max(norm(B.Psi[s], rho, nrg)/(g*Y**(s-1)/s**2) for s in range(1, n+1))
            r2 = max(norm(B.Um[m], rho, nrg)/(Y**m/(8*m*m)) for m in range(1, n+1))
            nR = norm(B.R, rho, nrg)
            K = (nR/float(Delta))**(1/(n+1))*float(Delta)/(p*n*float(small))
            print(f"{n:2d} {p:1d} {mode:6s}  {r1:12.4e}   {r2:12.4e}   {nR/(float(Delta)*Y**(n+1)):12.4e}   {K:9.3f}   (#R={len(B.R)})", flush=True)

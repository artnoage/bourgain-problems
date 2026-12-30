"""Exactly solvable check of Theorem 3 (b),(d),(e): one site, H_0/I = om*y + a*y^2/2 + eps*cos(theta) + eps*b*y*cos(2 theta + 1).
The torus through (theta*,0) is the level curve of H_0 through this point.  Exact values (quadrature of the level curve):
   action   z  = (1/2pi) * int_0^{2pi} y(theta) dtheta          (Theorem 3(e))
   frequency   = 2pi / int_0^{2pi} dtheta/(d_y H_0/I)
They are compared with z, omega from the iteration of Section 2.4 with the moving centre."""
import numpy as np
from scipy.integrate import quad
from c3_kam_point import KAM, run, Kmap
def exact(om, a, eps, b, ts):
    E = eps*np.cos(ts)
    def y(t):
        B = om+eps*b*np.cos(2*t+1); C = eps*np.cos(t)-E
        return -2*C/(B+np.sqrt(B*B-2*a*C)) if a != 0 else -C/B
    def thdot(t): return om+a*y(t)+eps*b*np.cos(2*t+1)
    z = quad(y, 0, 2*np.pi, epsabs=1e-17, epsrel=1e-14, limit=400)[0]/(2*np.pi)
    T = quad(lambda t: 1/thdot(t), 0, 2*np.pi, epsabs=1e-15, epsrel=1e-14, limit=400)[0]
    return z, 2*np.pi/T, y
for (I, om, a, eps, b, ts) in [(1.0, 0.7, 0.0, 1e-3, 0.0, 0.3), (0.3, 0.7, 1.0, 1e-3, 0.0, 2.0), (0.05, 0.31, -2.0, 2e-3, 1.5, 4.1), (1e-6, 1.1, 0.8, 5e-3, -1.0, 5.5), (2.0, 0.05, 1.0, 1e-4, 1.0, 0.0)]:
    kam = KAM(1, 64, 2, [I]); th = 2*np.pi*np.arange(64)/64
    V = np.zeros((len(kam.M), 64))
    V[kam.ix[(0,)]] = I*eps*np.cos(th); V[kam.ix[(1,)]] = I*eps*b*np.cos(2*th+1); V[kam.ix[(2,)]] = I*a/2
    r = run(kam, np.array([om]), V, np.array([ts]), chi0=1e-3, chifac=0.3, nmax=12, verbose=False)
    z, w, y = exact(om, a, eps, b, ts)
    t, yy = Kmap(kam, r, np.linspace(0, 2*np.pi, 40)[:, None])
    dev = np.abs(yy[:, 0]-np.array([y(s) for s in t[:, 0]])).max()
    t0, y0 = Kmap(kam, r, r['x'][None, :])
    print("I=%g om=%g a=%g eps=%g b=%g theta*=%g: z=%.15e (exact %.15e, diff %.1e); omega=%.15f (exact %.15f, diff %.1e); torus-level curve %.1e; K(x*)-(theta*,0): %.1e %.1e"
          % (I, om, a, eps, b, ts, r['z'][0], z, abs(r['z'][0]-z), r['omega'][0], w, abs(r['omega'][0]-w), dev, abs(t0[0, 0]-ts), abs(y0[0, 0])))

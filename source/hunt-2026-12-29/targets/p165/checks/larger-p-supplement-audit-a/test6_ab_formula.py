"""f_p(v)-f_p(u) = a (v-u) + b conj(v-u), a, b as in Section 7: high precision check.
The integrands |u_theta|^(p-1), |u_theta|^(p-3) u_theta^2 are not smooth where the segment [u,v]
passes close to 0; the integral is split at the point of the segment that is closest to 0."""
import numpy as np
from mpmath import mp, mpf, mpc, quad

rng = np.random.default_rng(3)

def gauss(u, v, p, n=400):
    th, wq = np.polynomial.legendre.leggauss(n); th = (th+1)/2; wq = wq/2
    ut = u+th*(v-u)
    return (p+1)/2*np.sum(wq*abs(ut)**(p-1)), (p-1)/2*np.sum(wq*abs(ut)**(p-3)*ut**2)

def residual(u, v, p, a, b):
    return abs(abs(v)**(p-1)*v-abs(u)**(p-1)*u-(a*(v-u)+b*np.conj(v-u)))/(abs(v)**p+abs(u)**p)

mp.dps = 30
for p in (2, 2.5, 3, 4.5, 7, 9):
    worst, arg = -1, None
    for _ in range(200):
        u = rng.normal()+1j*rng.normal(); v = rng.normal()+1j*rng.normal()
        r = residual(u, v, p, *gauss(u, v, p))
        if r > worst: worst, arg = r, (u, v)
    U, V = mpc(arg[0]), mpc(arg[1]); D = V-U; P = mpf(p)
    t0 = -(mp.conj(D)*U).real/abs(D)**2
    pts = [mpf(0), t0, mpf(1)] if 0 < t0 < 1 else [mpf(0), mpf(1)]
    a = (P+1)/2*quad(lambda s: abs(U+s*D)**(P-1), pts, maxdegree=12)
    b = (P-1)/2*quad(lambda s: abs(U+s*D)**(P-3)*(U+s*D)**2, pts, maxdegree=12)
    r = abs(abs(V)**(P-1)*V-abs(U)**(P-1)*U-(a*D+b*mp.conj(D)))/(abs(V)**P+abs(U)**P)
    print("p=%-4s largest residual of 200 pairs, 400 Gauss nodes: %.1e; distance of this segment to 0: %s; "
          "same pair, 30 digits, split integral: %s" % (p, worst, mp.nstr(abs(U+min(max(t0, 0), 1)*D), 3), mp.nstr(r, 3)))

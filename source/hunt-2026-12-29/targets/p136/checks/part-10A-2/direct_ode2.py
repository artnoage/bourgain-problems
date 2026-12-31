"""The case |I| = 292 of direct_ode.py with a finer quadrature on the gaps (the trace identity had shown an error of 6e-3 with 40 nodes)."""
import numpy as np, direct_ode as d, fg_np
from numpy.polynomial.legendre import leggauss
a, Ip = [100.0, 0.0, 40.0], [10.0, 0.1]; nmax = 14; k = np.arange(1, nmax+1)
d.STEPS = 96
Vp, oms = d.finite_gap(Ip, nmax); J = np.zeros(nmax); J[:2] = Ip
for nq in (40, 80, 160, 320):
    I, E0, HK, lam0, xm, xp = d.actions(a, nmax, nq)
    h = I-J; D = np.sum((2*np.pi*k)**3*I)-HK-Vp+np.sum(oms*h)
    print("nq=%d  int u^2/2 - sum 2 pi n I_n = %.1e   2D/|h|^2 from the ODE = %.8f" % (nq, E0-np.sum(2*np.pi*k*I), 2*D/np.sum(h*h)), flush=True)
for m, n in ((6, 64), (10, 96)):
    S, W = leggauss(m); S = (S+1)/2; W = W/2; tot = 0.0; N1 = int(np.max(np.nonzero(I > 1e-11)[0]))+1
    for s, w in zip(S, W):
        g = fg_np.path(J[:N1]+s*h[:N1], n=n, steps=8).quant(); tot += 2*w*(1-s)*(-h[:N1]@g.Hess@h[:N1])
    print("from (53.3), %d Gauss nodes on the segment, %d nodes on the gaps, N=%d: %.8f" % (m, n, N1, tot/np.sum(h*h)), flush=True)

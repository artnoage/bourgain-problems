import numpy as np
from chain import solve
from testC_4415 import setup, make_I, ratios
rng=np.random.default_rng(3)
n, blk, D, Y, tau, M = setup(1)
for kappa in (0.03,0.1,0.3):
    for kind in ("max","corr+","random"):
        I = make_I(kind, blk, D, Y, tau, M, kappa, rng)
        for Q in (4,6,8,12):
            s = solve(n, I, Q=Q)
            gam = (s['w'][None,:]*s['X']).sum(axis=1)*s['de']**2
            R = ratios(s['dV3'], D, Y, tau, M, kappa)
            chi=1+s['xi']
            print("kappa=%.2g %-6s Q=%2d  sum int Gamma/sum|int Gamma| = %.2e   ratio D0 = %.12e   min(chi)-1 = %.2e  max n(chi-1)/kappa = %.3f  max delta=%.3f" % (kappa, kind, Q, gam.sum()/np.abs(gam).sum(), R['D'][0], s['xi'].min(), (n[:,None]*s['xi']).max()/kappa, s['de'].max()))

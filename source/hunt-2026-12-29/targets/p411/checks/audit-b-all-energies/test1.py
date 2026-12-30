import numpy as np, sys
from crossing import *
np.set_printoptions(linewidth=160, precision=4)
for (phi,p,name,W) in [(0.0,0,'contact 0.05',lambda a,b: 0.05*(a==b)),
                       (0.0,1,'contact 0.05',lambda a,b: 0.05*(a==b)),
                       (0.31,0,'exp alternating',lambda a,b: 0.1*(-1)**(abs(a-b))*np.exp(-2.0*abs(a-b))),
                       (0.0,0,'two diagonals d=+-1',lambda a,b: 0.05*(abs(a-b)==1)),
                       (0.31,1,'large contact 1.0',lambda a,b: 1.0*(a==b))]:
    M = Model(lam=3.0, phi=phi, p=p, k=9, marg=25, Wfun=W, wmax=6)
    print('---', name, 'phi',phi,'p',p,'t*',M.tstar,'modes',M.m,'dim',M.dim)
    # reflection identity for the second particle
    s = 0.013+0.02j
    d2 = M.pot(M.tstar - s/2) - M.pot(M.tstar)
    V2 = -(M.ps.T @ (d2[:, None] * M.ps))
    print(' check (6.3):', np.abs(M.V_direct2(s)-V2).max())
    # (6.8) for complex s, all flat modes
    V = M.V(s); D = V[np.ix_(M.flat, M.flat)]
    print(' check (6.8):', np.abs(D - uofs(s)*np.diag(M.g)).max())
    print(' min |g_a|', np.abs(M.g).min(), ' max', np.abs(M.g).max())
    nf = np.setdiff1d(np.arange(M.dim), M.flat)
    print(' min |e_ac| nonflat', np.abs(M.e[nf]).min())
    print(' norm of W on flat modes by |a-p/2|:')
    ro = [(abs(M.c[a]-p/2), np.linalg.norm(M.WM[:, a*M.m+a])) for a in range(M.m)]
    ro.sort()
    print('  ', ' '.join('%.1f:%.1e' % x for x in ro))

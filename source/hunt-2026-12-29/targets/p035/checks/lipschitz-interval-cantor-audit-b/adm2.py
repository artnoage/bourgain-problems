"""details of the largest |F_s'| at a point which is not served and not exceptional"""
import sys, numpy as np, test7y as t
from model import *
m, R, N, Np, S, lam = 2, 2, 5, 8, 24, 1
M = Model(m, R, N, Np)
kap = mu = 0.02
ns = lam+1
while 4*R**(-ns) >= kap: ns += 1
for seed in (25, 3, 7):
    t.DBG.clear()
    t.run(M, seed, S, lam, kap, mu, 0.3, 0.125, ns)
    D = t.DBG; dF, us, p = D['dF'], D['us'], D['p']; exc = D.get('exc', np.zeros_like(us))
    q = (~us) & ~exc
    A = np.where(q, np.abs(dF), 0); s, j, c = np.unravel_index(A.argmax(), A.shape)
    fp = np.diff(D['f'], axis=0)/M.h
    busy = M.leaf[c] if hasattr(M, 'leaf') else c
    print('seed', seed, 's,j,c', s, j, c, "F_s'", dF[s, j, c], "f'", fp[j, c], 'served', us[s, j, c], 'exceptional', exc[s, j, c],
          "mean over s of F_s'", float((p*dF[:, j, c]).sum()), 'quantiles of |F_s\'| at this point', np.round(np.quantile(np.abs(dF[:, j, c]), [0, .25, .5, .75, 1]), 3),
          'number of served s', int(us[:, j, c].sum()))

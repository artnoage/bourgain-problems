"""how far are the F_s from being admissible in the sense of (3.1)?  max |F_s'| at served points and at points which are not served"""
import sys, numpy as np, test7y as t
from model import *
m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); kap = float(sys.argv[9]); mu = float(sys.argv[10])
M = Model(m, R, N, Np); res = []
for seed in range(n0, n1):
    t.DBG.clear()
    ns = lam+1
    while 4*R**(-ns) >= kap: ns += 1
    A2 = 0.125
    t.run(M, seed, S, lam, kap, mu, 0.3, A2, ns)
    dF, us = t.DBG['dF'], t.DBG['us']
    fsl = np.abs(np.diff(t.DBG['f'], axis=0)/M.h)
    q = (~us) & ~t.DBG.get('exc', np.zeros_like(us))
    res.append((np.abs(dF[us]).max() if us.any() else 0, np.abs(dF[q]).max() if q.any() else 0, fsl.max()))
res = np.array(res)
print(sys.argv[1:], 'max |F_s\'| served: %.2f ; not served: median %.2f max %.2f (seed %d)' % (res[:, 0].max(), np.median(res[:, 1]), res[:, 1].max(), n0+int(res[:, 1].argmax())))

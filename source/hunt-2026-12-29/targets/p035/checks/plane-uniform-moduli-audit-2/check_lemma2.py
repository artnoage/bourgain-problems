import numpy as np
from math import log, sqrt
from stress_prop14 import *

Ny = 2048
lam = bumps(Ny, [0.2, 0.3, 0.36, 0.7], [1, 1e-6, 1e-3, 1e-9], 1.0 / 512, 1e-11)
for nmin in (log(1e-9), log(1e-12), log(1e-15), log(1e-18)):
    for dn in (0.05, 0.0125):
        sg = make_sgrid(nmin, log(0.5), dn)
        V, LAM, AL, GG, QB, XX = forward(lam, haar_h(Ny, 1, 1), sg, 1.0 / Ny, 24.0, 5)
        geo = geometry(V, sg, 1.0 / Ny)
        q = np.abs(XX) / geo['l']
        ng = np.log(sg)
        out = []
        for off in (0, 1, 2, 4, 8):
            kk = np.searchsorted(ng, nmin + off)
            out.append('%.4f' % q[kk:].max())
        i = np.unravel_index(q.argmax(), q.shape)
        print('s_min=%.0e dn=%.4f max|m-y|/l for n>=n_min+(0,1,2,4,8): %s ; argmax n-nmin=%.2f y=%.4f' % (np.exp(nmin), dn, out, ng[i[0]] - nmin, i[1] / Ny), flush=True)

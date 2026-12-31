import numpy as np
from math import log, sqrt
from stress_prop14 import *

print('--- refinement of the geometry (Lemma 1: p>0, gamma>0) and of sup E<u>_1')
for Ny, dn in ((2048, 0.05), (2048, 0.0125), (4096, 0.0125), (8192, 0.00625)):
    sg = make_sgrid(log(1e-9), log(0.5), dn)
    lam = bumps(Ny, [0.2, 0.3, 0.36, 0.7], [1, 1e-6, 1e-3, 1e-9], 1.0 / 512, 1e-11)
    V, LAM, AL, GG, QB, XX = forward(lam, haar_h(Ny, 1, 1), sg, 1.0 / Ny, 24.0, 5)
    geo = geometry(V, sg, 1.0 / Ny)
    print('Ny=%d dn=%.4f: min p=%.3e  min(gamma)=%.3e  max|a|=%.5f  min e=%.3e  max alpha=%.4f  max|m-y|/l=%.4f' % (
        Ny, dn, geo['p'].min(), geo['gam'].min(), np.abs(geo['a']).max(), geo['e'].min(), AL.max(), (np.abs(XX) / geo['l']).max()), flush=True)
x = np.linspace(0, 6.5, 131); w = np.exp(-x ** 2 / 2); w[0] *= 0.5; w /= w.sum()
for Ny, dn in ((1024, 0.05), (2048, 0.05), (2048, 0.025), (2048, 0.0125), (4096, 0.0125)):
    lam = bumps(Ny, [0.2, 0.3, 0.36, 0.7], [1, 1e-6, 1e-3, 1e-9], 1.0 / 512, 1e-11)
    for A in (2.0, 3.0):
        r = run(lam, haar_h(Ny, 1, 1), log(1e-9), log(0.5), dn, log(1e-6), A, 6.0, 0.05, x[:, None], w, verbose=False)
        print('Ny=%d dn=%.4f A=%.0f: sup E<u>_1 = %.4e   |u|max=%.4f' % (Ny, dn, A, np.nanmax(r['cell'][r['k0']:]), r['maxu'].max()), flush=True)

"""Two exact first integrals of the autonomous block system, as an independent check of (4.1), (4.2) and of the mechanism:
 (i) H + eps F (energy);  (ii) N_G = sum_{n in G} |z_n|^2, because F depends on the clock only through |<u,c_i>| (invariance u -> e^{i phi} u).
Energy balance: lam_1 dI_1 + a_1 d(I_1^2)/2 = - sum_G (lam_n dI_n + a_n d(I_n^2)/2) up to eps F, although each clock action hardly moves."""
import sys, runpy, numpy as np
sys.argv = ['block.py', '0.05', '0.3', '5000', '80', '20', '150', '5', '0', '1']
g = runpy.run_path('block.py'); X, w, lam, a, fam, H = (g[k] for k in ('X', 'w', 'lam', 'a', 'fam', 'H'))
I = np.array([x[0::2]**2 + x[1::2]**2 for x in X]); NG = I[:, 1:].sum(axis=1)
en = lambda J: lam*J + 0.5*a*J**2
print('N_G: start %.15f, max relative drift along the orbit %.2e' % (NG[0], np.abs(NG/NG[0]-1).max()))
print('energy H+eps F: relative drift %.2e' % abs(H(X[-1], fam())/H(X[0], fam()) - 1))
d = en(I[-1]) - en(I[0]); print('energy gained by mode 1: %.8f; energy lost by the clock: %.8f; largest relative change of one clock action: %.4f' % (d[0], -d[1:].sum(), np.abs(I[-1, 1:]/I[0, 1:]-1).max()))

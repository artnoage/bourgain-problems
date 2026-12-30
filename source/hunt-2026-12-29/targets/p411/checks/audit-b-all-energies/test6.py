"""Audit B.  Adversarial test on the full two-dimensional box (no mode compression): eigenvectors of H near E = 0.

Box {-L..L}^2, Dirichlet.  t = t_* + s/2 with t_* the crossing phase for p = 0.  For the eigenvectors with |E| <= win:
  PN   = participation number 1/sum|psi|^4,
  diag = extension along the diagonal: sqrt of the variance of (n1+n2)/2 ; anti = the same for (n1-n2)/2.
Numerical illustration only; it proves nothing.
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, sys, time
from multiprocessing import Pool
import scipy.sparse as sp, scipy.sparse.linalg as sla
om = (np.sqrt(5)-1)/2

def box(lam, phi, t, U, L):
    n = np.arange(-L, L+1); N = len(n)
    d1 = 2*lam*np.cos(2*np.pi*(t + n*om)); d2 = 2*lam*np.cos(2*np.pi*(phi + t + n*om))
    A = sp.diags([np.ones(N-1), np.ones(N-1)], [1, -1]); I = sp.identity(N)
    n1, n2 = np.meshgrid(n, n, indexing='ij')
    H = sp.kron(A + sp.diags(d1), I) + sp.kron(I, A + sp.diags(d2)) + sp.diags(U(n1, n2).astype(float).ravel())
    return H.tocsc(), n1.ravel(), n2.ravel()

def job(a):
    lab, lam, phi, s, Uf, L, nev = a
    t = 0.25 - phi/2 + s/2
    H, n1, n2 = box(lam, phi, t, UFUN[Uf], L)
    E, V = sla.eigsh(H, k=nev, sigma=1.234567e-9, which='LM')
    p = V**2; PN = 1/(p**2).sum(0)
    x, y = (n1+n2)/2, (n1-n2)/2
    sd = np.sqrt(np.maximum(0, (p*(x[:, None]-(p*x[:, None]).sum(0))**2).sum(0)))
    sa = np.sqrt(np.maximum(0, (p*(y[:, None]-(p*y[:, None]).sum(0))**2).sum(0)))
    # keep eigenvectors that live away from the boundary
    cen = np.maximum(np.abs((p*n1[:, None]).sum(0)), np.abs((p*n2[:, None]).sum(0))) < 0.8*L
    return lab, lam, phi, s, np.abs(E).max(), int(cen.sum()), PN[cen].max(), np.median(PN[cen]), sd[cen].max(), sa[cen].max(), np.abs(E).min()

UFUN = {
    'zero': lambda a, b: 0*a,
    'contact .02': lambda a, b: 0.02*(a == b),
    'contact .3': lambda a, b: 0.3*(a == b),
    'two diagonals .02': lambda a, b: 0.02*(np.abs(a-b) == 1),
    'alternating .02': lambda a, b: 0.02*(1-2*(np.abs(a-b) % 2))*np.exp(-1.0*np.abs(a-b)),
    'alternating along the diagonal .02': lambda a, b: 0.02*(a == b)*(1-2*(np.abs(a) % 2)),
}
if __name__ == '__main__':
    t0 = time.time(); L = 40
    jobs = []
    phis = {'phi=0': 0.0, 'phi=.31': 0.31, 'phi=1/2-.03': 0.47, 'phi=1/2+3om+1e-3': (0.5+3*om+1e-3) % 1, 'phi=1/2+1e-4': 0.5001, 'phi=1/2 (excluded)': 0.5}
    for ph, phi in phis.items():
        for Uf in UFUN:
            for s in (1e-1, 1e-3, 1e-6):
                jobs.append((ph + ' | U: ' + Uf, 2.0, phi, s, Uf, L, 70))
    with Pool(8) as P: R = P.map(job, jobs, chunksize=1)
    print('lam=2, box half side %d, 70 eigenvalues nearest to 0; only eigenvectors centred in the inner 80%%' % L)
    print('%-62s %8s %9s %4s %8s %8s %9s %9s' % ('case', 's', 'max|E|', 'n', 'max PN', 'med PN', 'max sdiag', 'max santi'))
    for r in R:
        print('%-62s %8.0e %9.1e %4d %8.1f %8.1f %9.2f %9.2f' % (r[0], r[3], r[4], r[5], r[6], r[7], r[8], r[9]))
    print('done %.0f s' % (time.time()-t0))

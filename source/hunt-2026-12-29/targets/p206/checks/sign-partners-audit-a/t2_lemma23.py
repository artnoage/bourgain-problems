"""Own test of the Claim in Lemma 2.3 (uniform positivity).
v on Z/N1, vhat(s)=0 for s mod P in R and |s|_{N1}>L ; quadratic form avg theta(t0+i/N1)|v(i)|^2.
lambda_min for N1 = P*k, several t0; is it bounded below when N1 grows?
Compared: |R| = 2nu (hypothesis), |R| = nu, |R| = nu-1.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
from multiprocessing import Pool
P = 27
def lam_min(theta_vals, R, L):
    N1 = theta_vals.size; s = np.arange(N1); ds = np.minimum(s, N1-s)
    allowed = ~(np.isin(s % P, list(R)) & (ds > L))
    F = np.exp(2j*np.pi*np.outer(np.arange(N1), s[allowed])/N1)/np.sqrt(N1)
    A = F.conj().T @ (theta_vals[:, None]*F)
    return np.linalg.eigvalsh(A)[0]
def th(t, iv):
    d = np.full(t.shape, np.inf)
    for c, w in iv: d = np.minimum(d, np.abs((t-c+0.5) % 1-0.5)-w)
    return np.minimum(1, (np.maximum(d, 0)*P)**2)
def nu(iv):
    best = 0
    for t in [c+e*w for c, w in iv for e in (-1, 0, 1)]:
        tt = t+np.arange(P)/P; cnt = np.zeros(P, bool)
        for c, w in iv: cnt |= (np.abs((tt-c+0.5) % 1-0.5) <= w+1e-12)
        best = max(best, int(cnt.sum()))
    return best
tests = {'one interval, length 2.5/P': [(0.31, 1.25/P)],
         'three short intervals (3 zeros in one fibre)': [(0.11, 0.2/P), (0.11+5/P, 0.2/P), (0.11+12/P, 0.2/P)],
         'interval 1.5/P + interval 0.8/P': [(0.2, 0.75/P), (0.55, 0.4/P)]}
ks = (2, 4, 8, 16)
def job(a):
    name, iv, lenR, d, L = a
    R = [(5+i*d) % P for i in range(lenR)]; row = []
    for k in ks:
        N1 = P*k
        if 2*L >= N1: row.append(float('nan')); continue
        row.append(min(lam_min(th(t0+np.arange(N1)/N1, iv), R, L) for t0 in (0.0, 0.37/N1, 0.81/N1)))
    return a, row
if __name__ == '__main__':
    jobs = []
    for name, iv in tests.items():
        n = nu(iv)
        for lenR in (2*n, n, n-1):
            if lenR < 1: continue
            for d in (1, 2):
                for L in (0, 6, 20): jobs.append((name, iv, lenR, d, L))
    last = None
    with Pool(8) as pool:
        for a, row in pool.imap(job, jobs):
            name, iv, lenR, d, L = a
            if name != last: print('---', name, ' nu_P =', nu(iv), flush=True); last = name
            print(f'|R|={lenR:2d} (2nu={2*nu(iv)}) d={d} L={L:2d}  lambda_min, N1=27*{ks}:', ' '.join('%9.2e' % x for x in row), flush=True)

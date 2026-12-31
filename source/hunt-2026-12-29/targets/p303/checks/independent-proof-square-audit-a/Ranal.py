"""R(C(t)) by tanh-sinh quadrature between the critical energies: analytic inside W (Theorem 1), singular at walls."""
import numpy as np, sys, time
from scipy.linalg import expm
from multiprocessing import Pool
from qw import haar, critical_points, summary
from walls import herm, refine, dirac_plane, dirac_coin, fold_coin, pair_coin, balanced_in
from fastM import Mfast
PI = np.pi
hh = 0.17
j = np.arange(-19, 20)
xx = j * hh
TS_u = PI / 2 * np.sinh(xx)
# distances to the two end points on [0,1]: d0 = 1/(1+exp(-2u)), d1 = 1/(1+exp(2u))
D0 = 1 / (1 + np.exp(-2 * TS_u))
D1 = 1 / (1 + np.exp(2 * TS_u))
WW = hh * PI / 2 * np.cosh(xx) * 2 * D0 * D1


def Rmat(C, oms, tol=1e-8):
    """oms: critical energies mod pi, sorted"""
    oms = np.sort(np.mod(oms, PI))
    tot = np.zeros((4, 4), complex)
    for a, b in zip(oms, np.concatenate([oms[1:], [oms[0] + PI]])):
        L = b - a
        if L < 1e-13:
            continue
        for d0, d1, w in zip(D0, D1, WW):
            if w < 1e-15:
                continue
            s = a + L * d0 if d0 < 0.5 else b - L * d1
            M = Mfast(s + 1e-9j, C, tol=tol, n0=16)[0]
            N = np.linalg.inv(M)
            tot += w * L * (N.conj().T @ N)
    return tot / PI - np.eye(4)


def track(C, cps):
    out = []
    for r in cps:
        o, k, u, res, sm = refine(C, r['E'], r['k'], r['u'])
        out.append(o)
    return np.array(out)


def job(a):
    C, oms = a
    return Rmat(C, oms)


if __name__ == '__main__':
    t0 = time.time()
    rng = np.random.default_rng(1)
    C0 = haar(rng); C0 = haar(rng)
    cps = critical_points(C0)
    print(summary(cps), np.round([r['omega'] for r in cps], 4))
    A = herm(rng); A /= np.linalg.norm(A)
    n = 16; h = 0.06
    th = (np.arange(n) + 0.5) * PI / n
    ts = h * np.cos(th)
    jobs = []
    for t in ts:
        C = C0 @ expm(1j * t * A)
        jobs.append((C, track(C, cps)))
    with Pool(8) as p:
        Rs = p.map(job, jobs)
    Rs = np.array(Rs)
    print('hermitian', abs(Rs - np.conj(np.swapaxes(Rs, 1, 2))).max(), 'order of energies constant:', len({tuple(np.argsort(np.mod(o, PI))) for _, o in jobs}) == 1)
    coef = np.array([2 / n * (np.cos(m * th)[:, None, None] * Rs).sum(0) for m in range(n)])
    print('Chebyshev coefficients of t->R(C(t)), |t|<%.2f, inside W:' % h, ' '.join('%.1e' % x for x in np.abs(coef).max((1, 2))))
    print('eigenvalues of R(C0-ish):', np.linalg.eigvalsh(Rs[n // 2]), 'time %.0fs' % (time.time() - t0))

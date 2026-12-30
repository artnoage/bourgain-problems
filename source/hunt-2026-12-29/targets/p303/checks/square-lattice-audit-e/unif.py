"""Test of the uniform bound in the corrected text: N = 0 + delta_0^{-1} + O(lambda) in the splitting phi+phi^perp, for K|eps|^{3/2} <= |sigma| <= 2 rho on all six sheets.
Prints max over the six-fold circle of |N - (0+delta_0^{-1})|/lambda.   usage: unif.py seed eps lam1,lam2,... r1,r2,... nphi"""
import sys, multiprocessing as mpc
import numpy as np, mpmath as mp
from flint import arb
import sixfold as S
from lead import data
def job(a):
    r, j = a; m = SH.M(arb(r), 12*mp.pi*j/NPHI); m = [S.f2m(x) for x in m]; n = mp.matrix([[m[4*i+k] for k in range(4)] for i in range(4)])**-1
    return np.array([[complex(n[i, k]) for k in range(4)] for i in range(4)])
if __name__ == '__main__':
    seed = int(sys.argv[1]); eps = mp.mpf(sys.argv[2]); lams = sys.argv[3].split(','); radii = sys.argv[4].split(','); NPHI = int(sys.argv[5])
    F = S.Family(seed); phi, psi, chi, k0, a, M1 = data(F); toN = lambda m: np.array([[complex(m[i, j]) for j in range(m.cols)] for i in range(m.rows)])
    ph = toN(phi)[:, 0]; a = toN(a); U, sv, Vh = np.linalg.svd(np.eye(4)-np.outer(ph, ph.conj())); E = U[:, :3]; N0 = E@np.linalg.inv(E.conj().T@a@E)@E.conj().T
    print('seed', seed, 'eps', sys.argv[2], '|delta_0^{-1}| = %.4f' % np.linalg.norm(N0, 2), flush=True)
    for lam in lams:
        C, th0, p = F.solve(mp.mpf(lam), eps); SH = S.Sheet(C, th0, mp.mpf(lam), eps); out = []
        with mpc.Pool(8) as pool:
            for r in radii:
                Ns = pool.map(job, [(r, j) for j in range(-NPHI//2, NPHI//2)], chunksize=2); l = float(lam)
                out.append('r=%s: %.3f (N phi %.3f, phi^*N %.3f, last block %.3f)' % (r, max(np.linalg.norm(n-N0, 2) for n in Ns)/l, max(np.linalg.norm(n@ph) for n in Ns)/l, max(np.linalg.norm(ph.conj()@n) for n in Ns)/l, max(np.linalg.norm(E.conj().T@(n-N0)@E, 2) for n in Ns)/l))
        print('lambda', lam, 'max|N-(0+delta_0^-1)|/lambda', ' | '.join(out), flush=True)

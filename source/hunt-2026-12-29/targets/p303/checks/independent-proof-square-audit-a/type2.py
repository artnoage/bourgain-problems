"""Theorem 1 at coins with dim ker(1-TC)=2 but no balanced vector in the kernel (0 outside the numerical range): the coin is in W and
M(s;C) must be holomorphic near (s_0,C_0).  Test: t -> M(s_0+i0; C_0 exp(itA)) has a rapidly convergent polynomial fit; compare with a
Dirac coin (0 inside the numerical range), where it must be singular."""
import numpy as np, time
from scipy.linalg import expm
from walls import g1, complement, herm, dirac_coin, balanced_in
from fastM import Mfast
from qw import critical_points, summary


def plane(rng, sign):
    while True:
        A = rng.standard_normal((4, 2)) + 1j * rng.standard_normal((4, 2))
        E, _ = np.linalg.qr(A)
        v = g1(E)
        if sign * v > 0.05:
            return E, v


rng = np.random.default_rng(3)
for sign in (-1, 1):
    for t in range(3):
        E, v = plane(rng, sign)
        K = herm(rng, 2)
        C0 = dirac_coin(E, K)
        cps = critical_points(C0, N=24, iters=40)
        if sign < 0:
            near = min(min(r['omega'], np.pi - r['omega']) for r in cps)
        else:
            near = min(min(r['omega'], np.pi - r['omega']) for r in cps)
        A = herm(rng)
        A /= np.linalg.norm(A)
        h = 0.02
        n = 20
        xs = np.cos((np.arange(n) + 0.5) * np.pi / n) * h
        vals = np.array([Mfast(1e-11j, C0 @ expm(1j * x * A), tol=1e-11)[0].ravel() for x in xs])
        # Chebyshev coefficients
        th = (np.arange(n) + 0.5) * np.pi / n
        coef = np.array([2 / n * (np.cos(j * th)[:, None] * vals).sum(0) for j in range(n)])
        mag = np.abs(coef).max(1)
        print('0 in numerical range' if sign > 0 else '0 not in numerical range', 'disc %.3f' % v, summary(cps), 'distance of the energy 0 to the critical energies %.3f' % near)
        print('   Chebyshev coefficients of t->M(0+i0;C(t)), |t|<%.2f:' % h, ' '.join('%.1e' % m for m in mag[:14]), flush=True)

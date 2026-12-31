"""Question (h) in Section 3 of AUDIT-PAPER-3.md: families of coins with a forced double eigenvalue of R(C), and how they fit to the proof.
1. Kramers type: V \bar C V^{-1} = C with V e_E = e_W, V e_W = -e_E, V e_N = e_S, V e_S = -e_N (a copy of Sp(2) in U(4), dimension 10).
   J = (inversion x -> -x) V K commutes with the shift, with 1 x C and with P, and J^2 = -1.  So R(C) commutes with an antiunitary
   operator of square -1, and all its eigenvalues have even multiplicity.
2. Lattice symmetry: coins which commute with the dihedral group of the square (3 parameters; contains the Grover coin)."""
import numpy as np
from walk import *

rng = np.random.default_rng(5)
V = np.zeros((4, 4)); V[1, 0] = 1; V[0, 1] = -1; V[3, 2] = 1; V[2, 3] = -1


def Rrho(C, rho=0.97, n=192, nz=384):
    """R_rho = sum rho^{2n} a_n^* a_n, from N = 1/M on the circle of radius rho"""
    k = 2 * np.pi * np.arange(n) / n
    k1, k2 = np.meshgrid(k, k, indexing='ij')
    d = np.stack([np.exp(1j * k1), np.exp(-1j * k1), np.exp(1j * k2), np.exp(-1j * k2)], -1).reshape(-1, 4)
    A = d[:, :, None] * C[None]
    R = np.zeros((4, 4), complex)
    for t in 2 * np.pi * np.arange(nz) / nz:
        M = np.linalg.inv(np.eye(4) - rho * np.exp(1j * t) * A).mean(0)
        N = np.linalg.inv(M)
        R += N.conj().T @ N
    return R / nz - np.eye(4)


def report(name, C):
    try:
        w, re, cr = word(C)
        th = np.array([np.angle(c['w']) for c in cr if c['real']])
        gaps = np.diff(np.sort(np.concatenate([th, [th.min() + 2 * np.pi]]))) if len(th) else [np.nan]
        s = 'word %-16s r=%2d, smallest distance of two real levels %.4f, |levels| of the others %s' % (
            w, len(w), min(gaps), np.round(sorted(abs(c['w']) for c in cr if not c['real']), 3))
    except AssertionError:
        s = 'critical points degenerate or not isolated'
    print('%s: eigenvalues of R_0.97(C): %s; %s' % (name, np.round(np.linalg.eigvalsh(Rrho(C)), 6), s), flush=True)


for t in range(4):
    A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); A = A + A.conj().T
    X = 1j * A; X = (X + V @ X.conj() @ V.T) / 2           # Lie algebra of the group
    lam, Q = np.linalg.eig(X); C = Q @ np.diag(np.exp(lam)) @ np.linalg.inv(Q)
    assert np.allclose(C @ C.conj().T, np.eye(4)) and np.allclose(V @ C.conj() @ V.T, C)
    report('Kramers coin %d' % t, C)

one = np.ones((4, 4)) / 4                                   # order E, W, N, S
sgn = np.outer([1, 1, -1, -1], [1, 1, -1, -1]) / 4
P = np.eye(4) - one - sgn
for t in range(2):
    a, b, c = np.exp(1j * rng.uniform(0, 6.28, 3))
    report('symmetric coin %d' % t, a * one + b * sgn + c * P)
for t in range(2):
    report('Haar coin %d' % t, haar(rng))

"""The explicit coin of forced_small.py (first solution), C = (1/30) * matrix over Z[i]: exact checks again from the explicit matrix, and R_rho numerically."""
from forced_exact import *
import numpy as np
import cmath
from walk import *

rows = [[(9, 9), (-9, 9), (12, 12), (-12, 12)],
        [(9, 9), (9, -9), (12, 12), (12, -12)],
        [(0, 16), (-16, 8), (0, -12), (12, -6)],
        [(16, 8), (0, -16), (-12, -6), (0, 12)]]
C = [[G(fmpq(a, 30), fmpq(b, 30)) for a, b in r] for r in rows]
Id = mat([[int(i == j) for j in range(4)] for i in range(4)])
Cs = [[C[j][i].conj() for j in range(4)] for i in range(4)]
print('C C^* = 1:', eq(mm(C, Cs), Id), '  V conj(C) V^-1 = C:', eq(mm(mm(V, conjm(C)), Vi), C), '  det C =', det(C).co(0))
F = FC(C)
g2, g3, D = weier(F)
k0, D1 = order_at(D, G(0))
dD = G(D1.a.derivative(), D1.b.derivative())
print('Disc_C = w^%d D(w), deg D = %d, deg gcd(D, D\') = %d' % (k0, D1.deg(), gcd(D1, dD).deg()))
mI = lambda I, J: det([[C[i][j] for j in J] for i in I])
print('principal minors m_EN, m_ES, m_WN, m_WS:', [mI(I, I).co(0) for I in ((0, 2), (0, 3), (1, 2), (1, 3))])

Cn = floats(C)
w_, re, cr = word(Cn)
print('word', w_, 'number of real critical points', len(re))
print('real levels (angle of w):', np.round(sorted(np.angle(c['w']) for c in re), 6))
print('other levels |w|:', np.round(sorted(abs(c['w']) for c in cr if not c['real']), 4))
from itertools import product


def Rrho(C, rho, n, nz):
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


for rho, n, nz in ((0.9, 128, 256), (0.97, 256, 512), (0.985, 384, 768)):
    print('rho = %.3f: eigenvalues of R_rho = sum rho^(2n) a_n^* a_n:' % rho, np.round(np.linalg.eigvalsh(Rrho(Cn, rho, n, nz)), 9), flush=True)

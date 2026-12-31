"""V = 4 int_{|w|<1} A du dv along C_eps -> C_b (c_13 = 0, seed 1) and for C_b itself: V stays bounded and converges."""
import numpy as np
from walk import *
from periods import area
from bounded_test import randherm, polys, order_at
from flow import expi

def Varea(C, nr=260, na=4096):
    F = Fcoef(normdet(C))
    x, wx = np.polynomial.legendre.leggauss(nr)
    r = (x + 1) / 2; wr = wx / 2
    th = 2 * np.pi * (np.arange(na) + .5) / na
    W = r[:, None] * np.exp(1j * th)[None, :]
    A = area(F, W.ravel()).reshape(W.shape)
    return 4 * (A.mean(axis=1) * 2 * np.pi * r * wr).sum()

rng = np.random.default_rng(1)
u = rng.normal(size=4) + 1j * rng.normal(size=4); al = rng.uniform(1, 5); randherm(rng)
Q = haar(rng); al, be = rng.uniform(1, 2.5), rng.uniform(3, 5.5); randherm(rng)
A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); A[0, 2] = 0
c3 = A[:, 2] / np.linalg.norm(A[:, 2]); cols = [c3]
for v in A[:, [0, 1, 3]].T:
    for q in cols:
        v = v - q * (q.conj() @ v)
    cols.append(v / np.linalg.norm(v))
Cb = np.array([cols[1], cols[2], cols[0], cols[3]]).T
H = randherm(rng)
print('c_13', abs(Cb[0, 2]))
F = Fcoef(normdet(Cb)); D = disc_poly(F)
print('Disc coefficients', np.round(np.abs(D[:25]) / max(abs(D)), 8))
for e in (.3, .1, .03, .01, .003, .001, .0003, 0):
    print(e, Varea(Cb @ expi(e * H)), Varea(Cb @ expi(e * H), 400, 8192), flush=True)
p = D[4:21]
ws = np.roots(p[::-1]); print(sorted(np.round(abs(ws), 5)))

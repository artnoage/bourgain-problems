"""Checks of sixfold.py: (1) residue formula against a 2D sum, (2) moving contour against the straight contour, (3) M returns after six turns, (4) calibration."""
import sys, time
import numpy as np, mpmath as mp
from flint import acb, arb
import sixfold as S
seed = int(sys.argv[1]); lam = sys.argv[2]; eps = sys.argv[3]
F = S.Family(seed); C, th0, p = F.solve(lam, eps)
print('seed', seed, 'lambda', lam, 'eps', eps, 'p', [mp.nstr(x, 6) for x in p], 'theta_0', mp.nstr(th0, 10))
Cn = np.array([[complex(C[i, j]) for j in range(4)] for i in range(4)]); print('unitarity', np.abs(Cn@Cn.conj().T-np.eye(4)).max())
z = 0.93*np.exp(0.3j); n = 700; k = 2*np.pi*np.arange(n)/n; X, Y = np.meshgrid(np.exp(1j*k), np.exp(1j*k), indexing='ij')
Mt = np.zeros((4, 4), complex)
for i in range(n):
    D = np.zeros((n, 4), complex); D[:, 0] = X[i]; D[:, 1] = 1/X[i]; D[:, 2] = Y[i]; D[:, 3] = 1/Y[i]
    Mt += np.linalg.inv(np.eye(4)[None]-z*D[:, :, None]*Cn[None]).sum(0)
Mt /= n*n
Ms = np.array([S.fl(x) for x in S.simple(S.m2f(C), acb(z.real, z.imag), 600)]).reshape(4, 4)
print('(1) residue formula - 2D sum:', np.abs(Ms-Mt).max())
sh = S.Sheet(C, th0, mp.mpf(lam), mp.mpf(eps))
r = arb('1'); t0 = time.time(); M, info = sh.M(r, mp.pi/2, True); print('info', info, 'time', round(time.time()-t0, 2))
z = sh.z(r, S.PI/2)
for n in (16000, 24000): Ms = S.simple(sh.C, z, n); print('(2) moving - straight contour at sigma=i, n=%d:' % n, max(abs(S.fl(M[i]-Ms[i])) for i in range(16)), ' |M|', max(abs(S.fl(x)) for x in M))
r = arb('0.1'); M = sh.M(r, mp.pi/2); M1, i1 = sh.M(r, mp.pi/2-6*mp.pi, True); M2, i2 = sh.M(r, mp.pi/2+6*mp.pi, True); print(i1, i2)
print('(3) angle pi/2-6pi against pi/2+6pi:', max(abs(S.fl(M1[i]-M2[i])) for i in range(16)), ' against pi/2 (must differ):', max(abs(S.fl(M1[i]-M[i])) for i in range(16)))
Ma = sh.M(r, mp.mpf('3.0')); Mb = sh.M(r, mp.mpf('3.0')-2*mp.pi); print('    next sheet differs by', max(abs(S.fl(Ma[i]-Mb[i])) for i in range(16)))
S.NG = 34; M3 = sh.M(r, mp.pi/2-6*mp.pi); print('(4) quadrature 26 against 34 nodes per panel:', max(abs(S.fl(M1[i]-M3[i])) for i in range(16)))

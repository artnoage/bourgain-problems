"""Exact consequences of Theorem B for u_0 = C(Q+f+Psi(f)) on M (radial data): u - S - z -> 0 and the local decay give at t = 0
   mass(u_0) = ||Q||^2 + ||z*||^2,  H(u_0) = H(S) + H(z*),  V(u_0) = V(z*) - 4 H(u_0),  int |x|^2|u|^2 at t=0 is int |x|^2 |z*|^2,
   H = 1/2||grad u||^2 - 1/4||u||_4^4,  V = Im int conj(u) x.grad u,  H(S) = ||yQ||^2/8.   z* = T g is explicit."""
import sys, numpy as np
from math import gamma, pi
from scipy.special import j1
from radial import *
src = sys.argv[1]; D = np.load(src); G = Radial(float(D['R']), int(D['n'])); S = Soliton(G); polish(G, S)
sq, r, w = G.sq, G.r, G.wq; s, a = float(D['s']), float(D['a'])
c0 = np.sqrt((2 * pi) ** 2 / (pi * gamma(s + 1) / (2 * a) ** (s + 1))) * np.exp(0.7j)
J1 = -(j1(np.outer(r, G.k)) * G.k[None, :]) * G.phin[None, :]
def d_r(f): c = sq * f; A = G.T @ c.real + 1j * (G.T @ c.imag); return J1 @ A.real + 1j * (J1 @ A.imag)
mass = lambda f: (w * abs(f) ** 2).sum()
H = lambda f, fr: .5 * (w * abs(fr) ** 2).sum() - .25 * (w * abs(f) ** 4).sum()
V = lambda f, fr: (w * np.imag(np.conj(f) * r * fr)).sum()
# z* on a Gauss-Legendre grid
x, wx = np.polynomial.legendre.leggauss(600); x = 12.5 * (x + 1); wx = 12.5 * wx * 2 * pi * x
k = x / 2; gh = c0 * k ** s * np.exp(-a * k ** 2); ghp = gh * (s / k - 2 * a * k); C = np.exp(1j) / (4j * pi) * np.exp(1j * x ** 2 / 4)
zs = C * gh; zsr = C * (1j * x / 2 * gh + .5 * ghp)
yQ2 = (w * (r * S.Q) ** 2).sum(); print('||yQ||^2 =', yQ2, ' ||z*||^2/eps^2 =', (wx * abs(zs) ** 2).sum(), ' int |x|^2|z*|^2/eps^2 =', (wx * x ** 2 * abs(zs) ** 2).sum())
for e, ep in enumerate(D['eps']):
    Hz = .5 * ep ** 2 * (wx * abs(zsr) ** 2).sum() - .25 * ep ** 4 * (wx * abs(zs) ** 4).sum(); Vz = ep ** 2 * (wx * np.imag(np.conj(zs) * x * zsr)).sum()
    f = ep * (D['U0g'][0] + D['varpi'][0]) / sq; full = f + (D['zeta_r'][0][:, e] + D['w'][0][:, e]) / sq
    for nm, h in (('full datum  ', full), ('linear datum', f)):
        v = S.Q + h; vr = d_r(v); u = v; ur = vr - .5j * r * v            # |u_0| = |v_0|, phase factor removed
        Hu, Vu = H(u, ur), V(u, ur); M2 = 8 * H(v, vr)                    # int |x|^2|u|^2 at t=0 equals 8 H(v_0)
        print('eps %.3f %s [H(u0)-H(S)]/H(z*) = %.8f   [V(u0)+4H(u0)]/V(z*) = %.8f   int|x|^2|u|^2(0) / int|x|^2|z*|^2 = %.8f' % (ep, nm, (Hu - yQ2 / 8) / Hz, (Vu + 4 * Hu) / Vz, M2 / (ep ** 2 * (wx * x ** 2 * abs(zs) ** 2).sum())))

"""Test 7: what the normalization flow does.  N = 6 modes, random real analytic potential (kappa_i = e^{-i}), cubic NLS, degrees 4 and 6.
 Forcing of the mode n by modes < n (monomials containing exactly one factor of the mode n and otherwise only lower modes), before and after
 the flow (t=1), relative to n^2 I_n^{1/2}, for I_j = exp(-2 r j^theta), theta = 1.5, r = 1."""
import numpy as np
from flow import *
from nls import *
rng = np.random.default_rng(4)
N = 6; M = 60; rmax = 6
W1 = np.zeros((M, M)); dWs = [W_cos(M, 2*i) for i in range(1, 9)]+[W_cos(M, 2*i-1) for i in range(1, 9)]
v = np.array([np.exp(-i) for i in range(1, 9)]*2)*rng.uniform(-1, 1, 16)
lam, dlam, U, dU = data(M, N, W1, dWs, v)
j = np.arange(1, N+1)
C0 = max(1, np.abs(lam-j**2).max(), np.abs(dlam).sum(1).max())
gauge = lambda e: sum(e[:N]) == sum(e[N:])
fl = Flow(N, lam[None], np.zeros((1, N, 0)), C0, rmax, gauge)
mu = 0.01
P0 = P_coeffs(fl, M, N, U, np.zeros((M, N, 0)), {2: 1.0}, mu)[:, None, :].astype(complex)
print("C0 =", round(C0, 3), " monomials", len(fl.G), " fast", fl.fast.sum(), " triples", len(fl.alg.i1))
P = P0.copy(); nt = 400; dt = 1/nt
for it in range(nt):
    k1 = fl.rhs(P); k2 = fl.rhs(P+dt/2*k1); k3 = fl.rhs(P+dt/2*k2); k4 = fl.rhs(P+dt*k3)
    P = P+dt/6*(k1+2*k2+2*k3+k4)
r, th = 1.0, 1.5
A = np.exp(-r*j**th)
size = np.prod(A[None, :]**fl.d, axis=1)
a0 = np.abs(P0[:, 0, 0])*size; a1 = np.abs(P[:, 0, 0])*size
for n in range(3, N+1):
    sel = (fl.d[:, n-1] == 1) & (fl.d[:, n:].sum(1) == 0)
    f = fl.fast & sel
    print(f"n={n}: forcing/(n^2 I_n) before: {a0[sel].sum()/(n*n*A[n-1]**2):.3e}   after: {a1[sel].sum()/(n*n*A[n-1]**2):.3e}   (fast part after: {a1[f].sum()/(n*n*A[n-1]**2):.3e}; slow monomials among them: {(sel & ~fl.fast & (a0 > 0)).sum()})")
print("e^{|e|/4}|P_g(1)| / max|P(0)| for |g|=4, 6:", [float((np.exp(np.abs(fl.e)/4)*np.abs(P[:, 0, 0]))[fl.deg == d].max()/np.abs(P0).max()) for d in (4, 6)])
print("the same with e^{|e|/2}:", [float((np.exp(np.abs(fl.e)/2)*np.abs(P[:, 0, 0]))[fl.deg == d].max()/np.abs(P0).max()) for d in (4, 6)])

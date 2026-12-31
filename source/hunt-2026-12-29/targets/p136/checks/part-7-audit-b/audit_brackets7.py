#!/usr/bin/env python3
"""Numerical test (mpmath) of the signs and factors in (B2), (B4), (40.4), (40.5): zeta_n(u) is computed from the
eigenfunctions of L_u with the normalisation of [GK], derivatives by central differences.  Not a proof."""
import random, time
from mpmath import mp, mpf, mpc, matrix, eighe, nstr
mp.dps = 40
M, NZ, KF = 44, 5, 16             # matrix size, number of zeta_n used, number of Fourier modes in gradients

def Lmat(a):
    A = matrix(M, M)
    for j in range(M):
        A[j, j] = mpc(j)
        for k, x in a.items():
            if j-k >= 0: A[j, j-k] = -x
            if j+k < M: A[j, j+k] = -mp.conj(x)
    return A

def zeta(a):
    """a: dict k>=1 -> hat u_k"""
    E, Q = eighe(Lmat(a))
    idx = sorted(range(M), key=lambda i: mp.re(E[i]))
    lam = [mp.re(E[i]) for i in idx]
    f = [[Q[k, i] for k in range(M)] for i in idx[:NZ+2]]
    ph = mp.conj(f[0][0])/abs(f[0][0]); f[0] = [ph*x for x in f[0]]          # <1|f_0> > 0
    for n in range(NZ+1):                                                     # <f_{n+1}|S f_n> > 0
        s = mp.fsum(f[n+1][k]*mp.conj(f[n][k-1]) for k in range(1, M))
        ph = mp.conj(s)/abs(s); f[n+1] = [ph*x for x in f[n+1]]
    top = M-12
    gam = [mpf(0)]+[lam[n]-lam[n-1]-1 for n in range(1, top)]
    z = [None]
    for n in range(1, NZ+1):
        kap = 1/(lam[n]-lam[0])
        for p in range(1, top):
            if p != n: kap *= 1-gam[p]/(lam[p]-lam[n])
        z.append(mp.conj(f[n][0])/mp.sqrt(kap))
    return z, gam, lam

random.seed(3)
a = {1: mpc('0.31', '-0.22'), 2: mpc('-0.17', '0.25'), 3: mpc('0.05', '0.11')}
t0 = time.time()
z, gam, lam = zeta(a)
print("|zeta_n|^2 - gamma_n:", nstr(max(abs(abs(z[n])**2-gam[n]) for n in range(1, NZ+1)), 3), "  gamma:", [nstr(gam[n], 5) for n in range(1, NZ+1)])
tau = mpf('0.7')
zt = zeta({k: x*mp.expj(k*tau) for k, x in a.items()})[0]
print("translation (B4):", nstr(max(abs(zt[n]-mp.expj(n*tau)*z[n]) for n in range(1, NZ+1)), 3))

h = mpf(10)**(-11)
def shift(a, v, h):
    b = dict(a)
    for k, x in v.items(): b[k] = b.get(k, mpc(0)) + h*x
    return b
def dzeta(v):
    zp, zm = zeta(shift(a, v, h))[0], zeta(shift(a, v, -h))[0]
    return [None]+[(zp[n]-zm[n])/(2*h) for n in range(1, NZ+1)]

# Wirtinger derivatives with respect to a_k = hat u_k and conj a_k = hat u_{-k}
Dx = {k: dzeta({k: mpc(1)}) for k in range(1, KF+1)}
Dy = {k: dzeta({k: mpc(0, 1)}) for k in range(1, KF+1)}
def wa(f_x, f_y): return (f_x - 1j*f_y)/2
def wb(f_x, f_y): return (f_x + 1j*f_y)/2
za = {k: [None]+[wa(Dx[k][n], Dy[k][n]) for n in range(1, NZ+1)] for k in Dx}     # d zeta_n / d a_k
zb = {k: [None]+[wb(Dx[k][n], Dy[k][n]) for n in range(1, NZ+1)] for k in Dx}     # d zeta_n / d conj a_k
print("size of the last gradient coefficients (k=%d):" % KF, nstr(max(abs(za[KF][n])+abs(zb[KF][n]) for n in range(1, NZ+1)), 3))
def br(Fa, Fb, Ga, Gb):
    """{F,G} = mean of (d_x grad F) grad G;  (grad F)^_k = dF/d hat u_{-k}"""
    return 1j*mp.fsum(k*(Fb[k]*Ga[k]-Fa[k]*Gb[k]) for k in range(1, KF+1))
e1 = e2 = mpf(0)
for n in range(1, NZ+1):
    for m in range(1, NZ+1):
        fa, fb = {k: za[k][n] for k in za}, {k: zb[k][n] for k in zb}
        ga, gb = {k: za[k][m] for k in za}, {k: zb[k][m] for k in zb}
        gca, gcb = {k: mp.conj(gb[k]) for k in gb}, {k: mp.conj(ga[k]) for k in ga}      # for conj zeta_m
        e1 = max(e1, abs(br(fa, fb, ga, gb)))
        e2 = max(e2, abs(br(fa, fb, gca, gcb) - (-1j if n == m else 0)))
print("{zeta_n,zeta_m}=0:", nstr(e1, 3), "  {zeta_n,conj zeta_m}=-i delta:", nstr(e2, 3))

# vector field of |u|^2/2 is u_x;   BO vector field: v^_k = i k (|k| u_k - (u^2)^_k)
om = lambda n: n*n - 2*mp.fsum(min(k, n)*gam[k] for k in range(1, M-12))
full = dict(a); full.update({-k: mp.conj(x) for k, x in a.items()})
sq = {}
for i, x in full.items():
    for j, y in full.items(): sq[i+j] = sq.get(i+j, mpc(0)) + x*y
v1 = {k: 1j*k*x for k, x in a.items()}
v2 = {k: 1j*k*(k*a.get(k, mpc(0))-sq.get(k, mpc(0))) for k in range(1, 7)}
d1, d2 = dzeta(v1), dzeta(v2)
print("H=|u|^2/2:  d zeta_n[u_x] - i n zeta_n:", nstr(max(abs(d1[n]-1j*n*z[n]) for n in range(1, NZ+1)), 3))
print("H=H_BO:     d zeta_n[X_BO] - i omega_n zeta_n:", nstr(max(abs(d2[n]-1j*om(n)*z[n]) for n in range(1, NZ+1)), 3))

# (40.4) for a polynomial P (not invariant), gradient of F=P(Phi(u)) by differences of the scalar F
c1, c2 = mpc('0.7', '0.4'), mpc('-0.3', '1.1')
def P(z): return mp.re(c1*z[1]**2*mp.conj(z[2])) + mp.re(c2*z[1]*z[3]*mp.conj(z[4])) + abs(z[2])**2*abs(z[1])**2
def dPbar(z):
    """dP/d conj zeta_n"""
    return [None, c1.conjugate()*mp.conj(z[1])*z[2] + c2.conjugate()*mp.conj(z[3])*z[4]/2 + abs(z[2])**2*z[1],
            c1*z[1]**2/2 + abs(z[1])**2*z[2], c2.conjugate()*mp.conj(z[1])*z[4]/2, c2*z[1]*z[3]/2, mpc(0)]
def scalD(v): return (P(zeta(shift(a, v, h))[0]) - P(zeta(shift(a, v, -h))[0]))/(2*h)
grad = {k: wb(scalD({k: mpc(1)}), scalD({k: mpc(0, 1)})) for k in range(1, KF+1)}
v = {k: 1j*k*grad[k] for k in grad}
dz, dp = dzeta(v), dPbar(z)
print("(40.4): d zeta_n[d_x grad F] - i dP/d conj zeta_n:", nstr(max(abs(dz[n]-1j*dp[n]) for n in range(1, NZ+1)), 3),
      "  (size of the right side:", nstr(max(abs(x) for x in dp[1:]), 3) + ")")
print("seconds:", round(time.time()-t0, 1))

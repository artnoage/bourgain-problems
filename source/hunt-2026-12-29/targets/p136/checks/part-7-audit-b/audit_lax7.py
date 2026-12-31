#!/usr/bin/env python3
"""Numerical tests (mpmath, 50 digits) of (39.3), (B3), (B4), product formula, (40.17), E_4, for trigonometric polynomials.
L_u on span(e^{ikx}, 0<=k<M):  L_jk = j delta_jk - hat u_{j-k}.   Not a proof."""
import sys, random, time
from mpmath import mp, mpf, mpc, matrix, eighe, nstr
mp.dps = 50

def Lmat(a, M):
    """a[k]=hat u_k for k>=1; hat u_{-k}=conj"""
    A = matrix(M, M); d = len(a)
    for j in range(M):
        A[j, j] = mpc(j)
        for k in range(1, d+1):
            if j-k >= 0: A[j, j-k] = -a[k-1]
            if j+k < M: A[j, j+k] = -mp.conj(a[k-1])
    return A

def test(a, M):
    d = len(a); A = Lmat(a, M)
    ev = eighe(A, eigvals_only=True)
    lam = sorted([mp.re(ev[i]) for i in range(M)])
    N = M - 25 - 25*(d-1)          # the upper eigenvalues feel the truncation
    gam = [mpf(0)] + [lam[n]-lam[n-1]-1 for n in range(1, N+1)]
    S = [mpf(0)]*(N+3)
    for n in range(N, 0, -1): S[n] = S[n+1] + gam[n]
    e393 = max(abs(lam[n]-(n-S[n+1])) for n in range(N))
    # E_k = (L^k)_{00}: exact for trigonometric polynomials if M > 4d
    v = [mpc(1)] + [mpc(0)]*(M-1); E = []
    for k in range(5):
        E.append(mp.re(v[0]))
        v = [mp.fsum(A[i, j]*v[j] for j in range(max(0, i-d), min(M, i+d+1))) for i in range(M)]
    norm2 = 2*mp.fsum(abs(x)**2 for x in a)
    # H_BO from the integral: 1/2 sum |k||u_k|^2 - 1/3 mean(u^3)
    full = {k+1: a[k] for k in range(d)}; full.update({-(k+1): mp.conj(a[k]) for k in range(d)})
    cub = mp.fsum(full[i]*full[j]*full[-i-j] for i in full for j in full if -i-j in full)
    HBO = mp.fsum((k+1)*abs(a[k])**2 for k in range(d)) - mp.re(cub)/3
    ux2 = 2*mp.fsum((k+1)**2*abs(a[k])**2 for k in range(d))
    r = range(1, N+1)
    f2 = 2*mp.fsum(n*gam[n] for n in r)
    f3 = mp.fsum(n*n*gam[n] for n in r) - mp.fsum(S[n]**2 for n in r)
    f4 = mp.fsum(n**3*gam[n] for n in r) - 3*mp.fsum((n-mpf(1)/2)*S[n]**2 for n in r) + mp.fsum(S[n]**3 for n in r)
    # product formula at two values of 1/lambda=eta
    prod_err = mpf(0)
    for eta in (mpf(1)/50, mpf(1)/9):
        B = matrix(M, M)
        for i in range(M):
            for j in range(M): B[i, j] = eta*A[i, j] + (1 if i == j else 0)
        e = matrix(M, 1); e[0] = 1
        x = mp.lu_solve(B, e)[0]
        p = 1/(1+eta*lam[0])
        for n in r: p *= 1 - eta*gam[n]/(1+eta*lam[n])
        prod_err = max(prod_err, abs(x-p))
    print(f"  d={d} M={M} |u|^2={nstr(norm2,6)} lambda_0={nstr(lam[0],6)} min gamma={nstr(min(gam[1:]),3)}")
    print("   (39.3):", nstr(e393, 3), " (B4):", nstr(abs(f2-norm2), 3), " E_2-|u|^2/2:", nstr(abs(E[2]-norm2/2), 3),
          " (B3):", nstr(abs(f3-HBO), 3), " E_3-H_BO:", nstr(abs(E[3]-HBO), 3))
    print("   (40.17):", nstr(abs(E[4]-E[2]**2/2-f4), 3), "  E_4 =", nstr(E[4], 12), "  |u_x|^2/2 =", nstr(ux2/2, 12), "  product formula:", nstr(prod_err, 3))
    return max(e393, abs(f2-norm2), abs(f3-HBO), abs(E[4]-E[2]**2/2-f4), prod_err)

random.seed(11)
t0 = time.time(); worst = mpf(0)
for d, amp, M in ((1, 0.8, 80), (2, 0.9, 130), (3, 0.6, 165), (4, 0.4, 200)):
    a = [mpc(mpf(random.randint(-1000, 1000))/1000, mpf(random.randint(-1000, 1000))/1000)*mpf(amp) for _ in range(d)]
    worst = max(worst, test(a, M))
print("largest deviation:", nstr(worst, 3), "  seconds:", round(time.time()-t0, 1))

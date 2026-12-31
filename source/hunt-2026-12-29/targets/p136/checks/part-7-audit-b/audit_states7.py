#!/usr/bin/env python3
"""Direct test of 40.5 on real functions u: for the states gamma = kappa (J^0+Delta(P)) at P=mu_0 v_0 and P=mu_N v_N
(true J^0, m=1,2) the finite gap potential u=Phi^{-1}(zeta) is computed with the inverse formula of [GK], Sect. 4, then
|u|^2, H_BO, E_4 = |L_u Pi u|^2 and the eigenvalues of L_u are computed from the Fourier coefficients of u only.
Double precision; not a proof."""
import numpy as np
from numpy.linalg import eigvalsh
PLUS, MINUS = (0,4,7,11), (1,2,9,10)
def q(t, N):
    v = np.zeros(N+1)
    for a in PLUS: v[t+a] += 1
    for b in MINUS: v[t+b] -= 1
    return v
def state(m, rho, P, kappa):
    cs = [2*j for j in range(m+2)]; N = 24*cs[-1]+24
    rj = [max(2.0**-j, rho) for j in range(m+2)]
    J = np.zeros(N+1); v = np.zeros(N+1)
    for j in range(m+2):
        for t, use, p in ((24*cs[j]+1, j <= m, P[j] if j <= m else 0), (24*cs[j]+13, True, P[m+1+j])):
            if not use: continue
            for a in PLUS+MINUS: J[t+a] = (12 if a in (4,7) else 6)*rj[j]
            v += p*2*q(t, N)
    J[24*cs[m]+4] = rho
    return kappa*(J+v)          # gamma_n, n=0..N (gamma_0=0)

def spectral(gam):
    N = len(gam)-1
    S = np.concatenate([np.cumsum(gam[::-1])[::-1], [0.0]])        # S[n]=sum_{k>=n}
    lam = np.arange(N+1) - S[1:N+2]
    lk = np.zeros(N+1); lmu = np.zeros(N+1)
    n = np.arange(N+1)
    kap = np.zeros(N+1); mu = np.zeros(N+1)
    kap[0] = np.prod(1-gam[1:]/(lam[1:]-lam[0]))
    for k in range(1, N+1):
        p = np.array([i for i in range(1, N+1) if i != k])
        kap[k] = np.prod(1-gam[p]/(lam[p]-lam[k]))/(lam[k]-lam[0])
        mu[k] = (1-gam[k]/(lam[k]-lam[0]))*np.prod((1-gam[p]/(lam[p]-lam[k]))/(1-gam[p]/(lam[p]-lam[k-1]-1)))
    return S, lam, kap, mu

def potential(gam, phase, K):
    """Fourier coefficients hat u_k, 0<=k<=K, of Phi^{-1}(sqrt(gam) e^{i phase})"""
    N = len(gam)-1
    S, lam, kap, mu = spectral(gam)
    z = np.sqrt(gam)*np.exp(1j*phase)
    one = np.sqrt(kap)*z; one[0] = np.sqrt(kap[0])                 # <1|f_n>
    M = np.zeros((N+1, N+1), complex)
    for n in range(N):
        if gam[n+1] == 0: M[n, n+1] = 1
        else: M[n, :] = np.sqrt(mu[n+1]/kap[n+1])*z[n+1]*np.conj(one)/(lam-lam[n]-1)
    x = -lam*one; uh = []
    for k in range(K+1):
        uh.append(np.vdot(one, x)); x = M@x
    return np.array(uh), lam

def functionals(uh):
    K = len(uh)-1; k = np.arange(K+1); a = uh.copy(); a[0] = 0
    full = np.concatenate([np.conj(a[:0:-1]), a])                  # -K..K
    norm2 = 2*np.sum(abs(a)**2)
    v = a.copy()                                                   # Pi u, 0..K
    conv = np.convolve(full, v)                                    # indices -K..2K
    Tu = conv[K:3*K+1]                                             # 0..2K
    Lv = np.zeros(2*K+1, complex); Lv[:K+1] = k*v; Lv -= Tu
    E3 = np.vdot(v, Lv[:K+1]).real; E4 = np.sum(abs(Lv)**2)
    return norm2, E3, E4, np.sum(k**2*abs(a)**2)

def f4(gam):
    n = np.arange(len(gam)); S = np.cumsum(gam[::-1])[::-1]; E2 = np.sum(n*gam)
    return 0.5*E2**2 + np.sum(n**3*gam) - 3*np.sum((n[1:]-0.5)*S[1:]**2) + np.sum(S[1:]**3)

rng = np.random.default_rng(1)
for m, rho, kappa, K in ((1, 0.25, 0.002, 1500), (1, 0.25, 0.01, 3000), (2, 0.1, 0.003, 3000)):
    v0 = np.array([2.0**-j for j in range(m+1)] + [0]*(m+2)); vN = np.array([2.0**-j for j in range(m+1)] + [.5, .5] + [0]*m)
    out = []
    for v in (v0, vN):
        P = v/np.linalg.norm(v); g = state(m, rho, P, kappa); N = len(g)-1
        uh, lam = potential(g, rng.uniform(0, 2*np.pi, N+1), K)
        n2, E3, E4, ux2 = functionals(uh)
        n = np.arange(N+1); S = np.cumsum(g[::-1])[::-1]
        L = np.diag(np.arange(K+1).astype(complex))
        # eigenvalues of L_u from u (moderate size)
        Ks = min(K, 1500); a = uh[:Ks+1].copy(); a[0] = 0
        from scipy.linalg import toeplitz
        L = np.diag(np.arange(Ks+1).astype(complex)) - toeplitz(a, np.conj(a))
        ev = eigvalsh(L)[:N+1]
        out.append((E4, f4(g), ev))
        print(f"m={m} kappa={kappa}: S_1={S[1]:.4f} |u_K|={abs(uh[-1]):.1e} |u_0|={abs(uh[0]):.1e} rel.err |u|^2: {abs(n2-2*np.sum(n*g))/n2:.1e}"
              f"  E_3: {abs(E3-(np.sum(n**2*g)-np.sum(S[1:]**2)))/abs(E3):.1e}  E_4: {abs(E4-f4(g))/E4:.1e}  max|lambda_n - ev_n|: {np.max(abs(ev-lam)):.1e}")
    dl = (out[1][2]-out[0][2])[:24]/kappa
    print("   eigenvalues of L_u from u: (lambda_n(T)-lambda_n(0))/kappa for n<24, nonzero ones:", {n: round(float(x), 4) for n, x in enumerate(dl) if abs(x) > 1e-6})
    print(f"   change of E_4 from u directly: {out[1][0]-out[0][0]:.8e}   from (40.17): {out[1][1]-out[0][1]:.8e}   divided by kappa^2: {(out[1][0]-out[0][0])/kappa**2:.4f}")

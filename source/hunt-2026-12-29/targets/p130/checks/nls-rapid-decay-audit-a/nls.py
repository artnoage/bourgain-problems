"""Dirichlet eigenvalues, eigenfunctions, derivatives, and the coefficients P_gamma of the NLS
   P = mu int g(|u|^2) dx, in a sine basis of size M."""
import numpy as np, itertools, math

def W_cos(M, k):
    """matrix of  -2 cos(kx)  in the basis sqrt(2/pi) sin(ax):  1_{a+b=k} - 1_{|a-b|=k}   ((2.1) of [B])"""
    a = np.arange(1, M+1)
    S = a[:, None]+a[None, :]; Df = np.abs(a[:, None]-a[None, :])
    return (S == k).astype(float) - (Df == k).astype(float)

def eig(M, W):
    a = np.arange(1, M+1)
    lam, U = np.linalg.eigh(np.diag(a.astype(float)**2) + W)
    # sign psi_j'(0) > 0 :  psi_j'(0) = sqrt(2/pi) sum_a a U_aj
    s = np.sign((a[:, None]*U).sum(0)); s[s == 0] = 1
    return lam, U*s

def data(M, N, W1, dWs, v):
    """lam (N), dlam (N,np), U (M,N), dU (M,N,np)"""
    W = W1.copy()
    for vi, dW in zip(v, dWs): W = W + vi*dW
    lam, U = eig(M, W)
    npar = len(dWs)
    dlam = np.zeros((N, npar)); dU = np.zeros((M, N, npar))
    gap = lam[None, :] - lam[:, None]      # lam_j - lam_b  [b,j]
    np.fill_diagonal(gap, np.inf)
    for i, dW in enumerate(dWs):
        X = U.T @ dW @ U                   # [b,j]
        dlam[:, i] = np.diag(X)[:N]
        dU[:, :, i] = (U @ (X/gap))[:, :N]
    return lam[:N], dlam, U[:, :N], dU

def P_coeffs(fl, M, N, U, dU, gp, mu, npts=None):
    """coefficients of mu*int sum_p gp[p] |u|^{2p} for the monomials in fl.G; U [M,N], dU [M,N,np].
       returns (n_mon, 1+np)"""
    pmax = max(gp)
    n = npts or (2*pmax*M + 8)             # trapezoidal rule is exact for trigonometric polynomials of degree < 2n
    x = np.pi*np.arange(0, n+1)/n
    wq = np.full(n+1, np.pi/n); wq[0] *= .5; wq[-1] *= .5
    a = np.arange(1, M+1)
    S = np.sqrt(2/np.pi)*np.sin(np.outer(x, a))
    psi = S @ U                            # (nx,N)
    dpsi = np.einsum('xa,ajp->xjp', S, dU)
    npar = dU.shape[2]
    out = np.zeros((len(fl.G), 1+npar))
    for g, G in enumerate(fl.G):
        al, be = G[:N], G[N:]
        p = al.sum()
        if p != be.sum() or p not in gp: continue
        mult = math.factorial(p)**2/np.prod([math.factorial(int(z)) for z in G])
        d = al+be
        pr = np.prod(psi**d[None, :], axis=1)
        out[g, 0] = mu*gp[p]*mult*(wq @ pr)
        for i in range(npar):
            s = 0.0
            for j in range(N):
                if d[j] == 0: continue
                dd = d.copy(); dd[j] -= 1
                s = s + d[j]*np.prod(psi**dd[None, :], axis=1)*dpsi[:, j, i]
            out[g, 1+i] = mu*gp[p]*mult*(wq @ s)
    return out

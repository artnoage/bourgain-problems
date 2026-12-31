"""Theorem 19(i),(iii), Theorem 20 for moderate lambda (NOT a proof): f = u lam delta_0, u = 2.5 and 2.2, w near 1/2.
For energies of the spectrum (eigenvalues of the strip operator |n-m| <= 4, 0 <= n < L) the Lyapunov exponent of the
exact cocycle A_s is compared with max(0, log|mu(s)|), and the width of the eigenvector is printed."""
import sys, warnings
warnings.filterwarnings('ignore')
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal
from cocycle import *
from theorem19 import blocks, count_below
def run(lam, u, w, L=1000, J=4, t=0.1234, targets=()):
    md = Model(lam, u, w)
    r = 2*u/np.sin(np.pi*w)**2
    A, B, b = blocks(lam, u, w, t, L, J)
    H = (sp.block_diag([A[i] for i in range(L)], format='csr') + (lambda o: o + o.T)(sp.kron(sp.diags([np.ones(L-1)], [-1]), sp.csr_matrix(B)))).tocsc()
    n = np.arange(-1, L + 1)
    wn = v(t + (n + 1)*w) - v(t + n*w)
    q = 2*u/(u*u - wn*wn)                       # 1/|p|
    lim, lv = eigh_tridiagonal(q[1:] + q[:-1], -q[1:-1])
    edge = (lv[:25]**2).sum(axis=0) + (lv[-25:]**2).sum(axis=0) > 0.3     # boundary states of the truncated strip
    n0 = count_below(lam*u, A, B)
    print('lam=%g u=%g w=%.8f kappa=%.4f lam*r_w=%.4f; limit operator on [0,L]: largest |mu| = %.4f; boundary states: %d' % (lam, u, w, u*u/np.sin(np.pi*w)**2, r, lim[~edge][-1]/r, edge.sum()))
    lim = lim[~edge]
    nr = [count_below(lam*u + x*r/lam, A, B) - n0 for x in (0.95, 1.05)]
    ntot = count_below(lam*u + (u-2)*lam/2, A, B) - n0
    nneg = n0 - count_below(lam*u - (u-2)*lam/2, A, B)
    print('  number of eigenvalues in the window below f(0): %d; in (0,0.95)r_w: %d; in (0.95,1.05)r_w: %d; beyond 1.05 r_w: %d (L = %d)' % (nneg, nr[0], nr[1]-nr[0], ntot-nr[1], L))
    print('  |mu(s)|    Lyapunov exact   max(0,log|mu|)   width (n)   weight on the line   2(rho(0)-rho(s))   count/L')
    _, X0, u0, w0 = md.cocycle(0.0); rho0, _ = rot_lyap2(X0, u0, w0, 0.0, w)
    for x in targets:
        s0 = lim[np.argmin(abs(lim/r - x))]
        e, vec = eigsh(H, k=1, sigma=lam*u + s0/lam)
        s = lam*(e[0] - lam*u)
        W = (vec[:, 0]**2).reshape(L, b); w2 = W.sum(axis=1)
        cen = (np.arange(L)*w2).sum(); wid = np.sqrt(((np.arange(L) - cen)**2*w2).sum())
        _, Xc, uc, wc = md.cocycle(s)
        rho, ly = rot_lyap2(Xc, uc, wc, s, w)
        cnt = (count_below(lam*u + s/lam, A, B) - n0)/L
        print('  %7.4f    %9.5f        %9.5f       %7.1f     %.4f              %.5f            %.5f' % (s/r, ly, max(0, np.log(s/r)), wid, W[:, J].sum(), 2*(rho0-rho), cnt))
        sys.stdout.flush()
near = 0.5 - 1/(10*np.pi) + 1e-4*np.sqrt(2)
run(50.0, 2.5, near, targets=(0.1, 0.3, 0.6, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.6))
run(50.0, 2.2, near, targets=(0.1, 0.3, 0.6, 0.8, 0.9, 1.1, 1.3, 1.6, 2.0, 2.5, 3.0, 4.0))
run(200.0, 2.5, near, targets=(0.3, 0.6, 0.9, 1.1, 1.2, 1.3, 1.4))

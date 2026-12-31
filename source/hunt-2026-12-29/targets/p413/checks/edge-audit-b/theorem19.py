"""Numerical test of Theorem 19 for moderate lambda (NOT a proof).

(A) rational frequency: eigenvalues of the Bloch operator H_zeta near f(0) against tr A_s^{(q)} = 2 cos 2 pi zeta.
(B) irrational frequency: eigenvalues of H' on the strip |n-m| <= JM, 0 <= n < L, near f(0);
    counting function / L against 2*(rho(0)-rho(s)) of the exact cocycle; Lyapunov exponent of the exact
    cocycle; localization of the eigenvectors (participation number, width).
"""
import sys
import warnings
warnings.filterwarnings('ignore')
import numpy as np
from scipy.linalg import eig_banded, eigvals_banded
from scipy.optimize import brentq
from cocycle import *


def bloch_eigs(lam, u, q, wprime, w, t, zeta, J=7):
    idx = {}
    for n in range(q):
        for j in range(-J, J + 1):
            idx[(n, j)] = len(idx)
    D = len(idx)
    H = np.zeros((D, D), complex)
    for (n, j), a in idx.items():
        x = t + n * wprime
        H[a, a] = lam * (u if j == 0 else v(x) - v(x - j * w))
        for (dn, dj, c) in ((1, 1, 1.), (-1, -1, 1.), (0, -1, -1.), (0, 1, -1.)):
            n2, j2 = n + dn, j + dj
            if abs(j2) > J:
                continue
            ph = 1.0
            if n2 == q:
                n2, ph = 0, np.exp(2j * np.pi * zeta)
            elif n2 == -1:
                n2, ph = q - 1, np.exp(-2j * np.pi * zeta)
            H[a, idx[(n2, j2)]] += c * ph
    assert np.allclose(H, H.conj().T)
    ev = np.linalg.eigvalsh(H)
    return lam * (ev - lam * u)


def partA():
    print('(A) rational frequency p/q = 8/13, t = 0.1234')
    p, q = 8, 13
    for (lam, u) in ((50.0, 3.0), (50.0, 2.5), (20.0, 3.0)):
        md = Model(lam, u, p / q)
        for zeta in (0.13, 0.37):
            g0 = u - 2
            s_all = bloch_eigs(lam, u, q, p / q, p / q, 0.1234, zeta)
            sel = s_all[np.abs(s_all) <= g0 * lam ** 2 / 2]
            worst = 0.0
            for s in sel:
                A, X, _, _ = md.cocycle(s)
                M = np.eye(2)
                Am = eval_fourier(A, (0.1234 + np.arange(q) * p / q) % 1.0)
                for i in range(q):
                    M = Am[i] @ M
                D = np.trace(M)
                worst = max(worst, abs(D - 2 * np.cos(2 * np.pi * zeta)))
            print('  lam=%g u=%g zeta=%.2f: %d eigenvalues near f(0) (q=%d), max |tr A^{(q)} - 2cos(2 pi zeta)| = %.2e'
                  % (lam, u, zeta, len(sel), q, worst))


def strip(lam, u, w, t, L, J):
    """banded matrix; ordering: (n, j) -> n*(2J+1)+(j+J), sites (n, m=n-j)"""
    b = 2 * J + 1
    N = L * b
    bw = b + 1
    ab = np.zeros((bw + 1, N))
    n = np.repeat(np.arange(L), b)
    j = np.tile(np.arange(-J, J + 1), L)
    x = t + n * w
    ab[0] = lam * np.where(j == 0, u, v(x) - v(x - j * w))
    # -A(n,m-1): (n,j+1), offset 1
    k = np.arange(N)
    ok = (j < J)
    ab[1, k[ok]] = -1.0
    # +A(n+1,m): (n+1,j+1), offset b+1
    ok = (j < J) & (n < L - 1)
    ab[bw, k[ok]] = 1.0
    return ab, b


def blocks(lam, u, w, t, L, J):
    b = 2 * J + 1
    n = np.arange(L)
    j = np.arange(-J, J + 1)
    x = t + n * w
    D = lam * np.where(j[None, :] == 0, u, v(x)[:, None] - v(x[:, None] - j[None, :] * w))
    A = np.zeros((L, b, b))
    A[:, np.arange(b), np.arange(b)] = D
    for i in range(b - 1):
        A[:, i, i + 1] = A[:, i + 1, i] = -1.0
    # hop[(n,j) -> (n+1,j+1)] = +1:   B[j+1, j] couples block n (column) to block n+1 (row)
    B = np.zeros((b, b))
    for i in range(b - 1):
        B[i + 1, i] = 1.0
    return A, B, b


def count_below(E, A, B):
    """number of eigenvalues < E of the block tridiagonal matrix (inertia of the block LDL^T)"""
    b = A.shape[1]
    S = A[0] - E * np.eye(b)
    neg = 0
    for n in range(A.shape[0]):
        if n:
            S = A[n] - E * np.eye(b) - B @ np.linalg.solve(S, B.T)
            S = 0.5 * (S + S.T)
        neg += int((np.linalg.eigvalsh(S) < 0).sum())
    return neg


def partB(lam, u, w, L=1500, J=4, t=0.1234, xs=None, label=''):
    import scipy.sparse as sp
    from scipy.sparse.linalg import eigsh
    md = Model(lam, u, w)
    r = 2 * u / np.sin(np.pi * w) ** 2
    kap = u * u / np.sin(np.pi * w) ** 2
    print('(B) %s lam=%g u=%g w=%.8f  sin^2=%.5f  kappa=u^2/sin^2=%.4f  lam*r_w=%.4f' % (label, lam, u, w, np.sin(np.pi * w) ** 2, kap, r))
    A, B, b = blocks(lam, u, w, t, L, J)
    g0 = u - 2
    nlo = count_below(lam * u - g0 * lam / 2, A, B)
    n0 = count_below(lam * u, A, B)
    nhi = count_below(lam * u + g0 * lam / 2, A, B)
    print('    strip |n-m|<=%d, L=%d: number of eigenvalues in [f(0)-g0 lam/2, f(0)): %d, in [f(0), f(0)+g0 lam/2): %d' % (J, L, n0 - nlo, nhi - n0))
    # largest eigenvalue below f(0)+g0*lam/2 by bisection
    lo, hi = 0.0, g0 * lam ** 2 / 2
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        if nhi - count_below(lam * u + mid / lam, A, B) >= 1:
            lo = mid
        else:
            hi = mid
    print('    largest s/(lam r_w) in this range: %.5f' % (lo / r))
    # the same number from K_x (limit operator)
    n = np.arange(3000)
    wn = v(t + (n + 1) * w) - v(t + n * w)
    pp = (u * u - wn * wn) / (2 * u)
    from scipy.linalg import eigh_tridiagonal
    q = 1 / np.sqrt(pp)
    sp_ = eigh_tridiagonal(2 * q * q, -q[1:] * q[:-1], eigvals_only=True, select='i', select_range=(2999, 2999))[0]
    print('    |mu(s_+)| from K_x: %.5f' % (sp_ / r))
    _, X0, u0, w0 = md.cocycle(0.0)
    rho0, _ = rot_lyap2(X0, u0, w0, 0.0, w)
    print('    rho(0) = %.6f' % rho0)
    H = sp.lil_matrix((L * b, L * b))
    data = sp.block_diag([A[i] for i in range(L)], format='csr')
    off = sp.kron(sp.diags([np.ones(L - 1)], [-1]), sp.csr_matrix(B))
    H = (data + off + off.T).tocsc()
    print('    s/(lam r_w)   2(rho(0)-rho(s))   #ev in [0,s)/L    Lyapunov(exact)  max(0,log|mu|)   3 nearest ev: distance*lam/(lam r_w); width in n; weight on line')
    for x in xs:
        _, Xc, uc, wc = md.cocycle(x * r)
        rho, ly = rot_lyap2(Xc, uc, wc, x * r, w)
        cnt = (count_below(lam * u + x * r / lam, A, B) - n0) / L
        ev, vec = eigsh(H, k=3, sigma=lam * u + x * r / lam + 1e-9)
        w2 = (vec ** 2).reshape(L, b, -1).sum(axis=1)
        cen = (np.arange(L)[:, None] * w2).sum(axis=0)
        wid = np.sqrt(((np.arange(L)[:, None] - cen) ** 2 * w2).sum(axis=0))
        line = (vec ** 2).reshape(L, b, -1)[:, J, :].sum(axis=0)
        o = np.argsort(abs(ev - lam * u - x * r / lam))
        info = '; '.join('%.3f, %.1f, %.4f' % (lam * (ev[i] - lam * u) / r - x, wid[i], line[i]) for i in o)
        print('      %6.3f        %9.6f          %9.6f        %9.6f       %9.6f     %s' % (x, 2 * (rho0 - rho), cnt, ly, max(0.0, np.log(abs(x))), info))
        sys.stdout.flush()


if __name__ == '__main__':
    partA()
    gold = (np.sqrt(5) - 1) / 2
    near = 0.5 - 1 / (10 * np.pi) + 1e-4 * np.sqrt(2)
    partB(50.0, 3.0, gold, xs=(-0.3, 0.1, 0.3, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.5), label='golden mean')
    partB(50.0, 3.0, near, xs=(-0.3, 0.1, 0.3, 0.5, 0.7, 0.8, 0.9, 1.0, 1.1, 1.5), label='near 1/2')
    partB(50.0, 2.5, near, xs=(-0.3, 0.1, 0.3, 0.5, 0.7, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0), label='near 1/2')
    partB(50.0, 2.2, near, xs=(0.3, 0.7, 0.9, 1.1, 1.3, 1.5, 1.7, 2.0, 2.5, 3.0, 4.0), label='near 1/2')

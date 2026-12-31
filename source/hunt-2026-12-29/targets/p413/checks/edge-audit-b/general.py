"""Theorems 18 and 22 for a potential that is not the cosine and for f(k+1) != f(k-1) (NOT a proof).
v(x) = 0.7 cos 2 pi x + 0.3 cos 6 pi x, so v(x+1/2) = -v(x), |v| <= 1, smallest period 1.
ff(0) = 0, ff(1) = -2.3, ff(-1) = -3.1, ff(j) = -2.8 otherwise (k = 0).  Then (28.1) holds with g0 = 0.3 (|v(x)-v(y)| <= 2).
Lyapunov exponent L(s,delta) of the limit cocycle x -> B_s(x+i delta), against eigenvectors of the full strip operator."""
import sys, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
A1, A3 = 0.7, 0.3
def v(x): return A1*np.cos(2*np.pi*x) + A3*np.cos(6*np.pi*x)
FF = {0: 0.0, 1: -2.3, -1: -3.1}
def ff(j): return FF.get(j, -2.8)
def p(x, w):
    dm = ff(-1) + v(x) - v(x + w); dp = ff(1) + v(x + w) - v(x)
    return dm*dp/(dm + dp)
def lyap(s, w, delta, N=6000, K=64):
    x0 = np.arange(K)/K + 0.0123
    y = np.stack([np.ones(K, complex), 0.3*np.ones(K, complex)])
    tot = np.zeros(K)
    burn = 500
    for n in range(N + burn):
        pp = p(x0 + n*w + 1j*delta, w)
        J, a = y
        a2 = a + pp*J
        J2 = J + s*a2
        r = np.sqrt(abs(J2)**2 + abs(a2)**2)
        if n >= burn: tot += np.log(r)
        y = np.stack([J2/r, a2/r])
    return tot.mean()/N
def strip(lam, w, t, L, Jm):
    b = 2*Jm + 1
    n = np.repeat(np.arange(L), b); j = np.tile(np.arange(-Jm, Jm + 1), L)
    x = t + n*w
    V = lam*(np.array([ff(int(q)) for q in j]) + v(x) - v(x - j*w))
    N = L*b; k = np.arange(N)
    ok = j < Jm
    r1, c1 = k[ok], k[ok] + 1                       # -A(n,m-1): (n,j+1)
    ok2 = (j < Jm) & (n < L - 1)
    r2, c2 = k[ok2], k[ok2] + b + 1                 # +A(n+1,m): (n+1,j+1)
    H = sp.coo_matrix((np.r_[-np.ones(len(r1)), np.ones(len(r2))], (np.r_[r1, r2], np.r_[c1, c2])), shape=(N, N))
    return (H + H.T + sp.diags(V)).tocsc(), b
if __name__ == '__main__':
    w = (np.sqrt(5) - 1)/2
    lam, L, Jm, t = 100.0, 1000, 3, 0.1234
    xs = np.linspace(0, 1, 4001)
    print('range of p:', p(xs, w).min(), p(xs, w).max())
    H, b = strip(lam, w, t, L, Jm)
    # largest s of the limit operator grad^* |p|^{-1} grad
    q = 1/abs(p(t + np.arange(3000)*w, w))
    from scipy.linalg import eigvalsh_tridiagonal
    ev = eigvalsh_tridiagonal(q[1:] + q[:-1], -q[1:-1])
    print('limit operator: spectrum in [%.4f, %.4f]' % (ev[0], ev[-1]))
    print('   s      L(s,0)    L(s,.01)  L(s,.02)  L(s,.03) | nearest eigenvalues of the strip operator: lam*E-s ; width ; weight on the line')
    for s in (0.3, 0.6, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5):
        k = np.argmin(abs(ev - s)); s0 = ev[k]        # a point of the spectrum of the limit operator
        ly = [lyap(s0, w, d) for d in (0.0, 0.01, 0.02, 0.03)]
        e, vec = eigsh(H, k=3, sigma=s0/lam + 1e-10)
        W = (vec**2).reshape(L, b, -1)
        w2 = W.sum(axis=1); cen = (np.arange(L)[:, None]*w2).sum(axis=0)
        wid = np.sqrt(((np.arange(L)[:, None] - cen)**2*w2).sum(axis=0)); line = W[:, Jm, :].sum(axis=0)
        print(' %6.4f  %8.5f  %8.5f  %8.5f  %8.5f | ' % (s0, *ly) + '; '.join('%+.4f, %.1f, %.4f' % (lam*e[i] - s0, wid[i], line[i]) for i in range(3)))
        sys.stdout.flush()

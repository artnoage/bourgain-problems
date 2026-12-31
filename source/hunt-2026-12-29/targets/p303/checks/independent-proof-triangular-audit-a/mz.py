# M(z) = int_T (1-zDC)^{-1} dD by an exact residue in x=d1 and a one-dimensional integral in y=d2.
#   x*Delta = q(x) = A x^2+B x+G ;  x*adj(1-zDC) = P0+P1 x+P2 x^2 ;
#   mean over |x|=1 : N(y) = P0/(2G)+P2/(2A)+N2/sg, N2 = P1-B P0/(2G)-B P2/(2A), sg = A(x_in-x_out)
# (own derivation of the auditor, not in the text under review).
import numpy as np
from coins import *

def adj3(X):
    """adjugate of an array of 3x3 matrices, X[...,3,3]"""
    a = X
    out = np.empty_like(a)
    for i in range(3):
        for j in range(3):
            r_ = [k for k in range(3) if k != j]; c_ = [k for k in range(3) if k != i]
            m = a[..., r_[0], c_[0]]*a[..., r_[1], c_[1]]-a[..., r_[0], c_[1]]*a[..., r_[1], c_[0]]
            out[..., i, j] = (-1)**(i+j)*m
    return out

def Ny(z, C, y):
    """integral over |x|=1 of (1-zDC)^{-1}, for an array y on or near the unit circle; |z|<1."""
    y = np.asarray(y, complex)
    n = y.shape[0]
    xs = np.array([1, np.exp(2j*np.pi/3), np.exp(-2j*np.pi/3)])
    Pv = np.empty((3, n, 3, 3), complex); qv = np.empty((3, n), complex)
    for a, x in enumerate(xs):
        d = np.stack([1/(x*y), np.full(n, x), y], 1)
        X = np.eye(3)[None]-z*d[:, :, None]*C[None]
        Ad = adj3(X)
        Pv[a] = x*Ad; qv[a] = x*np.einsum('nj,nj->n', X[:, 0, :], Ad[:, :, 0])
    F = np.conj(np.array([[x**k for x in xs] for k in range(3)]))/3
    P0, P1, P2 = np.tensordot(F, Pv, axes=(1, 0)); G, B, A = np.tensordot(F, qv, axes=(1, 0))
    sq = np.sqrt(B*B-4*A*G)
    x1 = (-B+sq)/(2*A); x2 = (-B-sq)/(2*A)
    sg = np.where(abs(x1) < abs(x2), sq, -sq)
    e = lambda f: f[:, None, None]
    N2 = P1-e(B/(2*G))*P0-e(B/(2*A))*P2
    return P0/e(2*G)+P2/e(2*A)+N2/e(sg)

_gl = np.polynomial.legendre.leggauss(16)
def M(z, C, tol=1e-12, maxit=60):
    """adaptive Gauss-Legendre in k2"""
    nodes, wts = _gl
    def panel(a, b):
        m = .5*(a+b); h = .5*(b-a)
        t = (m[:, None]+h[:, None]*nodes[None]).ravel()
        v = Ny(z, C, np.exp(1j*t)).reshape(len(a), len(nodes), 3, 3)
        return np.einsum('j,ijkl->ikl', wts, v)*h[:, None, None]/TP
    e = np.linspace(0, TP, 33); a, b = e[:-1], e[1:]
    I = panel(a, b); tot = np.zeros((3, 3), complex)
    for it in range(maxit):
        m = .5*(a+b)
        I1 = panel(a, m); I2 = panel(m, b)
        err = np.max(np.abs(I1+I2-I), axis=(1, 2))
        good = (err < tol) | (b-a < 1e-13)
        tot += (I1+I2)[good].sum(0)
        if good.all(): return tot
        a = np.concatenate([a[~good], m[~good]]); b = np.concatenate([m[~good], b[~good]])
        I = np.concatenate([I1[~good], I2[~good]])
    raise RuntimeError("no convergence")

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for t in range(3):
        C = haar(rng); z = .8*np.exp(1j*rng.uniform(0, TP))
        n = 256
        k = np.arange(n)*TP/n
        K1, K2 = np.meshgrid(k, k, indexing='ij')
        d = np.stack([np.exp(-1j*(K1+K2)), np.exp(1j*K1), np.exp(1j*K2)], -1).reshape(-1, 3)
        X = np.eye(3)[None]-z*d[:, :, None]*C[None]
        T = np.linalg.inv(X).mean(0)
        print("trapezoid vs residue formula:", np.max(np.abs(T-M(z, C))))
        # renewal: A = 1-M^{-1}, |M^{-1}|<=2, M+M^*>=1
        Mz = M(z, C); print("   min eig(M+M^*)-1 = %.3f, |M^-1| = %.3f" % (eigvalsh(Mz+Mz.conj().T).min()-1, np.linalg.norm(inv(Mz), 2)))

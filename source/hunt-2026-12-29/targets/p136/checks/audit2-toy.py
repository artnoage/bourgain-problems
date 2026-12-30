"""Toy model of the form of 4.5 with 4 degrees of freedom:
   x = (Q, X1, X2, q),  p = (pQ, p1, p2, vp),   pairing p.x' = pQ Q' + p1 X1' + p2 X2' + vp q'
   H = (pQ^2+p1^2+p2^2)/2 + 10 vp^2 - W,
   W = mu m_P(vp) (1 + eps0 sum_a A_a(p) cos 2 psi_a) sin^2 q + w(p) sin^2 (k Q),
   psi_a = kap X_a + eta_a Q,  A_a(p) = (1+p_a) (1 + s pQ)^2,  w(p) = w0 (1 + 0.5 p1 - 0.3 pQ)^2,
   m_P = (1-vp^2)(1-9 vp^2)^3.
   All derivatives by sympy; vectorised evaluation."""
import numpy as np
import sympy as sp

pQ, p1, p2, vp, Q, X1, X2, q = Z = sp.symbols('pQ p1 p2 vp Q X1 X2 q', real=True)
mu, eps0, kap, w0, kk, eta1, eta2, s = P = sp.symbols('mu eps0 kap w0 kk eta1 eta2 s', real=True)
mP = (1 - vp ** 2) * (1 - 9 * vp ** 2) ** 3
A1 = (1 + p1) * (1 + s * pQ) ** 2
A2 = (1 + p2) * (1 + s * pQ) ** 2
psi1 = kap * X1 + eta1 * Q
psi2 = kap * X2 + eta2 * Q
W = mu * mP * (1 + eps0 * (A1 * sp.cos(2 * psi1) + A2 * sp.cos(2 * psi2))) * sp.sin(q) ** 2 \
    + w0 * (1 + sp.Rational(1, 2) * p1 - sp.Rational(3, 10) * pQ) ** 2 * sp.sin(kk * Q) ** 2
H = (pQ ** 2 + p1 ** 2 + p2 ** 2) / 2 + 10 * vp ** 2 - W
grad = [sp.diff(H, z) for z in Z]
hess = [[sp.diff(g, z) for z in Z] for g in grad]
_f = sp.lambdify(list(Z) + list(P), [H] + grad, 'numpy', cse=True)
_h = sp.lambdify(list(Z) + list(P), [hess[i][j] for i in range(8) for j in range(i, 8)], 'numpy', cse=True)


def Hgrad(z, par):
    """z: (n,8). returns H (n,), grad (n,8)"""
    out = _f(*[z[:, i] for i in range(8)], *par)
    n = z.shape[0]
    out = [np.broadcast_to(o, (n,)) for o in out]
    return np.array(out[0]), np.stack(out[1:], axis=1)


def Hess(z, par):
    n = z.shape[0]
    out = _h(*[z[:, i] for i in range(8)], *par)
    M = np.zeros((n, 8, 8))
    c = 0
    for i in range(8):
        for j in range(i, 8):
            M[:, i, j] = out[c]
            M[:, j, i] = out[c]
            c += 1
    return M


def params(mu=0.1, eps0=0.2, kap=0.5, w0=0.3, kk=1.0, eta1=0.4, eta2=-0.3, s=0.7):
    return (mu, eps0, kap, w0, kk, eta1, eta2, s)


JJ = np.zeros((8, 8))  # z' = JJ grad H : p' = -H_x, x' = H_p
JJ[:4, 4:] = -np.eye(4)
JJ[4:, :4] = np.eye(4)

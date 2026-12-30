"""Floating-point tests for Sections 5-7 of NOTE-GAP-ODD-DIMENSIONS.md (audit C).
Independent code; the author's scripts were not read.  Protection against misprints only, no proof.
"""
import numpy as np
from numpy.linalg import norm, qr, svd

rng = np.random.default_rng(20261230)


def J(v):
    return v / (v @ v)


def Rm(v):
    v = np.asarray(v, float)
    return np.eye(len(v)) - 2 * np.outer(v, v) / (v @ v)


def rand_O(d, rng=rng):
    q, r = qr(rng.normal(size=(d, d)))
    return q * np.sign(np.diag(r))


def rand_plane(p, d):
    q, _ = qr(rng.normal(size=(d, p)))
    return q


def P(B):
    q, _ = qr(B)
    return q @ q.T


def dist(A, B):
    return norm(P(A) - P(B), 2)


class Moeb:
    """x -> p + lam*O*J(x-q)"""

    def __init__(self, p, q, lam, O):
        self.p, self.q, self.lam, self.O = p, q, lam, O

    def __call__(self, x):
        return self.p + self.lam * self.O @ J(x - self.q)

    def inv(self):
        return Moeb(self.q, self.p, self.lam, self.O.T)

    def der(self, x):
        v = x - self.q
        return self.lam / (v @ v) * self.O @ Rm(v)

    def __mul__(self, h):
        """self after h, by [D3,(1.5)]"""
        e = h.p - self.q
        lam = self.lam * h.lam / (e @ e)
        return Moeb(self(h.p), h.inv()(self.q), lam, self.O @ Rm(e) @ h.O)


def vv(x):
    return np.concatenate([x, [x @ x, 1.0]])


def Dx(x, h):
    return np.concatenate([h, [2 * x @ h, 0.0]])


def Bform(a, b):
    d = len(a) - 2
    return a[d] * b[d + 1] + a[d + 1] * b[d] - 2 * a[:d] @ b[:d]


def Fsp(x, U):
    return np.column_stack([vv(x)] + [Dx(x, U[:, j]) for j in range(U.shape[1])])


def tilde(g, d):
    """matrix of g~ on R^{d+2}: g~ v(x) = |g'(x)|^{-1} v(gx), explicit formula
    (|x-q|^2 p/lam + O(x-q), |x-q|^2|p|^2/lam + 2<p,O(x-q)> + lam, |x-q|^2/lam), linear in (x,|x|^2,1)"""
    G = np.zeros((d + 2, d + 2))
    n = np.concatenate([-2 * g.q, [1.0, g.q @ g.q]])      # |x-q|^2 as a functional of v(x)
    G[:d, :] = np.outer(g.p, n) / g.lam
    G[:d, :d] += g.O
    G[:d, d + 1] -= g.O @ g.q
    G[d, :] = (g.p @ g.p) / g.lam * n
    G[d, :d] += 2 * g.O.T @ g.p
    G[d, d + 1] += -2 * g.p @ g.O @ g.q + g.lam
    G[d + 1, :] = n / g.lam
    return G


def direction(L, x):
    """dir(L,x): kernel of B(v(x),.) on span L, as p-plane of R^d"""
    d = len(x)
    f = np.array([Bform(vv(x), L[:, j]) for j in range(L.shape[1])])
    _, _, Vt = svd(f.reshape(1, -1))
    ker = L @ Vt[1:].T            # basis of kernel in L
    # subtract the multiple of v(x): last coordinate zero
    q, _ = qr(np.column_stack([vv(x), ker]))
    # vectors of the kernel with last coordinate 0
    last = ker[-1, :]
    _, _, Wt = svd(last.reshape(1, -1))
    k0 = ker @ Wt[1:].T
    return k0[:d, :]


def rand_moeb(d, lam):
    p = rng.normal(size=d)
    q = rng.normal(size=d)
    return Moeb(p / norm(p) * 1.3, q / norm(q) * 0.4, lam, rand_O(d))


def test_identities(d, p, trials=200):
    e = dict(comp=0, der=0, Xh=0, dirT=0, dirS=0, phase=0, Riv=0, chain=0, til=0)
    for _ in range(trials):
        a, b = rand_moeb(d, .3), rand_moeb(d, .2)
        x = rng.normal(size=d)
        ab = a * b
        e['comp'] = max(e['comp'], norm(ab(x) - a(b(x))))
        e['der'] = max(e['der'], norm(ab.der(x) - a.der(b(x)) @ b.der(x), 2) / norm(ab.der(x), 2))
        # X_h identity: O_{ab} R_{q_b - p_c} = X_h/|X_h| , X_h = O_a R_{p_b-q_a} O_b R_{q_b-p_c}
        pc = rng.normal(size=d)
        lhs = ab.O @ Rm(b.q - pc)
        rhs = a.O @ Rm(b.p - a.q) @ b.O @ Rm(b.q - pc)
        e['Xh'] = max(e['Xh'], norm(lhs - rhs, 2))
        # directions
        U = rand_plane(p, d)
        y = rng.normal(size=d)
        L = np.column_stack([Fsp(y, U), vv(x)])
        e['dirS'] = max(e['dirS'], dist(direction(L, y), U), dist(direction(L, x), Rm(x - y) @ U))
        gt = tilde(a, d)
        e['til'] = max(e['til'], norm(gt @ vv(y) - vv(a(y)) / norm(a.der(y), 2)) / norm(gt @ vv(y)))
        e['dirT'] = max(e['dirT'], dist(direction(gt @ L, a(x)), a.O @ Rm(x - a.q) @ direction(L, x)))
        # (1.6)(iv)
        w = rng.normal(size=d)
        e['Riv'] = max(e['Riv'], norm(Rm(w - y) @ Rm(w - x) - Rm(y - x) @ Rm(J(w - x) - J(y - x)), 2))
        # chain rule: product of O_e R_{x^{i+1}-q_e} = O_g R_{x-q_g}
        c = rand_moeb(d, .25)
        g = a * (b * c)
        x2 = c(x)
        x1 = b(x2)
        pr = a.O @ Rm(x1 - a.q) @ b.O @ Rm(x2 - b.q) @ c.O @ Rm(x - c.q)
        e['chain'] = max(e['chain'], norm(pr - g.O @ Rm(x - g.q), 2))
        # exact formula |y'-m(x)|^2 = |y'-p|^2 (1 - 2 lam E + lam^2 |J(y'-p)|^2|J(x-q)|^2)
        yp = rng.normal(size=d)
        E = J(yp - a.p) @ a.O @ J(x - a.q)
        l2 = norm(yp - a.p) ** 2 * (1 - 2 * a.lam * E + a.lam ** 2 / (norm(yp - a.p) ** 2 * norm(x - a.q) ** 2))
        e['phase'] = max(e['phase'], abs(norm(yp - a(x)) ** 2 - l2) / l2)
    return e


def lemma17(d, p, k, eps, trials=60):
    """largest constants in (6.8): block pp error/eps^2, off-diagonal blocks/eps; also distance Ohat(polar) - Cartan"""
    m1 = m2 = m3 = m4 = 0
    for _ in range(trials):
        V = [rand_O(d) for _ in range(k + 1)]     # first p columns span V_h
        Xs, Xh = [], []
        for h in range(1, k + 1):
            t = np.exp(rng.uniform(-.5, .5))
            H = np.zeros((d, d))
            H[:p, :p] = rand_O(p)
            H[p:, p:] = rand_O(d - p)
            B = rng.normal(size=(d - p, p))
            B *= np.arcsin(eps) / norm(B, 2)
            Z = np.zeros((d, d))
            Z[p:, :p] = B
            Z[:p, p:] = -B.T
            lamb, W = np.linalg.eig(Z)
            ez = np.real(W @ np.diag(np.exp(lamb)) @ np.linalg.inv(W))
            X = t * V[h - 1] @ ez @ H @ V[h].T
            assert abs(dist(X @ V[h][:, :p], V[h - 1][:, :p]) - eps) < 1e-6
            # Ohat by polar decomposition as in the text
            M = V[h - 1][:, :p].T @ (X / t) @ V[h][:, :p]
            u, s, vt = svd(M)
            Oh = u @ vt
            m4 = max(m4, norm(Oh - H[:p, :p], 2))
            Xs.append(X)
            Xh.append(t * Oh)
        XX = np.linalg.multi_dot(Xs) if k > 1 else Xs[0]
        XH = np.linalg.multi_dot(Xh) if k > 1 else Xh[0]
        pp = V[0][:, :p].T @ XX @ V[k][:, :p]
        m1 = max(m1, norm(pp - XH, 2) / eps ** 2)
        m2 = max(m2, norm(V[0][:, p:].T @ XX @ V[k][:, :p], 2) / eps)
        m3 = max(m3, norm(V[0][:, :p].T @ XX @ V[k][:, p:], 2) / eps)
    return m1, m2, m3, m4


if __name__ == '__main__':
    for d, p in ((5, 2), (7, 3)):
        print('identities d=%d p=%d' % (d, p), {k: '%.1e' % v for k, v in test_identities(d, p).items()})
    for d, p in ((5, 2), (7, 3)):
        for k in (1, 3, 6):
            for eps in (1e-1, 1e-2, 1e-3, 1e-4):
                print('Lemma 17 d=%d p=%d k=%d eps=%.0e : pp/eps^2=%.2f  off1/eps=%.2f off2/eps=%.2f |polar-Cartan|=%.1e'
                      % ((d, p, k, eps) + lemma17(d, p, k, eps)))

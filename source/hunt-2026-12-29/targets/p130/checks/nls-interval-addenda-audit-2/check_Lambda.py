"""Numerical test of the structure of D.5.1 and of Lemma D.6 in a finite-dimensional model.

Model: odd points with the modes 1<=|n|<=L.  Conventions of [L]: u_j=q_j/(sqrt2 i), u_{-j}=-u_j,
i du_n/dt = dF/d(conj u_n), k_n=#(n,-)-#(n,+), D=sum n^2 k_n, F=sum P_lambda X^lambda/(i D(lambda)).
Two generating functions F1 (degree 4) and F2 (degree 4 and 6), both depending on the parameter m.
"""
import itertools
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(7)
L = 4
modes = [n for n in range(-L, L + 1) if n != 0]
pos = {n: i for i, n in enumerate(modes)}
nn = np.array(modes)


def q_to_u(q):
    u = np.zeros(2 * L, complex)
    for j in range(1, L + 1):
        u[pos[j]] = q[j - 1] / (np.sqrt(2) * 1j)
        u[pos[-j]] = -u[pos[j]]
    return u


def u_to_q(u):
    return np.array([np.sqrt(2) * 1j * u[pos[j]] for j in range(1, L + 1)])


def coeff(plus, minus, seed):
    """Real, symmetric under permutations, conjugation (plus<->minus) and n->-n."""
    key = min(tuple(sorted((tuple(sorted(plus)), tuple(sorted(minus))))),
              tuple(sorted((tuple(sorted(-a for a in plus)), tuple(sorted(-a for a in minus))))))
    h = hash((key, seed)) % 1000003
    return 0.5 + (h / 1000003.0)


def build(half, seed, scale):
    """list of (plus-indices, minus-indices, P, D) over ordered tuples."""
    P, M, C, D = [], [], [], []
    for plus in itertools.product(modes, repeat=half):
        sp = sum(plus)
        for minus in itertools.product(modes, repeat=half):
            if sum(minus) != sp:
                continue
            d = sum(c * c for c in minus) - sum(a * a for a in plus)
            if d == 0:
                continue
            P.append([pos[a] for a in plus])
            M.append([pos[a] for a in minus])
            C.append(scale * coeff(plus, minus, seed))
            D.append(d)
    return np.array(P), np.array(M), np.array(C), np.array(D, float)


class Gen:
    """F(u;m)=(1+g1 m) sum P4 X/(iD) + (1+g2 m^2) sum P6 X/(iD)"""

    def __init__(self, parts):
        self.parts = parts  # list of (P,M,C,D,cm,dcm)

    def val(self, u, m, which="F"):
        s = 0
        for P, M, C, D, c, dc in self.parts:
            X = np.prod(u[P], axis=1) * np.prod(np.conj(u[M]), axis=1)
            fac = c(m) if which == "F" else dc(m)
            s += fac * np.sum(C * X / (1j * D))
        return s

    def grad(self, u, m):
        """dF/d conj(u_n)"""
        g = np.zeros(2 * L, complex)
        for P, M, C, D, c, dc in self.parts:
            up = np.prod(u[P], axis=1)
            cu = np.conj(u[M])
            for k in range(M.shape[1]):
                rest = np.prod(np.delete(cu, k, axis=1), axis=1)
                t = c(m) * C * up * rest / (1j * D)
                np.add.at(g, M[:, k], t)
        return g

    def terms(self, u, m, W):
        """sum_lambda -i Psi F_lambda X^lambda and sum |Psi||F_lambda X^lambda|"""
        s, a = 0, 0
        for P, M, C, D, c, dc in self.parts:
            X = np.prod(u[P], axis=1) * np.prod(np.conj(u[M]), axis=1)
            w = W[np.abs(nn) - 1]
            Psi = np.sum(w[M], axis=1) - np.sum(w[P], axis=1)
            t = c(m) * C * X / (1j * D)
            s += np.sum(-1j * Psi * t)
            a += np.sum(np.abs(Psi) * np.abs(t))
        return s, a


def ode(rhs, y0, T=1.0):
    r = solve_ivp(rhs, (0, T), y0, method="DOP853", rtol=1e-12, atol=1e-16)
    assert r.success
    return r.y[:, -1]


def flow_param(F, u, m, sgn=1.0):
    """flow of F(.;m) for time sgn; returns (phi, alpha)"""
    def rhs(t, y):
        v = y[:-1]
        return np.append(-1j * sgn * F.grad(v, m), sgn * F.val(v, m, "dF"))
    y = ode(rhs, np.append(u, 0j))
    return y[:-1], y[-1].real


def flow_frak(F, u, sgn=1.0):
    """time-one map of F(u; mass(u)), integrated directly"""
    def rhs(t, v):
        m = np.sum(np.abs(v) ** 2)
        return -1j * sgn * (F.grad(v, m) + v * F.val(v, m, "dF").real)
    return ode(rhs, u)


b4a = build(2, 1, 1.0)
b4b = build(2, 2, 1.0)
b6 = build(3, 3, 0.3)
F1 = Gen([b4a + (lambda m: 1 + 0.7 * m, lambda m: 0.7)])
F2 = Gen([b4b + (lambda m: m + 0.2, lambda m: 1.0), b6 + (lambda m: 1 + m * m, lambda m: 2 * m)])


def Xi(u, m):
    """Xi = Xi_1 o Xi_2, with A_Xi"""
    v, a2 = flow_param(F2, u, m)
    w, a1 = flow_param(F1, v, m)
    return w, a1 + a2


def Xi_inv(u, m):
    v, a1 = flow_param(F1, u, m, -1.0)
    w, a2 = flow_param(F2, v, m, -1.0)
    return w, a1 + a2


def Lam(q):
    u = q_to_u(q)
    m = np.sum(np.abs(u) ** 2)
    w, a = Xi(u, m)
    return u_to_q(np.exp(-1j * a) * w)


def Lam_inv(q):
    u = q_to_u(q)
    m = np.sum(np.abs(u) ** 2)
    w, a = Xi_inv(u, m)
    return u_to_q(np.exp(-1j * a) * w)


def Lam_direct(q):
    return u_to_q(flow_frak(F1, flow_frak(F2, q_to_u(q))))


def real(q):
    return np.concatenate([q.real, q.imag])


def cplx(x):
    return x[:L] + 1j * x[L:]


def jac(f, q, h=2e-4):
    x = real(q)
    J = np.zeros((2 * L, 2 * L))
    for i in range(2 * L):
        e = np.zeros(2 * L)
        e[i] = h
        d1 = real(f(cplx(x + e))) - real(f(cplx(x - e)))
        d2 = real(f(cplx(x + 2 * e))) - real(f(cplx(x - 2 * e)))
        J[:, i] = (8 * d1 - d2) / (12 * h)
    return J


amp = np.array([0.35, 0.25, 0.2, 0.15])
q0 = amp * np.exp(2j * np.pi * rng.random(L))
u0 = q_to_u(q0)
m0 = np.sum(np.abs(u0) ** 2)
print("number of monomials (ordered):", len(b4a[2]), len(b4b[2]), len(b6[2]))
print("F real?            %.1e" % abs(F2.val(u0, m0).imag))
q1 = Lam(q0)
print("|Lambda(q)-q|      %.3e   (the maps are not near the identity to rounding)" % np.max(abs(q1 - q0)))
print("(D.17): gauge form - direct flows of F(u;m(u))      %.1e" % np.max(abs(q1 - Lam_direct(q0))))
wrong = u_to_q(np.exp(+1j * Xi(u0, m0)[1]) * Xi(u0, m0)[0])
print("   the same with the wrong sign of the phase        %.1e" % np.max(abs(wrong - Lam_direct(q0))))
print("odd points stay odd                                 %.1e" % np.max(abs(Xi(u0, m0)[0] + Xi(u0, m0)[0][::-1])))
print("Lambda^-1(Lambda(q)) - q                            %.1e" % np.max(abs(Lam_inv(q1) - q0)))
print("mass conserved                                      %.1e" % abs(np.sum(abs(q1) ** 2) - np.sum(abs(q0) ** 2)))
J = jac(Lam, q0)
Om = np.block([[np.zeros((L, L)), np.eye(L)], [-np.eye(L), np.zeros((L, L))]])
print("det D Lambda - 1                                    %.1e" % (np.linalg.det(J) - 1))
print("|J^T Omega J - Omega|  (symplectic)                 %.1e" % np.max(abs(J.T @ Om @ J - Om)))
m_fixed = m0
Jp = jac(lambda q: u_to_q(Xi(q_to_u(q), m_fixed)[0]), q0)
print("|J^T Omega J - Omega| for Xi(.;m), m fixed          %.1e" % np.max(abs(Jp.T @ Om @ Jp - Om)))
Jx = jac(lambda q: u_to_q(Xi(q_to_u(q), np.sum(abs(q) ** 2))[0]), q0)
print("  for q->Xi(q;m(q)) without the gauge factor        %.1e  (not symplectic; det-1 = %.1e)"
      % (np.max(abs(Jx.T @ Om @ Jx - Om)), np.linalg.det(Jx) - 1))

# change of E_L
W = np.array([1.0, 2.0 ** 6, 3.0 ** 6, 4.0 ** 6]) / 0.1
for F in (F1, F2):
    s, a = F.terms(u0, m0, W)
    g = F.grad(u0, m0) + u0 * F.val(u0, m0, "dF").real
    dE = 2 * np.sum(W[np.abs(nn) - 1] * (np.conj(u0) * (-1j * g)).real)
    print("{E_L,F}: from the equations %.10f, from the sum over -i Psi F X %.10f (imag %.0e), bound %.3f"
          % (dE, s.real, s.imag, a))

# identity behind Lemma D.6: y=Lambda(w), w' = Pi_N X_{H o Lambda}(w)
f1, f2 = 1.0, 0.4
qu4 = [(a, b, c, a + b - c) for a in modes for b in modes for c in modes if (a + b - c) in pos]
qu4 = np.array([[pos[x] for x in t] for t in qu4])
qu6 = np.array([[pos[x] for x in t] + [pos[t[0] + t[1] + t[2] - t[3] - t[4]]]
                for t in itertools.product(modes, repeat=5) if (t[0] + t[1] + t[2] - t[3] - t[4]) in pos])


def H(q):
    u = q_to_u(q)
    c = np.conj(u)
    p2 = np.sum(u[qu4[:, 0]] * u[qu4[:, 1]] * c[qu4[:, 2]] * c[qu4[:, 3]]).real
    p3 = np.sum(u[qu6[:, 0]] * u[qu6[:, 1]] * u[qu6[:, 2]] * c[qu6[:, 3]] * c[qu6[:, 4]] * c[qu6[:, 5]]).real
    return np.sum(nn ** 2 * abs(u) ** 2) + f1 / 2 * p2 + f2 / 3 * p3


def Xfield(G, q, h=2e-3):
    """i q' = dG/d conj q, i.e. x' = dG/dy /2, y' = -dG/dx /2 (d/dconj q = (d_x + i d_y)/2)"""
    x = real(q)
    g = np.zeros(2 * L)
    for i in range(2 * L):
        e = np.zeros(2 * L)
        e[i] = h
        f = lambda s: G(cplx(x + s * e))
        g[i] = (45 * (f(1) - f(-1)) - 9 * (f(2) - f(-2)) + (f(3) - f(-3))) / (60 * h)
    return np.concatenate([g[L:], -g[:L]]) / 2


N = 2
w = q0.copy()
w[N:] = 0
XG = Xfield(lambda q: H(Lam(q)), w)
P = np.concatenate([np.arange(L) < N, np.arange(L) < N]).astype(float)
Jw = jac(Lam, w)
lhs = Jw @ (P * XG)
rhs = Xfield(H, Lam(w)) - Jw @ ((1 - P) * XG)
print("Lemma D.6 identity: |DLambda Pi_N X_G - (X_H(Lambda w) - DLambda (1-Pi_N) X_G)| = %.1e,  size of the error term %.1e"
      % (np.max(abs(lhs - rhs)), np.max(abs(Jw @ ((1 - P) * XG)))))

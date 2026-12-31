"""Numerical test of the algebra of Section 9.3 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md: formula (9.4), Prop. 9.5(a) (phases, the angle of the mass, the
error formula) and of the oddness of the tori.

Modes n = -3,-2,-1,1,2,3.  All generating functions satisfy (2.5) (charge and momentum zero) and are invariant under
S: u_n -> -u_{-n}; explicit dependence on m.  h(I;m) depends on I_j = |u_j|^2 + |u_{-j}|^2, j=1,2,3.
   Psi = phi_G^1   (plays the role of Phi_0 o Phi_1 o ...),   Xi = phi_F^1.
   K(u;m) := (h o Psi^{-1} o Xi^{-1})(u;m) + eps * p(Xi^{-1}(u;m);m) :   so K o Xi = h o Psi^{-1} + eps p , the torus is exact only for eps = 0.
   H(u) = K(u; mass(u)).
Check:  y(t) = Kc(theta + t omega_hat) satisfies  i y' = dH/d ubar + epsilon  with the epsilon of the text, where rho = +i... is the
defect vector (w' = X_{K o Xi}(w) - rho(w)).
"""
import numpy as np
from scipy.integrate import solve_ivp

modes = np.array([-3, -2, -1, 1, 2, 3])
nm = len(modes)
idx = {n: i for i, n in enumerate(modes)}
mir = np.array([idx[-n] for n in modes])
J = [1, 2, 3]


def split(x): return x[:nm] + 1j * x[nm:2 * nm]
def join(u): return np.concatenate([u.real, u.imag])


# resonant-looking monomials with charge 0 and momentum 0: lists (plus letters, minus letters)
MON = [((1, 3), (2, 2)), ((1, -1), (2, -2)), ((-1, 3), (1, 1)), ((2, -1), (3, -2)), ((3, -3), (1, -1)), ((1, 2), (-1, 4))]
MON = [m for m in MON if all(abs(x) <= 3 for x in m[0] + m[1])]
MON6 = [((1, 1, 1), (2, 2, -1)), ((3, -1, 1), (2, 2, -1)), ((1, 1, -2), (-1, -1, 2))]
for p, q in MON + MON6:
    assert len(p) == len(q) and sum(p) == sum(q)


class Gen:
    """real, S-invariant function  sum c_l(m) (X + conj X + X o S + conj)   + real diagonal terms"""

    def __init__(self, eps, rng, mons):
        self.eps = eps
        self.mons = mons
        self.c = rng.uniform(-1, 1, (len(mons), 3))
        self.d = rng.uniform(-1, 1, (3, 3, 2))

    def coef(self, m): return self.c[:, 0] + self.c[:, 1] * m + self.c[:, 2] * m * m

    def val(self, u, m):
        s = 0.0
        for cc, (p, q) in zip(self.coef(m), self.mons):
            for sg in (1, -1):
                X = np.prod([u[idx[sg * a]] for a in p]) * np.prod([np.conj(u[idx[sg * a]]) for a in q])
                s += 2 * cc * X.real                       # S changes the sign (-1)^{even} = +
        I = np.array([abs(u[idx[j]]) ** 2 + abs(u[idx[-j]]) ** 2 for j in J])
        s += I @ (self.d[:, :, 0] + m * self.d[:, :, 1]) @ I
        return self.eps * s

    def dub(self, u, m):
        g = np.zeros(nm, complex)
        ub = u.conj()
        for cc, (p, q) in zip(self.coef(m), self.mons):
            for sg in (1, -1):
                P = [idx[sg * a] for a in p]
                Q = [idx[sg * a] for a in q]
                # X = prod u_P prod ub_Q  ;  conj X = prod ub_P prod u_Q
                for l in range(len(Q)):
                    g[Q[l]] += cc * np.prod(u[P]) * np.prod(np.delete(ub[Q], l))
                for l in range(len(P)):
                    g[P[l]] += cc * np.prod(u[Q]) * np.prod(np.delete(ub[P], l))
        I = np.array([abs(u[idx[j]]) ** 2 + abs(u[idx[-j]]) ** 2 for j in J])
        D = self.d[:, :, 0] + m * self.d[:, :, 1]
        dI = (D + D.T) @ I
        for a, j in enumerate(J):
            g[idx[j]] += dI[a] * u[idx[j]]
            g[idx[-j]] += dI[a] * u[idx[-j]]
        return self.eps * g

    def dm(self, u, m):
        d = 1e-4
        return (8 * (self.val(u, m + d) - self.val(u, m - d)) - (self.val(u, m + 2 * d) - self.val(u, m - 2 * d))) / (12 * d)


def flow(gen, u, m, t):
    def rhs(s, x):
        v = split(x)
        return np.concatenate([join(-1j * gen.dub(v, m)), [gen.dm(v, m)]])
    sol = solve_ivp(rhs, (0, t), np.concatenate([join(u), [0.0]]), method='DOP853', rtol=1e-12, atol=1e-14)
    x = sol.y[:, -1]
    return split(x), x[-1]


rng = np.random.default_rng(5)
GF = Gen(0.10, rng, MON)             # Xi
GG = Gen(0.12, rng, MON[:3] + MON6)  # Psi
PP = Gen(1.0, rng, MON + MON6)       # the neglected part (role of the error)


def h(I, m):
    return np.dot([1, 4, 9], I) - 0.35 * np.sum(I ** 2) + 0.7 * m ** 2 + 0.3 * m * np.dot([1., -2., .5], I) + 0.2 * m ** 3 + 0.4 * I[0] * I[2] * m


def dh(I, m):
    d = 1e-4
    D = lambda f: (8 * (f(d) - f(-d)) - (f(2 * d) - f(-2 * d))) / (12 * d)
    return np.array([D(lambda s: h(I + s * e, m)) for e in np.eye(3)]), D(lambda s: h(I, m + s))


def acts(u): return np.array([abs(u[idx[j]]) ** 2 + abs(u[idx[-j]]) ** 2 for j in J])


def Kfun(u, m, eps):
    w, _ = flow(GF, u, m, -1.0)
    v, _ = flow(GG, w, m, -1.0)
    return h(acts(v), m) + eps * PP.val(w, m)


def H(u, eps): return Kfun(u, np.sum(abs(u) ** 2), eps)


def grad_ub(f, u, d=3e-3):
    out = np.zeros(nm, complex)
    for j in range(nm):
        e = np.zeros(nm, complex)
        e[j] = 1
        der = lambda dr: (45 * (f(u + d * dr) - f(u - d * dr)) - 9 * (f(u + 2 * d * dr) - f(u - 2 * d * dr))
                          + (f(u + 3 * d * dr) - f(u - 3 * d * dr))) / (60 * d)
        out[j] = 0.5 * (der(e) + 1j * der(1j * e))
    return out


def odd_point(I, th):
    """(2.1): u_j = -(i/sqrt2) q_j, u_{-j} = -u_j ;  q_j = I_j^{1/2} e^{-i theta_j}"""
    u = np.zeros(nm, complex)
    for a, j in enumerate(J):
        q = np.sqrt(I[a]) * np.exp(-1j * th[a])
        u[idx[j]] = -1j / np.sqrt(2) * q
        u[idx[-j]] = 1j / np.sqrt(2) * q
    return u


I0 = np.array([0.31, 0.22, 0.17])
m = I0.sum()
om, oms = dh(I0, m)
omhat = om + oms


def That(th): return flow(GG, odd_point(I0, th), m, 1.0)
def a1(th):
    T, a = That(th)
    return a + flow(GF, T, m, 1.0)[1]
def Kc(th): return flow(GF, That(th + a1(th))[0], m, 1.0)[0]


th = np.array([0.4, 1.3, -0.8])
print('N = 3 angles for 6 complex modes; oddness of the image: max|u_n + u_-n| = %.1e' % np.max(abs(Kc(th) + Kc(th)[mir])))
print('mass - m = %.1e ; a1 = %.4f ; a1(theta+0.7*1)-a1(theta) = %.1e' % (np.sum(abs(Kc(th)) ** 2) - m, a1(th), a1(th + 0.7) - a1(th)))
Y1 = np.exp(-1j * a1(th)) * flow(GF, That(th)[0], m, 1.0)[0]
print('K(theta) = e^{-i a1} Xi(T(theta)): difference %.1e' % np.max(abs(Y1 - Kc(th))))


def deriv(f, t, d=1e-3): return (8 * (f(t + d) - f(t - d)) - (f(t + 2 * d) - f(t - 2 * d))) / (12 * d)


def Dirder(fun, w, vec, d=1e-3):
    return (8 * (fun(w + d * vec) - fun(w - d * vec)) - (fun(w + 2 * d * vec) - fun(w - 2 * d * vec))) / (12 * d)


for eps in (0.0, 1e-3):
    for t in (0.0, 2.3):
        y = Kc(th + t * omhat)
        dy = deriv(lambda s: Kc(th + s * omhat), t)
        eq = 1j * dy - grad_ub(lambda u: H(u, eps), y)
        # the epsilon of the text: w' = -i d(K o Xi)/dub - rho, here  w' = -i d(h o Psi^-1)/dub, so rho = -i eps dP/dub ;
        # and theta_*' = d_m(K o Xi) - eps d_m P  gives the additional term (the text has no such term because P' is evaluated exactly)
        th0 = th + a1(th)
        w = That(th0 + t * om)[0]
        rho = -1j * eps * PP.dub(w, m)
        z, _ = flow(GF, w, m, 1.0)
        thst = t * oms + a1(th0 + t * om) - a1(th0)
        DXi = Dirder(lambda x: flow(GF, x, m, 1.0)[0], w, rho) if eps else np.zeros(nm)
        DA = Dirder(lambda x: flow(GF, x, m, 1.0)[1], w, rho) if eps else 0.0
        extra = -eps * PP.dm(w, m) if eps else 0.0
        epsn = (-DA + extra) * y - 1j * np.exp(-1j * thst) * DXi
        print('eps=%.0e t=%.1f: |i y_t - dH/dub| = %.2e ; minus the predicted error: %.2e  (|y_t| = %.2f)'
              % (eps, t, np.max(abs(eq)), np.max(abs(eq - epsn)), np.max(abs(dy))))
f2 = lambda s: flow(GF, That(th + s * omhat)[0], m, 1.0)[0]
print('control, a1 omitted: residual %.2e' % np.max(abs(1j * deriv(f2, 0.0) - grad_ub(lambda u: H(u, 0.0), f2(0.0)))))
f3 = lambda s: Kc(th + s * om)
print('control, omega instead of omega_hat: residual %.2e' % np.max(abs(1j * deriv(f3, 0.0) - grad_ub(lambda u: H(u, 0.0), f3(0.0)))))

"""Numerical test of the algebra of Section 9.3 (formula (9.2), Prop. 9.5(a)), including the angle of the mass.

Modes 0,1,2,3.  h(I;m) integrable, F(u;m), G(u;m) real with (2.2) and explicit m-dependence.
Psi = phi_G^1 (plays the role of Phi_0 o Phi_1 ...), Xi = phi_F^1.
H_0(u;m) = h(Psi^{-1}(u;m);m),  K(u;m) = H_0(Xi^{-1}(u;m);m),  H(u) = K(u;mass(u)).
Torus of H_0:  (T(theta), a(theta)) = Psi_hat(I0, theta, 0).
K(theta) = Xi(T(theta + a1(theta) 1); m), a1 = a + A_Xi(T(theta)).
Check: t -> Kc(theta + t omega_hat) solves  i u' = dH/d ubar.
"""
import numpy as np
from scipy.integrate import solve_ivp

modes = np.array([0, 1, 2, 3])
nm = len(modes)


def split(x):
    return x[:nm] + 1j * x[nm:2 * nm]


def join(u):
    return np.concatenate([u.real, u.imag])


# monomials with sum k = 0, sum n k = 0 :  u0 u2 ubar1^2,  u1 u3 ubar2^2, u0 u3 ubar1 ubar2
def Fgen(eps, c):
    def val(u, m):
        ub = u.conj()
        t = (c[0] + c[1] * m) * u[0] * u[2] * ub[1] ** 2 + (c[2] - c[3] * m * m) * u[1] * u[3] * ub[2] ** 2 \
            + (c[4] + c[5] * m) * u[0] * u[3] * ub[1] * ub[2]
        return eps * (2 * t.real + (c[6] + c[7] * m) * abs(u[0]) ** 2 * abs(u[3]) ** 2 + c[8] * m * abs(u[1]) ** 4)

    def dub(u, m):
        """d/d ubar of the real function"""
        ub = u.conj()
        a, b, d = (c[0] + c[1] * m), (c[2] - c[3] * m * m), (c[4] + c[5] * m)
        # t = a u0 u2 ub1^2 + b u1 u3 ub2^2 + d u0 u3 ub1 ub2 ;   F = t + conj(t) + ...
        g = np.zeros(nm, complex)
        g[1] += a * u[0] * u[2] * 2 * ub[1]
        g[2] += b * u[1] * u[3] * 2 * ub[2]
        g[1] += d * u[0] * u[3] * ub[2]
        g[2] += d * u[0] * u[3] * ub[1]
        # conj(t) = a ub0 ub2 u1^2 + b ub1 ub3 u2^2 + d ub0 ub3 u1 u2
        g[0] += a * ub[2] * u[1] ** 2 + d * ub[3] * u[1] * u[2]
        g[2] += a * ub[0] * u[1] ** 2
        g[1] += b * ub[3] * u[2] ** 2
        g[3] += b * ub[1] * u[2] ** 2 + d * ub[0] * u[1] * u[2]
        e = (c[6] + c[7] * m)
        g[0] += e * u[0] * abs(u[3]) ** 2
        g[3] += e * u[3] * abs(u[0]) ** 2
        g[1] += c[8] * m * 2 * abs(u[1]) ** 2 * u[1]
        return eps * g

    def dm(u, m):
        d = 1e-5
        return (val(u, m + d) - val(u, m - d)) / (2 * d)

    return val, dub, dm


def flow(gen, u, m, t):
    val, dub, dm = gen

    def rhs(s, x):
        v = split(x)
        return np.concatenate([join(-1j * dub(v, m)), [dm(v, m)]])

    if t == 0:
        return u, 0.0
    sol = solve_ivp(rhs, (0, t), np.concatenate([join(u), [0.0]]), method='DOP853', rtol=1e-13, atol=1e-14)
    x = sol.y[:, -1]
    return split(x), x[-1]


rng = np.random.default_rng(3)
F = Fgen(0.35, rng.uniform(-1, 1, 9))
G = Fgen(0.4, rng.uniform(-1, 1, 9))


def h(I, m):
    return np.dot(modes ** 2, I) - 0.7 * 0.5 * np.sum(I ** 2) + 0.7 * m ** 2 + 0.3 * m * np.dot([1., -2., .5, 1.], I) \
        + 0.2 * m ** 3 + 0.4 * I[0] * I[2] * m


def dh(I, m):
    d = 1e-5
    gI = np.array([(h(I + d * e, m) - h(I - d * e, m)) / (2 * d) for e in np.eye(nm)])
    gm = (h(I, m + d) - h(I, m - d)) / (2 * d)
    return gI, gm


def H(u):
    m = np.sum(abs(u) ** 2)
    w, _ = flow(F, u, m, -1.0)
    v, _ = flow(G, w, m, -1.0)
    return h(abs(v) ** 2, m)


def dHdub(u):
    d = 2e-4
    out = np.zeros(nm, complex)
    for j in range(nm):
        e = np.zeros(nm, complex)
        e[j] = 1

        def der(dirr):
            f = lambda s: H(u + s * dirr)
            return (8 * (f(d) - f(-d)) - (f(2 * d) - f(-2 * d))) / (12 * d)
        out[j] = 0.5 * (der(e) + 1j * der(1j * e))
    return out


I0 = np.array([0.31, 0.22, 0.27, 0.18])
m = I0.sum()
om, oms = dh(I0, m)
omhat = om + oms


def That(th):
    u0 = np.sqrt(I0) * np.exp(-1j * th)
    return flow(G, u0, m, 1.0)            # (T, a)


def a1(th):
    T, a = That(th)
    _, AX = flow(F, T, m, 1.0)
    return a + AX


def Kc(th):
    T, _ = That(th + a1(th))
    X, _ = flow(F, T, m, 1.0)
    return X


th = np.array([0.4, 1.3, -0.8, 2.2])
print('a1 =', a1(th), ' omega_* =', oms, 'omega =', om)
print('mass conserved:', np.sum(abs(Kc(th)) ** 2) - m)
for t in (0.0, 0.7, 3.1):
    d = 1e-3
    f = lambda s: Kc(th + s * omhat)
    du = (8 * (f(t + d) - f(t - d)) - (f(t + 2 * d) - f(t - 2 * d))) / (12 * d)
    u = f(t)
    r = 1j * du - dHdub(u)
    print('t=%.1f  |i u_t - dH/dubar| = %.2e   (|u_t| = %.3f)' % (t, np.max(abs(r)), np.max(abs(du))))
# control: without the phase correction a1 the formula must fail
f2 = lambda s: (lambda X: X)(flow(F, That(th + s * omhat)[0], m, 1.0)[0])
d = 1e-3
du = (8 * (f2(d) - f2(-d)) - (f2(2 * d) - f2(-2 * d))) / (12 * d)
print('control, a1 omitted: residual = %.2e' % np.max(abs(1j * du - dHdub(f2(0.0)))))

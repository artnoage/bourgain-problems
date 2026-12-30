"""d = 1, linearised flow.  Numerical illustration (not proof) of (N3), (N4) and of the exponents in Theorem C.

(A) operator norms of U(tau)P_c and U(tau)P_0 on L^2 (periodic box, Fourier matrices);
(B) zeta(tau)=e^{tau A_0}phi with phi^(k) = k^m e^{-2k^2} (m = order of vanishing, i.e. flatness of z*),
    V(tau) = the solution of V'=AV with V-zeta -> 0 (tau->infinity), P_0 V=0;
    local decay of V and zeta, and ||V-zeta||_{L^2}.
    Expected for smooth even data (m = 10): zeta local tau^{-5.5}, V local tau^{-6} (no threshold resonance),
    ||V-zeta|| ~ tau^{-5}; the claims for X_10 are kappa = 5.75 and b = 4.75.
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(1)


def ground(y):
    Q = 3**0.25 / np.sqrt(np.cosh(np.minimum(np.abs(2 * y), 700)))
    Qp = -np.tanh(2 * y) * Q
    return Q, Qp


def kernel_basis(y, h):
    n = len(y)
    k = 2 * np.pi * np.fft.fftfreq(n, d=h)
    Q, Qp = ground(y)
    Q1 = 0.5 * Q + y * Qp
    # rho from L_+rho = y^2 Q by a finite box Fourier matrix is heavy for large n: use GMRES-free iteration
    from scipy.sparse.linalg import LinearOperator, gmres
    inv = 1 / (1 + k**2)

    def prec(f):
        return np.fft.ifft(inv * np.fft.fft(f)).real

    def op(f):
        return f - prec(5 * Q**4 * f) + Qp * (Qp @ f) * h
    b = prec(y**2 * Q)
    rho, info = gmres(LinearOperator((n, n), matvec=op, dtype=float), b, rtol=1e-13, atol=0, restart=200, maxiter=50)
    rho = 0.5 * (rho + np.roll(rho[::-1], 1))
    return Q, Qp, Q1, rho


def P0_factory(y, h):
    Q, Qp, Q1, rho = kernel_basis(y, h)
    N = [1j * Q, Q1 + 0j, 1j * y**2 * Q, rho + 0j, Qp + 0j, 1j * y * Q]
    om = lambda f, g: np.sum(f.imag * g.real - f.real * g.imag) * h  # Im int f conj(g)
    W = np.array([[om(a, b) for b in N] for a in N])  # W_ij = om(n_i, n_j)
    Wi = np.linalg.inv(W)

    def P0(f):
        c = np.array([om(f, b) for b in N])  # om(sum a_i n_i, n_j) = a W
        a = c @ Wi
        return sum(ai * ni for ai, ni in zip(a, N))
    return P0, N


# ---------------- (A)
n, L = 128, 12.0
y = (np.arange(n) - n // 2) * (2 * L / n)
h = y[1] - y[0]
k = 2 * np.pi * np.fft.fftfreq(n, d=h)
F = np.fft.fft(np.eye(n), axis=0)
Lap = np.real(np.fft.ifft((-(k**2))[:, None] * F, axis=0))
Q, Qp = ground(y)
Lp = -Lap + np.eye(n) - np.diag(5 * Q**4)
Lm = -Lap + np.eye(n) - np.diag(Q**4)
A = np.block([[np.zeros((n, n)), Lm], [-Lp, np.zeros((n, n))]])
P0, N = P0_factory(y, h)
P0m = np.zeros((2 * n, 2 * n))
for j in range(2 * n):
    e = np.zeros(n, complex)
    e[j % n] = 1 if j < n else 1j
    g = P0(e)
    P0m[:n, j], P0m[n:, j] = g.real, g.imag
Pc = np.eye(2 * n) - P0m
print("(A) ||AP0-P0A||/||A|| =", np.linalg.norm(A @ P0m - P0m @ A, 2) / np.linalg.norm(A, 2), " ||P_c|| =", np.linalg.norm(Pc, 2))
A[np.abs(A) < 1e-200] = 0
P0m[np.abs(P0m) < 1e-200] = 0
Pc = np.eye(2 * n) - P0m
t = 0.25
U = Pc @ expm(t * A) @ Pc
for _ in range(10):
    c = np.linalg.norm(U @ Pc, 2)
    # exact nilpotent formula on N_0 for the P_0 part
    AP = A @ P0m
    E = P0m.copy()
    term = P0m.copy()
    for j in range(1, 4):
        term = AP @ term * (t / j)
        E = E + term
    print("   tau = %7.2f  ||U P_c|| = %.4f   ||U P_0||/<tau>^3 = %.4f" % (t, c, np.linalg.norm(E, 2) / (1 + t * t) ** 1.5))
    U = Pc @ (U @ U) @ Pc
    t *= 2

# ---------------- (B)
print('part (B)', flush=True)
n, L = 16384, 700.0
y = (np.arange(n) - n // 2) * (2 * L / n)
h = y[1] - y[0]
k = 2 * np.pi * np.fft.fftfreq(n, d=h)
Q, Qp = ground(y)
P0, N = P0_factory(y, h)
Q4 = Q**4
s5 = np.sqrt(5.0)


def pot(g, dt):  # g1' = -Q^4 g2, g2' = 5Q^4 g1
    th = s5 * Q4 * dt
    c, s = np.cos(th), np.sin(th)
    return (c * g.real - s / s5 * g.imag) + 1j * (c * g.imag + s5 * s * g.real)


lin = lambda g, dt: np.fft.ifft(np.exp(-1j * dt * (1 + k**2)) * np.fft.fft(g))
# Yoshida 6th order (solution A)
w1, w2, w3 = -1.17767998417887, 0.235573213359357, 0.784513610477560
w0 = 1 - 2 * (w1 + w2 + w3)
ws = [w3, w2, w1, w0, w1, w2, w3]


def step(g, dt):
    for w in ws:
        g = lin(g, w * dt / 2)
        g = pot(g, w * dt)
        g = lin(g, w * dt / 2)
    return g


def zeta(phih, tau):
    return np.fft.fftshift(np.fft.ifft(np.exp(-1j * tau * (1 + k**2)) * phih)) / h


loc = np.exp(-np.abs(y) / 4)
nl2 = lambda f: np.sqrt(np.sum(np.abs(f) ** 2) * h)
tauf, dt = 48.0, -0.02
for m in (10, 11, 4):
    phih = (k**m * np.exp(-2 * k**2)).astype(complex) * (1j if m % 2 else 1)
    z0 = zeta(phih, 0.0)
    nrm = nl2(z0)
    phih /= nrm
    V = zeta(phih, tauf)
    V = V - P0(V)
    tau = tauf
    rec = []
    steps = int(round(tauf / -dt))
    for i in range(1, steps + 1):
        V = step(V, dt)
        tau = tauf + i * dt
        if i % 10 == 0:
            if i % 50 == 0:
                V = V - P0(V)
            zt = zeta(phih, tau)
            rec.append((tau, np.abs(loc * V).max(), np.abs(loc * zt).max(), nl2(V - zt), nl2(V)))
    rec = np.array(rec)
    out = {}
    for r in (4, 6, 9, 13, 18, 25, 34, 43):
        sel = np.abs(rec[:, 0] - r) <= np.pi / 2 + 0.1  # envelope over one period of |e^{-i tau}a+e^{i tau}b|
        out[r] = rec[sel, 1:].max(axis=0)
    print("(B) order of vanishing m = %d" % m)
    keys = sorted(out)
    for a, b in zip(keys[:-1], keys[1:]):
        A1, B1 = out[a], out[b]
        # local slopes with respect to 1+tau = 1/|t|
        sl = [-(np.log(B1[j]) - np.log(A1[j])) / np.log((1 + b) / (1 + a)) for j in range(3)]
        print("   tau %2g->%2g: local V %.3e slope %.2f | local zeta %.3e slope %.2f | ||V-zeta|| %.3e slope %.2f | ||V||=%.4f"
              % (a, b, B1[0], sl[0], B1[1], sl[1], B1[2], sl[2], B1[3]))

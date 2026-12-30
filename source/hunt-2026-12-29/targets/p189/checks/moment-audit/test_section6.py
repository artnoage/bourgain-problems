"""Checks for Section 6 of RESULT-SECOND-MOMENT.md.

A. identity dP/dt = i Delta P + R, (6.2), (6.3) at random states, heavy-tailed V   (algebra, exact derivative)
B. (6.4), (6.5) and the one-bond inequality for random V, tau, q
C. Remark (ii): mean hopping -eps J_1(b/Delta) and second-order hopping eps^2/Delta
D. T_A for Cauchy (a=1) and for a<1: size of min T_A(x)/(...) over dyadic A, x  (observation, not proof)
"""
import numpy as np
from scipy.special import jv

rng = np.random.default_rng(1)


def rhs(u, V, eps, lam, p, Phi=None):
    lap = np.zeros_like(u)
    lap[1:] += u[:-1]
    lap[:-1] += u[1:]
    W = V + lam * np.abs(u) ** (2 * p) + (0 if Phi is None else Phi)
    return -1j * (eps * lap + W * u)


def testA():
    worst = 0
    worst63 = -np.inf
    for trial in range(200):
        n = 40
        V = rng.standard_cauchy(n)
        eps, lam, p = rng.normal(), rng.normal() * 3, rng.integers(1, 4)
        u = (rng.normal(size=n) + 1j * rng.normal(size=n)) / np.sqrt(2 * n)
        nu = np.sum(abs(u) ** 2)
        du = rhs(u, V, eps, lam, p)
        for y in range(3, n - 3):
            P = np.conj(u[y]) * u[y - 1]
            dP = np.conj(du[y]) * u[y - 1] + np.conj(u[y]) * du[y - 1]
            D = V[y] - V[y - 1]
            R = 1j * eps * (np.conj(u[y + 1]) * u[y - 1] + abs(u[y - 1]) ** 2 - abs(u[y]) ** 2 - np.conj(u[y]) * u[y - 2]) \
                + 1j * lam * (abs(u[y]) ** (2 * p) - abs(u[y - 1]) ** (2 * p)) * P
            worst = max(worst, abs(dP - 1j * D * P - R) / (1 + abs(D)))
            j = 2 * eps * P.imag
            worst = max(worst, abs(j + 2 * eps * dP.real / D - 2 * eps * R.real / D) * min(1, abs(D)))
            bound = abs(eps) * (abs(u[y + 1] * u[y - 1]) + abs(u[y] * u[y - 2])) + abs(lam) * nu ** p * abs(P)
            worst63 = max(worst63, abs(R.real) - bound)
    print("A: max residual of P-equation and (6.2):", worst, "; max(|Re R|-bound (6.3)) =", worst63)


def testB():
    ok = True
    slack = 0
    for trial in range(300):
        n = 60
        V = rng.standard_cauchy(n) * 10 ** rng.uniform(-1, 2)
        A = 10 ** rng.uniform(0, 3)
        q = 1 + 10 ** rng.uniform(-2, 1.5)
        x = np.arange(n) - n // 2
        dV = np.zeros(n)
        dV[1:] = V[1:] - V[:-1]
        tau = np.minimum(abs(dV), A) * rng.uniform(0, 1, n) ** 0.3
        T = np.zeros(n)
        o = n // 2
        for i in range(o + 1, n):
            T[i] = T[i - 1] + 1 + tau[i]
        for i in range(o - 1, -1, -1):
            T[i] = T[i + 1] + 1 + tau[i + 1]
        a1 = 2 * q * (1 + A)
        N = a1 * (1 + 10 ** rng.uniform(-2, 1))
        W = np.minimum(T + a1, N)
        lw = q * np.log(W / W.max())
        Wq = np.exp(lw)
        G = np.zeros(n)
        G[1:] = Wq[1:] - Wq[:-1]
        Wq1 = np.exp((q - 1) * np.log(W / W.max())) / W.max()
        for y in range(2, n - 1):
            for z in (y - 2, y - 1, y, y + 1):
                r = abs(G[y]) / (np.e * q * (1 + tau[y]) * Wq1[z])
                slack = max(slack, r)
                ok &= r <= 1 + 1e-9
    print("B: (6.4) holds:", ok, " largest ratio lhs/rhs:", slack)


def evolve(u, V, eps, t, dt, Phi):
    n = len(u)
    # Strang splitting: hopping in Fourier space on a ring, phases exact in time by Simpson rule
    k = 2 * np.pi * np.fft.fftfreq(n)
    kin = np.exp(-1j * eps * 2 * np.cos(k) * dt)
    steps = int(round(t / dt))
    for m in range(steps):
        t0 = m * dt
        I1 = V * dt / 2 + Phi(t0, t0 + dt / 2)
        u = np.exp(-1j * I1) * u
        u = np.fft.ifft(kin * np.fft.fft(u))
        I2 = V * dt / 2 + Phi(t0 + dt / 2, t0 + dt)
        u = np.exp(-1j * I2) * u
    return u


def testC():
    n = 1024
    x = np.arange(n) - n // 2
    odd = (x % 2 != 0)
    Delta = 20.0
    V = np.where(odd, Delta, 0.0)
    for eps, b, t in ((0.2, 10.0, 600.0), (0.2, 20.0, 400.0), (0.1, 4.0, 1500.0)):
        def Phi(t0, t1, b=b):
            return np.where(odd, b * (np.sin(Delta * t1) - np.sin(Delta * t0)) / Delta, 0.0)
        u = np.zeros(n, complex)
        u[n // 2] = 1
        u = evolve(u, V, eps, t, 0.01, Phi)
        X = np.sqrt(np.sum(x ** 2 * abs(u) ** 2))
        print(f"C1: eps={eps}, b={b}, Delta={Delta}: X_2(t)/t = {X/t:.5f};  sqrt2*eps*J1(b/Delta) = {np.sqrt(2)*eps*jv(1, b/Delta):.5f}")
    for eps, t in ((1.0, 1000.0), (0.5, 3000.0)):
        u = np.zeros(n, complex)
        u[n // 2] = 1
        u = evolve(u, V, eps, t, 0.01, lambda a, b: 0.0)
        X = np.sqrt(np.sum(x ** 2 * abs(u) ** 2))
        print(f"C2: Phi=0, eps={eps}: X_2(t)/t = {X/t:.5f};  2*sqrt2*eps^2/Delta = {2*np.sqrt(2)*eps**2/Delta:.5f}")


def testD():
    L = 2 ** 22
    for name, a in (("Cauchy, a=1", 1.0), ("a=1/2", 0.5), ("a=1/4", 0.25)):
        if a == 1.0:
            V = rng.standard_cauchy(L + 1)
        else:
            V = rng.uniform(size=L + 1) ** (-1 / a) * rng.choice([-1, 1], L + 1)
        d = abs(np.diff(V))
        worst = np.inf
        for m in range(3, 21):
            A = 2.0 ** m
            T = np.cumsum(1 + np.minimum(d, A))
            for l in range(m if a == 1.0 else 4, 23):
                nn = 2 ** l
                if a == 1.0:
                    worst = min(worst, T[nn - 1] / (nn * np.log(min(A, nn))))
                elif nn >= 8 * A ** a * np.log(np.log(A) + 1):
                    worst = min(worst, T[nn - 1] / (nn * A ** (1 - a)))
        print(f"D: {name}: min over dyadic (A,n) of T_A(n)/(claimed size) = {worst:.3f}")


testA()
testB()
testC()
testD()

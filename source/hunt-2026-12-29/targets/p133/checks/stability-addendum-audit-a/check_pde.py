"""High precision checks (mpmath, 40 digits):

1. S solves (1), d = 1 (closed form of Q) and d = 2 (Q from a Taylor-type ODE solver).
2. For random p near p_0 the function S~_p(t) = G_{p(t)} S(t') solves (1): the residual is computed
   with finite differences of high order in 40-digit arithmetic; the same for the global soliton
   e^{it}Q (a solution which is not S) and for the linear flow of a Gaussian (formula (23)).
3. (4)-(6): the change of variables, on the solution S~_p and on a Gaussian.
4. Asymptotics: blow-up time, point, scaling, velocity from the formulas (18), (20).
"""
import random
from mpmath import mp, mpf, mpc, sqrt, exp, cosh, tanh, pi, matrix, odefun, diff, log

mp.dps = 40
I = mpc(0, 1)
random.seed(20261230)


def Q1d(y):
    return mpf(3) ** mpf("0.25") / sqrt(cosh(2 * y))


# ----- Q in the plane: shooting value known to double precision; refine by bisection-free Newton on
# the behaviour at a large radius is delicate, so Q is only needed as *a* solution of the ODE for the
# identity test. The identity G_{p(t)}S(t') solves (1) only uses that Q solves Q''+Q'/r-Q+Q^3=0
# near the points at which we test. So we may take the ODE solution with Q(0)=2.20620086465...
Q0 = mpf("2.206200864650883")


def taylor_coeffs(q0, n):
    # Q(r) = sum c_k r^{2k};  (2k+2)^2 c_{k+1} = c_k - (Q^3)_k
    c = [q0]
    for k in range(n):
        cube = mpf(0)
        for i in range(k + 1):
            for j in range(k + 1 - i):
                cube += c[i] * c[j] * c[k - i - j]
        c.append((c[k] - cube) / (2 * k + 2) ** 2)
    return c


C2 = taylor_coeffs(Q0, 90)


def Q2d(r):
    r2 = r * r
    s = mpf(0)
    for c in reversed(C2):
        s = s * r2 + c
    return s


def Sfun(d, t, x):
    L = abs(t)
    r2 = sum(xi * xi for xi in x)
    r = sqrt(r2)
    Q = Q1d(r / L) if d == 1 else Q2d(r / L)
    return L ** (-mpf(d) / 2) * Q * exp(I * (-r2 / (4 * L) + 1 / L))


def soliton(d, t, x):
    r = sqrt(sum(xi * xi for xi in x))
    Q = Q1d(r) if d == 1 else Q2d(r)
    return exp(I * t) * Q


def gauss(d, t, x):
    # free solution with U(-1,x)=exp(-|x-b|^2/2 + i c.x)  (time variable t, U(t)=e^{i(t+1)Lap}U(-1))
    s = t + 1
    out = mpc(1)
    for k in range(d):
        b, c = mpf("0.3") + k * mpf("0.2"), mpf("0.7") - k
        z = 1 + 2 * I * s
        X = x[k] - b
        out *= exp(-(X - 2 * c * s) ** 2 / (2 * z) + I * c * x[k] - I * c * c * s) / sqrt(z)
    return out


def Gp(d, p, f, x):
    th, mu, a, w, be = p
    r2 = sum(xi * xi for xi in x)
    ph = th + sum(wi * xi for wi, xi in zip(w, x)) + be * r2
    return exp(I * ph) * mu ** (mpf(d) / 2) * f([mu * (xi - ai) for xi, ai in zip(x, a)])


def pt(p, t):
    th, mu, a, w, be = p
    s = 1 + t
    g = 1 + 4 * be * s
    w2 = sum(wi * wi for wi in w)
    return (th - w2 * s / g, mu / g, [2 * wi * s + ai * g for wi, ai in zip(w, a)], [wi / g for wi in w], be / g)


def tpr(p, t):
    th, mu, a, w, be = p
    s = 1 + t
    return -1 + mu**2 * s / (1 + 4 * be * s)


# 8th order central differences
D1 = {1: mpf(4) / 5, 2: -mpf(1) / 5, 3: mpf(4) / 105, 4: -mpf(1) / 280}
D2 = {0: -mpf(205) / 72, 1: mpf(8) / 5, 2: -mpf(1) / 5, 3: mpf(8) / 315, 4: -mpf(1) / 560}


def residual(d, U, t, x, h=mpf("5e-4"), nonlinear=True):
    ut = sum(c * (U(t + k * h, x) - U(t - k * h, x)) for k, c in D1.items()) / h
    u0 = U(t, x)
    lap = mpc(0)
    for j in range(d):
        def sh(m):
            y = list(x)
            y[j] += m * h
            return U(t, y)
        lap += (D2[0] * u0 + sum(c * (sh(k) + sh(-k)) for k, c in D2.items() if k)) / h**2
    res = I * ut + lap
    if nonlinear:
        res += abs(u0) ** (mpf(4) / d) * u0
    return abs(res), abs(u0), abs(ut)


def rnd(a):
    return mpf(random.uniform(-a, a))


def random_p(d, e=0.15):
    return (rnd(1), 1 + rnd(e), [rnd(e) for _ in range(d)], [rnd(e) for _ in range(d)], rnd(e / 2))


worst = {}
for d in (1, 2):
    for trial in range(6):
        p = random_p(d)
        th, mu, a, w, be = p
        T = 1 / (mu**2 - 4 * be) - 1
        for name, U0, nl in (("S", Sfun, True), ("soliton", soliton, True), ("linear", gauss, False)):
            def U(t, x):
                tp = tpr(p, t)
                return Gp(d, pt(p, t), lambda y: U0(d, tp, y), x)
            for _ in range(2):
                t = -1 + (T + 1) * mpf(random.uniform(0.05, 0.6))
                x = [rnd(0.5) for _ in range(d)]
                if name == "S":  # stay inside the disc of convergence of the series for Q (d = 2)
                    pp = pt(p, t)
                    lam = -tpr(p, t) / pp[1]
                    x = [ai + lam * rnd(0.45) for ai in pp[2]]
                r, u, ut = residual(d, U, t, x, nonlinear=nl)
                worst[(d, name)] = max(worst.get((d, name), mpf(0)), r / (1 + ut))
for k, v in worst.items():
    print("relative PDE residual of G_{p(t)}u(t')", k, mp.nstr(v, 5))

# ---- (4): r^sharp; check that e^{i tau} u^sharp solves (1), for u = S~_p with T(p)=0?  any p: take times < min(T,0)
worst2 = {}
for d in (1, 2):
    for trial in range(4):
        p = random_p(d, 0.1)
        T = 1 / (p[1] ** 2 - 4 * p[4]) - 1

        def u(t, x):
            return Gp(d, pt(p, t), lambda y: Sfun(d, tpr(p, t), y), x)

        def V(tau, y):
            L = 1 / (1 + tau)
            r2 = sum(yi * yi for yi in y)
            return exp(I * tau) * exp(-I - I * tau) * L ** (mpf(d) / 2) * u(-L, [L * yi for yi in y]) * exp(I * L * r2 / 4)
        tau = mpf("0.2")
        y = [rnd(0.4) for _ in range(d)]
        r, _, ut = residual(d, V, tau, y)
        worst2[d] = max(worst2.get(d, mpf(0)), r / (1 + ut))
        # linear part (6): A_0 evolution
        def Vl(tau, y):
            L = 1 / (1 + tau)
            r2 = sum(yi * yi for yi in y)
            return exp(I * tau) * exp(-I - I * tau) * L ** (mpf(d) / 2) * gauss(d, -L, [L * yi for yi in y]) * exp(I * L * r2 / 4)
        r, _, ut = residual(d, Vl, tau, y, nonlinear=False)
        worst2[(d, "linear")] = max(worst2.get((d, "linear"), mpf(0)), r / (1 + ut))
print("pseudo-conformal change of variables, relative residuals", {k: mp.nstr(v, 5) for k, v in worst2.items()})

# S^sharp = Q
for d in (1, 2):
    tau, y = mpf("1.7"), [mpf("0.4")] * d
    L = 1 / (1 + tau)
    r2 = sum(yi * yi for yi in y)
    val = exp(-I - I * tau) * L ** (mpf(d) / 2) * Sfun(d, -L, [L * yi for yi in y]) * exp(I * L * r2 / 4)
    print("S^sharp - Q, d =", d, mp.nstr(abs(val - (Q1d(sqrt(r2)) if d == 1 else Q2d(sqrt(r2)))), 5))

# (20): modulus of S~_p(t) is lambda^{-d/2} Q((x-x(t))/lambda)
bad = mpf(0)
for d in (1, 2):
    for trial in range(10):
        p = random_p(d)
        th, mu, a, w, be = p
        T = 1 / (mu**2 - 4 * be) - 1
        nu = mu / (mu**2 - 4 * be)
        x0 = [2 * wi * (1 + T) + ai * (1 + 4 * be * (1 + T)) for wi, ai in zip(w, a)]
        v = [2 * wi + 4 * be * ai for wi, ai in zip(w, a)]
        t = T - mpf(random.uniform(0.2, 0.9))
        lam = (T - t) / nu
        xt = [xi - (T - t) * vi for xi, vi in zip(x0, v)]
        x = [xi + lam * rnd(1) for xi in xt]
        val = abs(Gp(d, pt(p, t), lambda y: Sfun(d, tpr(p, t), y), x))
        r = sqrt(sum(((xi - yi) / lam) ** 2 for xi, yi in zip(x, xt)))
        ex = lam ** (-mpf(d) / 2) * (Q1d(r) if d == 1 else Q2d(r))
        bad = max(bad, abs(val - ex))
print("(20) with x(t)=x0-(T-t)v, lambda=(T-t)/nu: max error", mp.nstr(bad, 5))

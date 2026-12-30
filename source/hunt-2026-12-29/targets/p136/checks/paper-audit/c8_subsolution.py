"""
Check of the second derivation of Lemma 8.5 (Case 2) by ONE explicit subsolution

  S(X,q) = - int_q^{pi} varpi_{f(X)}(q') dq',   f(X) = sum_i A_i(rho e) cos(2 Y_i.X) - 1e-3,
  p      = rho e + varpi_{f(X)}(q) k_P + dS/dX.

We test numerically (high precision, random points) that H(p,x) <= E, i.e. p in D_x,
for |Q| <= kappa^9 and q in [pi/2-0.1, pi+0.1], when kappa << sqrt(mu).
Numerical evidence only; the inequality is proved in the audit report.
"""
from mpmath import mp, mpf, sqrt, sin, cos, pi, quad, findroot, matrix
import random
mp.dps = 260
random.seed(5)

y1 = [-1, 3, -3, 1, 0]
y2 = [0, -1, 3, -3, 1]
# orthonormal basis of span(y1,y2) in R^5
n1 = sqrt(mpf(20))
u1 = [mpf(a) / n1 for a in y1]
d = sum(mpf(a) * b for a, b in zip(y2, u1))
w = [mpf(a) - d * b for a, b in zip(y2, u1)]
n2 = sqrt(sum(a * a for a in w))
u2 = [a / n2 for a in w]
Ys = [y1, y2]
rho = mpf(1) / 16
E = rho ** 2 / 2


def run(B, m, theta_eps, trials=300, nupow=None):
    kappa = mpf(B) ** (-m)
    eps = kappa ** theta_eps
    beta = 50 * B
    mu = kappa ** mpf('0.1') * mpf(B) ** (-mpf(2 * B + 1) / 10) * eps ** 14
    nu = kappa ** beta * eps ** 16 * kappa ** 8
    if nupow is not None:
        nu = kappa ** nupow   # larger nu, so that moderate precision suffices; only kappa << sqrt(mu) and nu << 1 matter
    Sig = sqrt(sum(mpf(B) ** (-2 * j) for j in range(m + 1)))
    # Y_i . X = (kappa/Sig) sum_a xi_a (y_i . u_a) for X = sum xi_a u_a^#/Sig
    c = [[kappa / Sig * sum(mpf(p) * q for p, q in zip(y, u)) for u in (u1, u2)] for y in Ys]

    def A(i, P, dV):
        # P coordinates of p_U, dV = relative perturbation from p_V in the last block (5 numbers)
        r = mpf(1)
        for s in range(5):
            rel = 1 + (P[0] * u1[s] + P[1] * u2[s]) / Sig + dV[s]
            r *= rel ** abs(Ys[i][s])
        return r

    def mm(v):
        return (1 - v * v) * (1 - 9 * v * v) ** 3

    def varpi(f, q):
        # 10 v^2 = mu m(v)(1+nu f) sin^2 q ; fixed point iteration
        s = abs(sin(q))
        v = mpf(0)
        for _ in range(int(mp.dps/ 3) + 20):
            v = sqrt(mu * mm(v) * (1 + nu * f) / 10) * s
        return v

    def dvarpi_df(f, q):
        # implicit differentiation of 10 v^2 = mu m(v)(1+nu f) sin^2 q
        v = varpi(f, q)
        dm = -2 * v * (1 - 9 * v * v) ** 3 + (1 - v * v) * 3 * (1 - 9 * v * v) ** 2 * (-18 * v)
        s2 = sin(q) ** 2
        return mu * mm(v) * nu * s2 / (20 * v - mu * dm * (1 + nu * f) * s2) if s2 > 0 else mpf(0)

    worst = None
    for _ in range(trials):
        al = random.uniform(0, 2 * float(pi))
        e = [mpf(cos(al)), mpf(sin(al))]
        # X: random phases
        X = [mpf(random.uniform(-1, 1)) * 40 / kappa for _ in range(2)]
        q = mpf(random.uniform(float(pi) / 2 - 0.1, float(pi) + 0.1))
        A0 = [A(i, [rho * e[0], rho * e[1]], [0] * 5) for i in (0, 1)]
        ph = [2 * (c[i][0] * X[0] + c[i][1] * X[1]) for i in (0, 1)]
        f = sum(A0[i] * cos(ph[i]) for i in (0, 1)) - mpf(1) / 1000
        gradf = [-sum(A0[i] * sin(ph[i]) * 2 * c[i][a] for i in (0, 1)) for a in (0, 1)]
        v = varpi(f, q)
        # int_q^pi d varpi/df  (signed)
        # d varpi/df = nu sqrt(mu/10)/2 |sin| (1+O(mu)): integrate numerically with few nodes
        I = quad(lambda t: dvarpi_df(f, t), [q, pi], maxdegree=2) if abs(q - pi) > mpf('1e-30') else mpf(0)
        dSX = [-gradf[a] * I for a in (0, 1)]
        P = [rho * e[a] + dSX[a] for a in (0, 1)]
        # phases with a perturbation by Q, |Y_i.Q| <= sqrt(20) kappa^9
        ph2 = [ph[i] + 2 * sqrt(mpf(20)) * kappa ** 9 * random.choice([-1, 1]) for i in (0, 1)]
        brk = 1 + nu * sum(A(i, P, [0] * 5) * cos(ph2[i]) for i in (0, 1))
        H = (P[0] ** 2 + P[1] ** 2) / 2 + 10 * v * v - mu * mm(v) * brk * sin(q) ** 2
        val = (H - E) / (mu * nu * sin(q) ** 2)
        if worst is None or val > worst:
            worst = val
    return float(kappa), float(sqrt(mu) / kappa), float(worst)


for (B, m, th) in [(3, 24, mpf(1) / 80), (3, 24, mpf(1) / 40), (3, 40, mpf(1) / 60), (5, 30, mpf(1) / 40)]:
    k, r, wv = run(B, m, th, 40, nupow=8)
    print("B=%d m=%d eps=kappa^%.4f nu=kappa^8: kappa=%.2e sqrt(mu)/kappa=%.2e  max (H-E)/(mu nu sin^2 q) = %.3e  (must be < 0)"
          % (B, m, float(th), k, r, wv))
# one run with the true value of nu (needs about 2000 digits)
mp.dps = 2600
n1 = sqrt(mpf(20)); u1 = [mpf(a) / n1 for a in y1]
d = sum(mpf(a) * b for a, b in zip(y2, u1)); w = [mpf(a) - d * b for a, b in zip(y2, u1)]
n2 = sqrt(sum(a * a for a in w)); u2 = [a / n2 for a in w]
rho = mpf(1) / 16; E = rho ** 2 / 2
print("true nu:", run(3, 24, mpf(1) / 40, 3))

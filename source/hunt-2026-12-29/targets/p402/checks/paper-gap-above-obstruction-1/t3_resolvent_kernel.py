#!/usr/bin/env python3
"""Test of the resolvent kernel of H^{d+1} used in Step 5 of Section 5:

  G_s(rho) = c_d Gamma(s) (2 cosh rho)^(-s) F(s/2,(s+1)/2; s-d/2+1; 1/cosh(rho)^2) / Gamma(s-d/2+1).

(a) ODE  G'' + d coth(rho) G' + s(d-s) G = 0  (Delta >= 0, radial part -(d^2 + d coth d));
(b) behaviour at rho -> 0: G ~ Gamma((d-1)/2) / (4 pi^((d+1)/2)) rho^(1-d) for d >= 2, -log(rho)/(2 pi) for d = 1,
    which fixes c_d = 1/(2 pi^(d/2));
(c) closed forms for even d: d = 2: exp(-(s-1) rho)/(4 pi sinh rho); d = 4: from d = 2 by the recursion
    G^{(d+2)}_{s+1} = -(1/(2 pi sinh rho)) d/drho G^{(d)}_s;
(d) finiteness at the points where s - d/2 + 1 is a non-positive integer and at complex s with Re s > 0;
(e) h(zeta)^(-s) G_s = c_d Gamma(s) h_w^s (|x-x_w|^2+h^2+h_w^2)^(-s) Freg(4 h^2 h_w^2/(...)^2).
"""
from mpmath import mp, mpf, mpc, gamma, rgamma, cosh, sinh, coth, pi, exp, log, diff, hyp2f1, acosh, taylor, rf, factorial

mp.dps = 40


def Freg(a, b, c, x):
    """2F1(a,b;c;x)/Gamma(c); mpmath for generic c, the power series with 1/Gamma(c+k) if c = 0,-1,-2,..."""
    if not (mpc(c).imag == 0 and mpc(c).real <= 0 and mpc(c).real == int(mpc(c).real)):
        return hyp2f1(a, b, c, x) * rgamma(c)
    tot, k, t = mpf(0), 0, mpf(1)
    while True:
        term = t * rgamma(c + k)
        tot += term
        t = t * (a + k) * (b + k) / (k + 1) * x
        k += 1
        if k > 30 and abs(t * rgamma(c + k)) < mpf(10) ** (-mp.dps) * (1 + abs(tot)):
            return tot
        if k > 200000:
            raise RuntimeError


def G(d, s, rho):
    return gamma(s) * (2 * cosh(rho)) ** (-s) * Freg(s / 2, (s + 1) / 2, s - mpf(d) / 2 + 1, 1 / cosh(rho) ** 2) \
        / (2 * pi ** (mpf(d) / 2))


mx = mpf(0)
for d in (1, 2, 3, 4, 5, 6, 7):
    for s in (mpf("0.7"), mpf("2.3"), mpc("0.31", "4.7"), mpc("1.9", "-11.2")):
        for rho in (mpf("0.5"), mpf("1.0"), mpf("2.7")):
            f = lambda x: G(d, s, x)
            g0, g1, g2 = f(rho), diff(f, rho), diff(f, rho, 2)
            res = g2 + d * coth(rho) * g1 + s * (d - s) * g0
            mx = max(mx, abs(res) / (abs(g2) + abs(g0)))
print("(a) max relative residual of the ODE:", mp.nstr(mx, 3))
assert mx < mpf(10) ** (-12)

mp.dps = 25
for d in range(2, 8):
    s = mpc("0.6", "1.3")
    rho = mpf("0.02")
    lead = gamma(mpf(d - 1) / 2) / (4 * pi ** (mpf(d + 1) / 2)) * rho ** (1 - d)
    print(f"(b) d={d}: G/leading term at rho=0.02:", mp.nstr(G(d, s, rho) / lead, 8))
rho1, rho2 = mpf("0.02"), mpf("0.01")
s = mpc("0.6", "1.3")
print("(b) d=1: (G(.01)-G(.02))/(log 2/(2 pi)) =", mp.nstr((G(1, s, rho2) - G(1, s, rho1)) / (log(2) / (2 * pi)), 8))

mp.dps = 40
mx = mpf(0)
for s in (mpf("0.7"), mpf("2.3"), mpc("0.31", "4.7"), mpc("3.9", "-11.2")):
    for rho in (mpf("0.3"), mpf(1), mpf(3)):
        e2 = exp(-(s - 1) * rho) / (4 * pi * sinh(rho))
        mx = max(mx, abs(G(2, s, rho) / e2 - 1))
        # recursion d -> d+2
        for d in (1, 2, 3, 4, 5):
            r = -diff(lambda x: G(d, s, x), rho) / (2 * pi * sinh(rho))
            mx = max(mx, abs(G(d + 2, s + 1, rho) / r - 1))
print("(c) closed form for d=2 and recursion d->d+2, max relative error:", mp.nstr(mx, 3))
assert mx < mpf(10) ** (-12)

mp.dps = 30
print("(d) values at s with s-d/2+1 in {0,-1,...}: ",
      [mp.nstr(G(d, s, mpf(1)), 8) for d, s in ((4, mpf(1)), (6, mpf(1)), (6, mpf(2)), (8, mpf(1)), (5, mpf("0.5")))])

mx = mpf(0)
for d, s in ((3, mpc("0.4", "7.1")), (5, mpc("0.2", "-3.3")), (2, mpf("1.1"))):
    for (dx2, h, hw) in ((mpf("2.3"), mpf("0.04"), mpf("0.9")), (mpf("9.1"), mpf("1e-7"), mpf("0.3")), (mpf("0.0"), mpf("7.7"), mpf("0.5"))):
        N = dx2 + h ** 2 + hw ** 2
        rho = acosh(N / (2 * h * hw))
        lhs = h ** (-s) * G(d, s, rho)
        rhs = gamma(s) / (2 * pi ** (mpf(d) / 2)) * hw ** s * N ** (-s) * Freg(s / 2, (s + 1) / 2, s - mpf(d) / 2 + 1, 4 * h ** 2 * hw ** 2 / N ** 2)
        mx = max(mx, abs(lhs / rhs - 1))
print("(e) formula for h^(-s) G_s, max relative error:", mp.nstr(mx, 3))
assert mx < mpf(10) ** (-10)
print("DONE")

"""Special care (a): all inequalities of 4.4-4.11 with explicit constants derived in the audit, in logarithms.
For given B we look for the smallest m = 2^i, i >= B, such that ALL hold for eps = kappa^{1/80} and eps = kappa^{1/40}
(all quantities are monomials in eps, so the exponents are affine in log eps and the two ends suffice)."""
from math import log, pi, sqrt, log1p
from math import exp as _exp


def exp(x):
    return _exp(min(x, 700.0))  # avoids overflow; only used as a lower bound of huge quantities


L10 = log(10)
R = 1 / 16
a0 = 4.0 ** 8
K2 = 10.0  # bound of Upsilon'' (Upsilon' <= 1 is possible)


def check(B, m, x, verbose=False):
    lk = -m * log(B)  # log kappa
    le = x * lk
    Dst = 18 * B      # D_*
    beta = 46 * B     # beta_1 = 46
    lg = 0.1 * lk - (2 * B + 1) / 10 * log(B)
    lmu = lg + 14 * le
    le0 = beta * lk + 16 * le + 8 * lk
    lcs = Dst * lk
    lrho2 = log(24) + le0 + lmu / 2 - lcs
    r1 = pi / (16 * (B + 1))
    T = []
    def leq(name, lhs, rhs):  # lhs <= rhs in logs
        T.append((name, rhs - lhs))
    leq('mu >= kappa^1/2', lk / 2, lmu)
    leq('mu <= kappa^1/4', lmu, lk / 4)
    leq('eps0 bounds (lower)', (beta + 9) * lk, le0)
    leq('eps0 bounds (upper)', le0, (beta + 8) * lk)
    leq('(4.8) eps0 <= kappa^20', le0, 20 * lk)
    leq('(4.8) rho^2 <= kappa^20 c_*', lrho2, 20 * lk + lcs)
    leq('(4.8) eps0 sqrt mu <= rho^2', le0 + lmu / 2, lrho2)
    leq('beta >= 2D_*+20', 2 * Dst + 20, beta)
    leq('(W1) 2*4^8 eps0 <= 1/2', log(2 * a0) + le0, log(0.5))
    nk = sqrt(20 * (1 + B * B))
    lCB = 8 * (B + 1) * log(4) + log(1 + 4 * B * B * nk + 16 * B ** 4 * nk ** 2 + 3 * B * (4 * K2 + 16) * B ** 4)
    leq('(W2)', log(5 * m) + lCB + lg + (16 * B + 14) * le, lk / 100 + lmu)
    leq('(W3) W_L <= mu|Q|^2', log(64 * (B + 1) ** 2) + lk / 100, 0)
    leq('(W3) Hessian and D_x in 1.01R', log(5e7) + lmu, log(0.5 * R * R * 0.02))
    # (W4),(4.11)
    lw = lg + (16 * B + 14) * le + 8 * (B + 1) * (lk - log(4))
    leq('(4.11)', 2 * lcs, lw + log(4 / pi ** 2) - 10 * m * log(8 * (B + 1)))
    leq('kappa^46 bound', 46 * lk, -10 * m * log(8 * (B + 1)))
    leq('c_*^2 <= mu/(2*4^8)', 2 * lcs, lmu - log(2 * a0))
    leq('|grad C| <= kappa^2', lcs + log(r1), 2 * lk)
    CA = a0 * sqrt(20) * 4
    leq('Lemma 4.4: change of A', log(2 * CA) - lk + 2 * lk, log(1e-3))
    leq('Lemma 4.5: 2|zeta|^2 <= Delta', log(2 * (a0 * 2 * CA + a0 * sqrt(20) * 4 * 8) ** 2) + 2 * lmu + 2 * le0 - 2 * lk,
        lmu + le0 + log(1e-3 / a0))
    leq('Lemma 4.6: |Q| <= kappa^9', log(11) + lrho2 - lcs, 18 * lk)
    leq('Lemma 4.6: < r_1', log(11) + lrho2 - lcs, 2 * log(r1))
    leq('Lemma 4.6: q within 0.1', log(5.5) + lrho2, log(1.5e-3) + lmu / 2)
    D = 2 * Dst + 1
    leq('Lemma 4.7(a): length', log(2900) + lmu / 2, 0)
    leq('Lemma 4.7(a): kappa^-D >= 8 c_*^-2', log(8) - 2 * lcs, -D * lk)
    C5 = 3e5
    leq('Lemma 4.8: C_5', log(3.3e6) + lmu, log(7.2e-6 * C5 - 2 - 0.0016))
    c8 = 0.005 / (2 * sqrt(20) * C5)
    ln = log(c8) + lmu - lk  # log n (up to integer part)
    # 4^{-n} * 0.32 sqrt(mu)*4/2 and exp(-..) against 0.00025 eps0 sqrt mu
    n = exp(ln) - 1
    T.append(('Lemma 4.8: 4^-n', n * log(4) - (log(4) - log(0.00025) - le0)))
    T.append(('Lemma 4.8: exp(-c sqrt mu/kappa)', 2 * 3.9 * exp(lmu / 2 - lk) / (500 * R) - (log(4 * 0.05) - log(0.00025) - le0 - lmu / 2)))
    leq('Lemma 4.8: |2Y.Q|', log(2 * sqrt(20)) + 9 * lk, log(0.001))
    c4, c6 = 0.004, 0.027
    M1 = 3 * (D + 1 + beta + 12)
    ll = -M1 * lk
    ltar = le0 + lmu / 2
    leq('4.7(c): error <= rho^2', -(D + 1) * lk - ll / 3, lrho2)
    # negative powers of ell in Step 1
    terms = [log(4) - (D + 1) * lk - ll / 3, log(8 * sqrt(13)) - D * lk - 0.5 * (lk + ll), log(R * 13 * 0.4) - 2 * lk - ll]
    leq('Step 1: powers of ell', max(terms) + log(3), log(0.5 * c4) + ltar)
    leq('4.7(b) applicable', log(13) - lk - ll, 2 * D * lk)
    leq('M_1 >= 3D', 3 * D, M1)
    # delta_e <= pi c6 kappa eps0 sqrt mu : R*0.365*pi*c6 <= c4/2
    leq('Step 1: c_6', log(R * 0.365 * pi * c6), log(0.5 * c4))
    leq('Step 2: length <= rho/4', log(10 / (1.14e-4 * 0.5)) + lrho2 / 2 - lmu, log(0.25))
    leq('4.11: max h', (log(4 * 11 * 8) + lrho2) / 3, 6 * lk)
    leq('4.11: truncation', log(2) + 5 * lk, log(0.4))
    ok = all(v >= 0 for _, v in T)
    if verbose:
        for nme, v in T:
            print(f"    {nme:40s} margin (natural log) {v:12.2f}")
    return ok, min(T, key=lambda t: t[1])


for B in (2, 3, 4, 5, 8):
    first = None
    for i in range(max(B, 2), 40):
        m = 2 ** i
        try:
            r = [check(B, m, x) for x in (1 / 80, 1 / 40)]
        except OverflowError:
            r = [(True, None)] * 2 if first else [(False, None)] * 2
            break
        if all(a for a, _ in r):
            if first is None:
                first = m
        else:
            assert first is None, "not monotone"
    print(f"B={B}: all inequalities hold for m = {first} and all larger tested powers of 2")
print("details for B=2, m=2048, eps=kappa^(1/80):")
check(2, 2048, 1 / 80, True)

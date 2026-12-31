#!/usr/bin/env python3
"""Explicit (crude) values for all constants of Section 4 in the ORDER in which the text chooses them, and a check of every
condition 'for nu_* large' of 4.2-4.7 at N = nu_0 * 1, 2, 10, 1000 (logarithms base 2 / natural, no overflow).
Purpose: no circular choice, no condition with the wrong direction.  R = 1, D = 4."""
from mpmath import mp, mpf, log, e, exp, ceil, floor, pi
import itertools, math
mp.dps = 60
LN2 = log(mpf(2))


def lg2(x):
    return log(x) / LN2


def consts(d, R=1, D=4):
    KR = sum(1 for p in itertools.product(range(-R, R + 1), repeat=d) if sum(c * c for c in p) <= R * R)
    B2 = sum(1 for p in itertools.product(range(-2 * R, 2 * R + 1), repeat=d) if sum(c * c for c in p) <= 4 * R * R)
    # number of integer vectors on KR sites with l1 norm <= D
    nK = sum(1 for p in itertools.product(range(-D, D + 1), repeat=KR) if sum(map(abs, p)) <= D) if KR <= 5 else (2 * D + 1) ** KR
    return KR, B2, nK


out = []
for d in (1, 2, 3):
    R, D = 1, 4
    KR, B2, nK = consts(d)
    C3 = mpf(4 * B2 * nK)
    C4 = 1 + log(C3)
    for kappa in (mpf(1), mpf(1) / 20, mpf(1) / 1000):
        th = kappa / (500 * d)
        th1 = kappa / (200 * d)
        # entropy of k^f: times (e(2m+w)/w)^w, points C_a^w (1+2m/w)^{dw} with C_a=(4R+... )^d crude, values (2eDm/w)^w ; use w<=KR m
        # every factor is <= (Cm/w)^{a}: (e(2+KR) m/w), (Ca (1+2m/w)^d <= Ca (2+KR)^d (m/w)^d ... ), (2eD m/w)
        Ca = mpf(2 * (2 * R + 2 * R) + 1) ** d
        C6 = max(e * KR, e * (2 + KR), 2 * e * D, (Ca * mpf(2 + KR) ** d))
        # m/w >= 1/KR, so C6 m/w >= e if C6>=e KR ; exponent: 1 (times) + d+... + 1
        C6 = max(C6, e * KR) * 1
        C5 = mpf(d + 4)  # number of factors, each <= (C6 m/w)
        for tau in [mpf(1) / KR * mpf(10) ** k for k in range(0, 12)]:  # tau = m/w
            lhs = log(e * (2 * tau + 1)) + log(Ca) + d * log(1 + 2 * tau) + log(2 * e * D * tau + 1)
            assert lhs <= C5 * log(C6 * tau), (d, tau, lhs, C5 * log(C6 * tau))
        C7 = 1 + C5 * C6 / e
        # c1: solution of t log(C6/t) = th/C5 on (0,C6/e)
        lo, hi = mpf(10) ** (-40), C6 / e
        for _ in range(300):
            mid = (lo + hi) / 2
            if mid * log(C6 / mid) < th / C5:
                lo = mid
            else:
                hi = mid
        c1 = min(lo, mpf(1) / 2)
        rho = min(mpf(1) / (32 * d), kappa / 8 * c1 / (128 * d * C7 * KR * (1 + lg2(1 + R))))
        h = ceil(lg2(8 * C7 / th))
        C8 = log(C3) + 2 * LN2 + 3 + 6  # item 1: n 2^{2n} C3^n (..)^{..} <= e^{(log C3+2 log 2+3) n}; items 2-5: e^{6n}
        c0 = min(mpf(1) / (32 * d), th1 * rho / (8 * h * (C8 + 3)))
        assert 2 * th1 * rho / (15 * c0 * h) >= C8 + 3

        def conditions(N):
            """all conditions at N_i = N (N >= nu_*); returns list of failed ones"""
            bad = []

            def ck(name, cond):
                if not cond:
                    bad.append(name)
            nu_hi = (1 + rho) * N + 1
            l2rho = N / (8 * d)  # log2 rho_i
            ck('rho N>=1', rho * N >= 1)
            ck('rho_i>=8R', l2rho >= 3 + lg2(mpf(R)))
            # near sites <= (7 rho_i)^d
            l2sites = d * (lg2(mpf(7)) + l2rho)
            # log2 of ln(number of k-k^f) at nu=N and compare with 1/4 2^{nu/4}
            ck('k-kf', l2sites + lg2((N + 1 + lg2(mpf(2 * D + 1)) + 1) * LN2) <= -2 + N / 4)
            # varpi_i <= theta
            Cc = mpf(8) ** d * 2 * e
            ck('varpi', 2 + lg2(mpf(R)) - l2rho + lg2(1 + log(Cc) + (d + 1) * l2rho * LN2) <= lg2(th))
            ck('2^{nu/4}<=th 2^{(1-c0)nu}', N / 4 <= lg2(th) + (1 - c0) * N)
            ck('c0 N>=4', c0 * N >= 4)
            # sum over nu>=N of C 4^nu exp(-3/4 2^{nu/4}) <= exp(-1/2 2^{N/4}): enough (nu+1) terms with 1/4 2^{nu/4} >= 2 nu ln2 + C
            ck('sum nu', N / 4 - 2 >= lg2(4 * N * LN2 + 50))
            for l2n in ((1 - c0) * N, N, (1 + rho) * N + 1):  # log2 n
                l2I = min(2 + l2n - (1 - c0) * N, 3 + (rho + c0) * N)  # log2 #I (4.14)
                l2e = 4 - (1 - 2 * c0) * N + l2n
                l2c = max(mpf(0), 2 + lg2(mpf(R)) + l2n - l2rho)
                ck('item2', l2e + lg2((l2n + 1) * LN2) <= l2n)
                ck('item3a', l2c + l2I <= l2n)
                ck('item3b', l2e + l2I <= l2n)
                ck('item4', l2sites + lg2((2 * N + lg2(mpf(2 * D + 1)) + 1) * LN2) + l2I <= l2n)
                ck('item5', lg2(log(3 * C7) + 2 * N * LN2) + l2I <= l2n)
                ck('(2e)^#I', l2I + lg2(log(2 * e)) <= l2n)
                # item 1 position factor (C rho^d)^{4Rn/rho} <= e^n, number c <= n <= e^n
                ck('item1', 2 + lg2(mpf(R)) - l2rho + lg2(log(mpf(8) ** d) + d * l2rho * LN2) <= 0)
            # sum_{nu>=N} 2 C7 2^{-c0 nu} <= 1
            ck('nonserious', lg2(2 * C7) - c0 * N - lg2(1 - mpf(2) ** (-c0)) <= 0)
            return bad
        N = mpf(10)
        while conditions(N):
            N *= 2
        for f in (1, 2, 10, 1000, 10 ** 6):
            assert not conditions(N * f), conditions(N * f)
        out.append((d, mp.nstr(kappa, 3), mp.nstr(C3, 3), mp.nstr(C7, 4), mp.nstr(c1, 3), mp.nstr(rho, 3), int(h), mp.nstr(C8, 4), mp.nstr(c0, 3), mp.nstr(N, 3)))
print('d kappa C3 C7 c1 varrho h C8 c0 nu_0')
for r in out:
    print(*r)

# (4.2): exact minors and a Monte Carlo comparison
import random
import numpy as np
rng = np.random.default_rng(3)
worst = 0
for _ in range(60):
    m = int(rng.integers(1, 4))
    n = int(rng.integers(m, 6))
    while True:
        K = rng.integers(-3, 4, size=(m, n))
        if np.linalg.matrix_rank(K) == m:
            break
    dl = rng.uniform(0.02, 0.3, size=m)
    om = rng.random((400000, n))
    pr = np.mean(np.all(np.abs(om @ K.T) <= dl, axis=1))
    worst = max(worst, pr / np.prod(2 * dl))
print('(4.2): max of P/prod(2 delta) in 60 random cases:', round(float(worst), 3))

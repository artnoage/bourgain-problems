"""Test 6 (high precision, log scale): all size conditions of the second derivation of Theorem 2 (Section 4 of the report),
for L = log(1/mu) on a grid from 10^3 to 10^60, and for several (D, p, C_*, g, alpha, lambda, nu).
Printed: the largest L on the grid at which some condition fails, and which ones fail there.
Quantities like mu, T, theta are represented by their logarithms.
"""
from mpmath import mp, mpf, log, floor, ceil, exp, sqrt

mp.dps = 260


def lse(*xs):                                     # log(sum exp)
    m = max(xs)
    return m + log(sum(exp(x - m) if x - m > -10 ** 6 else mpf(0) for x in xs))


def check(L, D, p, Cs, g, al, lam, nu):
    L, g, al = mpf(L), mpf(g), mpf(al)
    c0 = min(mpf(1), (mpf(1) / (36 * Cs)) ** (mpf(D) / (D + 1)) / (4 * p))
    K = floor(c0 * (L / log(L) ** 2) ** (mpf(D) / (D + 1)))
    if K < 1:
        return ['K>=3']
    m = 2 * p * K + 2
    lth = -(K + 2) * L                            # log theta
    r = ceil(2 / g * (-lth))
    R = 8 * (K + 1) * r
    n, n1 = (2 * R + 1) ** D, (2 * R + 3) ** D
    a = 5 / al
    lT = K * L / 4                                # T = mu^{-K/4}
    lkap = -L / 4
    e1 = mpf(1) + mpf(1) / D
    lG = log(2 * (p * K + 1)) + (p + 1) * log(n) + log(abs(lam)) + p * (log(n1) - L) - lkap
    C2 = 4 + 8 * (p + 1) + 16 * (p + 1) * sqrt(mpf(2 * D))
    ld = lse(log(2) + (1 + a) * log(n) + (K + 1) * lG, log(C2 * K) + (1.5 + a) * log(n) + lth)
    lCU = log(4) + (1 + a) * log(n)
    lA3 = 1 + log(2 * D) + D * log(2 * R + 3)
    leta = -(log(4) + lCU + lA3)
    lZ0 = log(3 * L) - leta + log(2)              # Z_0 = ceil(3L/eta) <= 6L/eta
    lN0 = 2 * lT - log(4 * 5 ** D)                # N_0 >= T^2/(4 5^D) if R+1+L^6 <= T^2/4
    lvol = D * lse(log(4 * 5 ** D) + lZ0, log(2 * L ** 6 + 1))
    bad = []
    t = lambda name, c: bad.append(name) if not c else None
    t('K>=3', K >= 3)
    t('(16/g)K^2L<=R<=(40/g)K^2L<=L^3', 16 / g * K ** 2 * L <= R <= 40 / g * K ** 2 * L <= L ** 3)
    t('kappa ok', Cs * m ** e1 * log(R) ** 2 <= L / 4)
    t('R ok', R >= Cs * m ** e1 * log(R))
    t('centres', (2 * K + 1) * r <= R / 2 and R >= (2 * K + 2) * r)
    # p_0 <= R^{-2D} + 6 C_1 n^{-3} + C_loc n^4 theta^2 with C_1 = C_loc = 100
    t('p0', lse(-2 * D * log(R), log(600) - 3 * log(n), log(100) + 4 * log(n) + 2 * lth) <= -1.5 * D * log(R))
    t('Gamma<=mu^{1/2}', lG <= -L / 2)
    t('delta<=mu^{K/2}', ld <= -K * L / 2)
    t('v T<=1', log(2) + lA3 + ld + lT <= 0)
    t('L^6', (ceil(L ** 2) + 3) * (2 * R + 1) <= L ** 6)
    t('sum over scales', D * (4 * lT + log(3)) - L ** 2 <= -100 * lT)
    t('shell', log((1 + 4 * D) * nu) - lT < -2 * L)
    t('X<=T^4', log(4) + log(2) + log(2) + 3 * lT <= 4 * lT)
    t('N0', lse(log(R + 1), 6 * log(L)) <= 2 * lT - log(4) and lZ0 <= lN0)
    t('eta', leta + log(D * (R + 1) + 1) <= 0)
    t('tail', 1 + log(nu) - 3 * L <= -L - log(10))
    t('contradiction', -L - log(5) - lvol > -2 * L)
    return bad


grid = [mpf(10) ** (mpf(k) / 4) for k in range(12, 241)]
print('(D,p,C_*,g,alpha,lambda,nu): last L on the grid with a failure; what fails there')
for D in (2, 3, 10):
    for p in (1, 3):
        for (Cs, g, al, lam, nu) in ((1, 1, 1, 1, 1), (50, '0.1', '0.3', 1000, 1000)):
            last, what = None, None
            for L in grid:
                b = check(L, D, p, Cs, g, al, lam, nu)
                if b:
                    last, what = L, b
            print((D, p, Cs, float(g), float(al), lam, nu), mp.nstr(last, 3), what)

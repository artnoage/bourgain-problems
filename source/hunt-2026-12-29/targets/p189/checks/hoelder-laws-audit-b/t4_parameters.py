"""Test 4: the inequalities (4.2), the conditions of [G, Lemma 10] and (5.1) for sample constants, in logarithmic form.
All quantities are written with L = log(1/mu) (or log(1/s)); 'first' is the first power of ten 10^k for L from which
all inequalities hold up to L = 10^400.  A sanity check of signs and exponents, no proof."""
from mpmath import mp, mpf, log, sqrt, floor, ceil

mp.dps = 460


def params(L, p, D, al, g, Cs, compact):
    c0 = sqrt(min(1 / (256 * p ** 2 * Cs), g / 200))
    K = floor(c0 * sqrt(L / log(L))) if compact else floor(c0 * sqrt(L) / log(L))
    return c0, K


def check_max(L, p, D, al, g, Cs, compact):
    c0, K = params(L, p, D, al, g, Cs, compact)
    if K < 9:
        return False, 'K<9'
    m = 2 * p * K + 2
    lth = K * ceil(log(L)) * L                       # log 1/theta
    r = ceil(2 / g * lth)
    R = 8 * (K + 1) * r
    lR = log(R)
    lg0 = 10 * D / al * lR                           # log 1/gamma_0
    ell = 40 * R * ceil(L ** 2)
    logT = K * L / 4 - log(mpf(8))
    n = (2 * ell + 1) ** D
    c = {
        'L/4<=R<=L^2/10': L / 4 <= R <= L ** 2 / 10,
        'logR<=2logL': lR <= 2 * log(L),
        'l/8+2r+R+2<=L^4': ell / 8 + 2 * r + R + 2 <= L ** 4,
        'C m^2 logR^(1,2)<=L/4': Cs * m ** 2 * (lR if compact else lR ** 2) <= L / 4,
        'R>=C m^2 logR': R >= Cs * m ** 2 * lR,
        'n<=mu^-1/(32(p+1))': log(n) <= L / (32 * (p + 1)),
        '12Dmn theta<=min(kappa,gamma0)': log(12 * D * m * n) - lth <= -max(L / 4, lg0),
        'gamma0>=L^(-20D/al)': lg0 <= 20 * D / al * log(L),
        'last inequality of Lemma 10': K * ceil(log(L)) - K / 4 - mpf(1) / 16 > p + mpf(1) / 2,
        'q>=L^2 in Lemma 9(ii)': floor(ell / (8 * (2 * R + 1))) >= L ** 2,
        'ell<=8L^4': ell <= 8 * L ** 4,
        'log T<=L^(3/2)': logT <= L ** mpf('1.5'),
        'P(B_j)<=T^-3': 4 * D * logT + max(4 * D * log(ell) - 2 * lth, -L ** 2) + log(mpf(10) ** 6) <= -3 * logT,
        'ell<=L_0/2': log(ell) <= 2 * logT - log(mpf(2)),
        'mu^2 T large': logT - 2 * L > log(mpf(10) ** 6),
    }
    bad = [k for k, v in c.items() if not v]
    return not bad, bad


def check_mom(L, p, D, al, g, Cs, compact):
    c0, K = params(L, p, D, al, g, Cs, compact)
    if K < 6:
        return False, 'K<6'
    m = 2 * p * K + 2
    a = 5 / al
    lth = (K + 2) * L
    r = ceil(2 / g * lth)
    R = 8 * (K + 1) * r
    n = (2 * R + 1) ** D
    n1 = (2 * R + 3) ** D
    lR = log(R)
    CU = 4 * n ** (1 + a)
    A3 = 2 * mp.e * D * (2 * R + 3) ** D
    lGamma = log(2 * (p * K + 1)) + (p + 1) * log(n) + p * log(n1) - (p - mpf(1) / 4) * L
    ldelta = max(log(2 * n ** (1 + a)) + (K + 1) * lGamma, log(100 * K * n ** (mpf(3) / 2 + a)) - lth) + log(mpf(2))
    Theta = L ** mpf('1.5') / (sqrt(log(L)) if compact else log(L))
    p0 = 6 * mpf(n) ** (-3) + R ** (-2 * D) + mp.exp(4 * log(n) - 2 * lth)
    c = {
        'R<=L^2, R>=L': L <= R <= L ** 2,
        'R>=(2K+2)r, (2K+1)r<=R/2': R >= (2 * K + 2) * r and (2 * K + 1) * r <= R / 2,
        'C m^2 logR^(1,2)<=L/4': Cs * m ** 2 * (lR if compact else lR ** 2) <= L / 4,
        'p0<=R^(-3D/2)': p0 <= mpf(R) ** (-mpf(3) * D / 2),
        '(6R+3)^D p0 small': (6 * R + 3) ** D * p0 <= mpf(10) ** (-3),
        'Gamma<=s^(p/2)<=1/2': lGamma <= -p * L / 2 <= -log(mpf(2)),
        '2*5^D(2D(R+1)+2A3CU)<=L^((2a+5)D)': log(2 * 5 ** D * (2 * D * (R + 1) + 2 * A3 * CU)) <= (2 * a + 5) * D * log(L),
        '2*5^D A3 delta<=s^(K/2)': log(2 * 5 ** D * A3) + ldelta <= -K * L / 2,
        'K L>=(c0/2) Theta': K * L >= c0 / 2 * Theta,
    }
    bad = [k for k, v in c.items() if not v]
    return not bad, bad


if __name__ == '__main__':
    for compact in [False, True]:
        for (p, D, al, g, Cs) in [(1, 1, mpf(1), mpf('0.5'), mpf(10)), (1, 2, log(mpf(2)) / log(mpf(3)), mpf('0.1'), mpf(100)),
                                  (3, 3, mpf('0.1'), mpf('0.01'), mpf(1000))]:
            for name, f in [('Section 4', check_max), ('Section 5', check_mom)]:
                first, last_bad = None, None
                for k in range(1, 401):
                    ok, bad = f(mpf(10) ** k, p, D, al, g, Cs, compact)
                    if not ok:
                        first, last_bad = None, (k, bad)
                    elif first is None:
                        first = k
                print('compact=%-5s p=%d D=%d alpha=%.3f g=%.2f C*=%d  %s: all inequalities hold for L=10^k, k=%s..400;  last failure: %s'
                      % (compact, p, D, float(al), float(g), int(Cs), name, first, last_bad), flush=True)

"""Illustration (not a proof) for Section 4: every inequality between the parameters that is used in
[G, Sections 5-8] and [M, Sections 1-5] is evaluated on a logarithmic scale for the new parameters
(4.1) and (4.3) of the note, D = 1.  The unspecified constants C are replaced by the sample values below.
The script reports, for each (p, C_*, g), the inequalities that fail at each L.  They all have to hold for large L.
"""
from mpmath import mp, mpf, log, floor, ceil, sqrt, exp

mp.dps = 200   # needed: for L = 1e60 the two sides of (4.3) differ only by a relative amount of about 1/K
CC = mpf(1000)        # stands for the constants C
lam, nu = mpf(5), mpf(3)   # lambda_*, nu_* in Lemma 10
Cloc = mpf(1000)


PW = 2                # power of log L in K = c_0 L/(log L)^PW; PW = 1 is the negative control


def par_G(L, p, Cs, g):
    c0 = 1 / (48 * mpf(p) * Cs)
    K = floor(c0 * L / log(L) ** PW)
    P = dict(L=L, c0=c0, K=K, m=2 * p * K + 2, lk=-L / 4, lth=-K * ceil(log(L)) * L)
    P['r'] = ceil(2 / g * (-P['lth']))
    P['R'] = 8 * (K + 1) * P['r']
    P['lg0'] = -10 * log(P['R'])
    P['ell'] = 40 * P['R'] * ceil(L ** 2)
    P['lT'] = K * L / 4 - log(mpf(8))
    return P


def checks_G(L, p, Cs, g):
    P = par_G(L, p, Cs, g)
    K, m, lk, lth, r, R, lg0, ell, lT, c0 = (P[x] for x in ('K', 'm', 'lk', 'lth', 'r', 'R', 'lg0', 'ell', 'lT', 'c0'))
    out = {}
    if K < 1:
        return {'K>=1': False}
    lnmax = L / (32 * (p + 1))
    out['K>=9'] = K >= 9
    out['m<=4pK<=L'] = m <= 4 * p * K <= L
    out['log R<=3 log L'] = log(R) <= 3 * log(L)
    out['(4.2) R'] = L / 4 <= R <= L ** 3 / 10
    out['(4.2) ell/8+2r+R+2<=L^5'] = ell / 8 + 2 * r + R + 2 <= L ** 5
    out['(4.2) C_* m log m log R<=L/4'] = Cs * m * log(m) * log(R) <= L / 4
    out['L6/L8 R-2Kr>=r, R-r>=r'] = R - 2 * K * r >= r and R - r >= r
    out['L6 (2K+1)r<=R/2'] = (2 * K + 1) * r <= R / 2
    out['L6 12mn theta<=min(kappa,gamma0)'] = log(12 * m) + lnmax + lth <= min(lk, lg0)
    out['L7 ell>=8(2R+1)'] = ell >= 8 * (2 * R + 1)
    out['L9(i) G1'] = log(CC * (2 * R + 1) ** 2) - 10 * log(R) <= -5 * log(R)
    out['L9(ii) q>=L^2'] = floor(ell / (8 * (2 * R + 1))) >= L ** 2
    out['L9(ii) L^2<=16R^2'] = L ** 2 <= 16 * R ** 2
    out['L9(ii) (ell+1)p0<=1/e'] = log((ell + 1) * 2) - 5 * log(R) <= -1
    out['L9(iii) e^{-gr}<=theta^2'] = g * r >= -2 * lth
    lvarpi = log(4 * (p * K + 1) * lam) + (2 * p + 1) * lnmax - p * L - lk
    out['L10 n mu<=1'] = lnmax <= L
    out['L10 varpi<=mu^{p-3/8}<=1/2'] = lvarpi <= -(p - mpf(3) / 8) * L <= -log(mpf(2))
    out['L10 4n^2 mu varpi'] = log(mpf(4)) + 2 * lnmax - L + lvarpi <= -log(mpf(12)) - (p + mpf(1) / 2) * L
    out['L10 T*2 lam n^{p+3} mu varpi^K'] = lT + log(2 * lam) + (p + 3) * lnmax - L + K * lvarpi <= -log(mpf(12)) - (p + mpf(1) / 2) * L
    out['L10 T*C*K n^{p+3} theta'] = lT + log(CC * (1 + lam) * (1 + nu) * K) + (p + 3) * lnmax + lth <= -log(mpf(12)) - (p + mpf(1) / 2) * L
    # 7.2, with mu_j = 2^{-j}: consecutive scales
    P2 = par_G(L + log(mpf(2)), p, Cs, g)
    out['7.2 K_j non-decreasing'] = P2['K'] >= K
    out['7.2 T_{j+1}>=2T_j'] = P2['lT'] >= lT + log(mpf(2))
    out['7.4 T_{j+1}<=T_j^2'] = P2['lT'] <= 2 * lT
    out['7.2 T>=mu^{-2}'] = lT >= 2 * L
    for q in (1, 5):
        a = log(CC) + 4 * lT + mpf(5) / 2 * log(ell) + lth
        b = log(CC) + 4 * lT - L ** 2
        out['7.2 (7.3) q=%d' % q] = max(a, b) + log(mpf(2)) <= -q * lT and -q * lT <= -L
    ln = log(2 * ell + 1)
    out['7.3 20 nu/T<mu^2'] = log(20 * nu) - lT <= -2 * L
    out['7.3 ell<=T^2/2'] = log(ell) <= 2 * lT - log(mpf(2))
    out['7.3 r+1<=T^4'] = log(r + 1) <= 4 * lT
    out['7.3 r+2+ell/8+R<=ell'] = r + 2 + ell / 8 + R <= ell
    out['7.3 n<=mu^{-1/(32(p+1))}'] = ln <= lnmax
    out['7.3 n mu<=1/8'] = ln - L <= -log(mpf(8))
    out['7.3 theta (n nu)^{1/2}'] = lth + (ln + log(nu)) / 2 <= log(1 - 1 / sqrt(mpf(2))) - L / 2
    # 8.1 (c small)
    c = min(mpf(1) / (100 * (p + 1)), c0 / 100)
    ln8 = log(2 * exp(c * L) + 2 * ell + 1) if c * L < 10 ** 6 else log(mpf(3)) + c * L
    lTs = c * L ** 2 / log(L) ** 2
    out['8.1 n'] = ln8 <= lnmax
    out['8.1 probability'] = max(log(2 * Cloc) + mpf(5) / 2 * ln8 + lth, log(mpf(2)) + ln8 - L ** 2) <= -lTs
    out['8.1 6 n^{3/2} theta<=3/4 mu^{p+1/2}'] = log(mpf(8)) + mpf(3) / 2 * ln8 + lth <= -(p + mpf(1) / 2) * L
    out['8.1 W<=L^5'] = floor(ell / 8) + 2 * r + 1 <= L ** 5
    out['8.1 eps*T(s)<=T'] = log(mpf(10)) + lTs <= lT
    return out


def checks_M(L, p, Cs, g):
    c0 = 1 / (48 * mpf(p) * Cs)
    K = floor(c0 * L / log(L) ** PW)
    if K < 1:
        return {'K>=1': False}
    m = 2 * p * K + 2
    lth = -(K + 2) * L
    r = ceil(2 / g * (-lth))
    R = 8 * (K + 1) * r
    n, n1 = 2 * R + 1, 2 * R + 3
    out = {}
    out['K>=3'] = K >= 3
    out['(4.3) R>=(2K+2)r'] = R >= (2 * K + 2) * r
    out['(4.3) (2K+1)r<=R/2'] = (2 * K + 1) * r <= R / 2
    out['(4.3) 16K^2L/g<=R<=40K^2L/g<=L^3'] = 16 * K ** 2 * L / g <= R <= 40 * K ** 2 * L / g and R <= L ** 3
    out['(4.3) R>=L/4>=C_* m log m log R'] = R >= L / 4 >= Cs * m * log(m) * log(R)
    p0 = CC * R ** (-2) + exp(max(log(CC) + mpf(5) / 2 * log(n) + lth, -mpf(10) ** 6))
    out['(4.3) p0<=R^{-3/2}'] = p0 <= R ** (-mpf(3) / 2)
    pD = (exp(-mpf(2)) / 4) ** 14
    out['L2 (6R+3)p0<=p_D'] = (6 * R + 3) * p0 <= pD
    lG = log(2 * (p * K + 1)) + (p + 1) * log(n) + p * log(n1) - (p - mpf(1) / 4) * L
    out['(4.2) Gamma<=s^{p/2}<=1/2'] = lG <= -mpf(p) / 2 * L <= -log(mpf(2))
    A3 = 2 * exp(mpf(1)) * n1
    CU = 4 * n ** 5
    ldel = max(log(4 * n ** 5) - (K + 1) * L / 2, log(2 * CC * K) + mpf(11) / 2 * log(n) + lth)
    out['(4.6) 10 A3 delta<=s^{K/2}'] = log(10 * A3) + ldel <= -K * L / 2
    out['(4.6) s^{K/2}<=v_c, c=c0/4'] = K * L / 2 >= c0 / 4 * L ** 2 / log(L) ** 2
    out['(4.5) C R^6<=L^19'] = 10 * (2 * (R + 1) + 2 * A3 * CU) <= L ** 19
    out['4.3 X_*<=L^6'] = (ceil(4 * L ** 2) + 3) * (2 * R + 1) <= L ** 6
    out['5 1/eta<=L^19'] = 4 * CU * A3 <= L ** 19 and 10 * (R + 1) <= L ** 19
    i = L / log(mpf(2))
    out['4.4 2R_i+1<=3i^3'] = 2 * R + 1 <= 3 * i ** 3
    return out


for p in (1, 2, 5):
    for Cs in (mpf(1), mpf(20)):
        for g in (mpf('0.05'), mpf(1)):
            print('p=%d C_*=%s g=%s' % (p, mp.nstr(Cs, 3), mp.nstr(g, 3)))
            for e in (4, 5, 6, 8, 10, 14, 20, 30, 60):
                L = mpf(10) ** e
                a, b = checks_G(L, p, Cs, g), checks_M(L, p, Cs, g)
                fa = [k for k, v in a.items() if not v]
                fb = [k for k, v in b.items() if not v]
                print('   L=1e%-3d [G]: %2d/%2d ok %s | [M]: %2d/%2d ok %s' % (
                    e, len(a) - len(fa), len(a), 'fails: ' + '; '.join(fa) if fa else '',
                    len(b) - len(fb), len(b), 'fails: ' + '; '.join(fb) if fb else ''))

print('negative control: K = c_0 L/log L (one power of log L too large)')
PW = 1
for e in (14, 30):
    L = mpf(10) ** e
    print('   L=1e%d' % e, [k for k, v in checks_G(L, 1, mpf(1), mpf(1)).items() if not v], [k for k, v in checks_M(L, 1, mpf(1), mpf(1)).items() if not v])

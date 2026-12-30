"""Parameters (7.1)-(7.2) and all "small mu" inequalities used in Lemmas 9, 10, 11, Section 7.4 and Theorem B.

Everything is written with logarithms; L = log(1/mu) runs over a grid up to 1e60 (integers K, r, R, l are exact integers).
For every inequality the script prints the largest grid value of L at which it is violated, so "holds for small mu" can be read off.
Unspecified constants (B, rho_0, C_loc, lambda_*, nu_*, eps) get explicit, rather bad values.
"""
import itertools, math, sys
from mpmath import mp, mpf, log, ceil, floor, sqrt, exp

mp.dps = 80

B, RHO0, CLOC = mpf(5), mpf(10), mpf(1000)
LAM, NU = mpf(1000), mpf(1000)
EPS = mpf(1) / 1000


def params(L, p, D, g, Cs):
    lL = log(L)
    c0sq = min(1 / (128 * mpf(p) ** 2 * Cs), g / 200)
    K = floor(sqrt(c0sq * L / lL))
    d = {}
    d['c0'] = sqrt(c0sq)
    d['K'] = K
    if K < 1:
        return d
    d['m'] = 2 * p * K + 2
    d['lk'] = -L / 4                       # log kappa
    d['lth'] = -K * ceil(lL) * L           # log theta
    d['r'] = ceil(2 / g * (-d['lth']))
    d['R'] = 8 * (K + 1) * d['r']
    d['lg0'] = -10 * D * log(d['R'])       # log gamma_0
    d['l'] = 40 * d['R'] * ceil(L ** 2)
    d['lT'] = K * L / 4 - log(mpf(8))
    d['lnmax'] = L / (32 * (p + 1))        # log of the largest n allowed in Lemma 10
    return d


def lse(*a):
    m = max(a)
    return m + log(sum(exp(x - m) for x in a))


def checks(L, p, D, g, Cs):
    P = params(L, p, D, g, Cs)
    K = P['K']
    out = {}
    out['K>=9'] = K >= 9
    if K < 1:
        return out
    m, lk, lth, r, R, lg0, l, lT, ln = (P[k] for k in ['m', 'lk', 'lth', 'r', 'R', 'lg0', 'l', 'lT', 'lnmax'])
    lL = log(L)
    out['7.2a L/4<=R'] = L / 4 <= R
    out['7.2b R<=L^2/10'] = R <= L ** 2 / 10
    out['7.2c l/8+2r+R+2<=L^4'] = l / 8 + 2 * r + R + 2 <= L ** 4
    out['7.2d C*m^2 log R<=L/4'] = Cs * m ** 2 * log(R) <= L / 4
    # Lemma 9
    out['9i Prop2: R>=C*m^2 log R'] = R >= Cs * m ** 2 * log(R)
    out['9i Prop2: kappa<=R^(-C*m^2)'] = lk <= -Cs * m ** 2 * log(R)
    C26 = (4 * (B + 2 * D) + 6) * RHO0 ** 2
    out['9i G1'] = log(C26) + 2 * D * log(2 * R + 1) + lg0 <= -5 * D * log(R)
    q = floor(l / (8 * (2 * R + 1)))
    out['9ii q>=L^2'] = q >= L ** 2
    out['9ii l>=8(2R+1)'] = l >= 8 * (2 * R + 1)
    out['9ii (l+1)^D p0<=1/e'] = D * log(l + 1) + log(mpf(2)) - 5 * D * log(R) <= -1
    out['9iii e^{-gr}<=theta^2'] = -g * r <= 2 * lth * (1 - mpf(10) ** -60)
    # Lemma 6 hypothesis inside Lemma 10, with the largest n
    out['L6 hyp'] = log(12 * D * m) + ln + lth <= min(lk, lg0)
    # Lemma 10
    lw = log(4 * (p * K + 1) * LAM) + (2 * p + 1) * ln - p * L - lk
    out['10 w<=mu^{p-3/8}'] = lw <= -(p - mpf(3) / 8) * L
    out['10 w<=1/2'] = lw <= -log(mpf(2))
    target = -log(mpf(12)) - (p + mpf(1) / 2) * L
    out['10 first'] = log(mpf(4)) + 2 * ln - L + lw <= target
    out['10 second'] = lT + log(2 * LAM) + (p + 3) * ln - L + K * lw <= target
    C2 = 4 * (p + 1) + 2 * (p + 1) * (2 * p + 2) + 2 * (p + 1) * sqrt(mpf(2 * D)) + 2 * sqrt(mpf(2 * D))
    out['10 third'] = lT + log(C2 * (1 + LAM) * (1 + NU) * K) + (p + 3) * ln + lth <= target
    # Lemma 11
    lnbox = D * log(2 * l + 1)
    out['11 n<=mu^{-1/(32(p+1))}'] = lnbox <= ln
    # X <= (2 ceil(T)+1) ceil(T^2) <= T^4:   (2T+3)(T^2+1) <= T^4
    out['11 X<=T^4'] = lse(log(mpf(2)) + 3 * lT, log(mpf(3)) + 2 * lT, log(mpf(2)) + lT, log(mpf(3))) <= 4 * lT
    out['11 l<=L0/2'] = log(l) <= 2 * lT - log(mpf(2))
    out['11 (7.5)'] = log(4 * (1 + 4 * D) * NU) - lT < -2 * L
    out['11 box fits'] = r + 2 + floor(l / 8) + R <= l
    out['11 |y0|<=2T^4'] = log(r + 1) <= 4 * lT
    out['11 n mu^2<=mu/8'] = lnbox - 2 * L <= -L - log(mpf(8))
    out['11 theta (n nu)^{1/2}'] = lth + (lnbox + log(NU)) / 2 <= log(1 - 1 / sqrt(mpf(2))) - L / 2
    # (7.3) with q=10
    qq = 10
    lp1 = D * log(mpf(3)) + 4 * D * lT + log(CLOC) + mpf(5) / 2 * D * log(2 * l + 1) + lth
    lp2 = D * log(mpf(5)) + 4 * D * lT - L ** 2
    out['7.3 q=10'] = lse(lp1, lp2) <= -qq * lT
    P2 = params(L + log(mpf(2)), p, D, g, Cs)
    out['T_{j+1}>=2T_j'] = P2['lT'] >= lT + log(mpf(2))
    out['T_{j+1}<=T_j^2'] = P2['lT'] <= 2 * lT
    out['T_j>=mu_j^-2'] = lT >= 2 * L
    # Theorem B: c0 as above; c := small
    c = min(1 / (65 * mpf(D) * (p + 1)), P['c0'] / 16)
    lnB = D * lse(log(mpf(2)) + c * L, log(2 * l + 1))
    out['B n'] = lnB <= ln
    lcalT = c * L ** 1.5 / sqrt(lL)
    out['B prob'] = lse(log(CLOC) + mpf(5) / 2 * lnB + lth, lnB - L ** 2) <= -lcalT
    out['B 6 n delta0'] = log(mpf(6)) + mpf(3) / 2 * lnB + lth <= log(mpf(3) / 4) - (p + mpf(1) / 2) * L
    out['B W'] = floor(l / 8) + 2 * r + 1 <= L ** 4
    out['B eps*calT<=T'] = log(EPS) + lcalT <= lT
    out['B eps=1000'] = log(1 / EPS) + lcalT <= lT
    # Section 7.4: log T_{j-1} >= j
    P0 = params(L - log(mpf(2)), p, D, g, Cs)
    out['7.4 log T_{j-1}>=j'] = P0.get('lT', mpf(-1)) >= L / log(mpf(2))
    return out


def main():
    worst = {}
    grid = [mpf(10) ** (mpf(k) / 8) for k in range(8, 8 * 60 + 1)]
    for p, D, g, Cs in itertools.product([1, 2, 5, 50], [1, 2, 3], [mpf(1), mpf(1) / 10, mpf(1) / 1000], [mpf(1), mpf(10) ** 3, mpf(10) ** 6]):
        last = {}
        K9 = None
        for L in grid:
            o = checks(L, p, D, g, Cs)
            for k, v in o.items():
                if not v:
                    last[k] = L
            if o['K>=9'] and K9 is None:
                K9 = L
        for k in o:
            if k in last:
                rel = last[k] / K9
                if k not in worst or rel > worst[k][0]:
                    worst[k] = (rel, last[k], (p, D, float(g), float(Cs)))
            else:
                worst.setdefault(k, (mpf(0), mpf(0), None))
    print("inequality | largest violated L relative to the first L with K>=9 | that L | (p,D,g,C*)")
    for k, (rel, L, w) in worst.items():
        print(f"{k:32s} | {float(rel):.3g} | {float(L):.3g} | {w}")


if __name__ == '__main__':
    main()

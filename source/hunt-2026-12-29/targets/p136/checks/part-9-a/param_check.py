#!/usr/bin/env python3
"""Audit 1 of Part 9: all inequalities between the parameters used in 51.1, 51.3 and 51.4, in logarithmic form, l = log(1/eps) up to 1e600,
with a generous number CC in the place of the absolute constants C of (51.6), (51.7), (A3').  For each kappa: the smallest exponent x on the grid
such that everything holds for all l = 10^y, y >= x.  Floating point with 800 digits; an illustration of the asymptotics, not a proof."""
from mpmath import mp, mpf, log, ceil, pi, sqrt
mp.dps = 800
c1 = mpf(160)**-4; c2 = mpf(10)**-4*c1; cs = mpf(10)**-9*c1*c2**2; CC = mpf(10)**8; L2 = log(2)

def conditions(l, kap):
    lk, ll = log(mpf(kap)), log(l); lam = log(l + 1)/L2; lr = -L2*lam**2/8; be = 64*sqrt(l + 1); N0 = log(mpf(1536))
    lu = -l - N0 + 3*be*(lk + lr); lw = -l - N0 + 5*be*(lk + lr); lL = 5*be*(log(mpf(9)) - lk - lr)
    q = (-log(cs) + 20*ll + 2*lL - lw/2)/L2; m = max(1, int(ceil(q))); K = mpf(m + 2); lK = log(K); C = sqrt(K); lKc = lK*5/4
    c = {}
    c["(51.2) K<=l"] = K <= l
    c["(51.2) beta_j<=beta (j<=m+1)"] = 64*sqrt(K) <= be
    c["(51.2) rho_j>=rho (j<=m+1)"] = -L2*(lK/L2)**2/8 >= lr
    c["(51.2) c_j<=C"] = sqrt(K) <= C
    big = 2*log(be) + lK + lL + lu - 2*lr
    c["(51.2) beta^2 K Lambda u rho^-2<=eps^1/2"] = big <= -l/2
    c["K^5 rho<=1"] = 5*lK + lr <= 0
    c["A1 upper U"] = 3*be*log(mpf(9)) - l - N0 <= lL + lu
    c["A1 upper W (equality)"] = abs(5*be*log(mpf(9)) - l - N0 - lL - lw) <= mpf(10)**-700*l
    c["A2' C(...)<=1/200, <=rho/200"] = log(CC) + big <= min(log(mpf(1)/200), lr - log(mpf(200)))
    c["A3' C(...)<=1e-4"] = log(CC) + big + 0 <= log(mpf(10)**-4)
    re = be/2*(lk + lr)
    c["A4' r_e formula"] = abs((lw - lu)/4 - re) <= mpf(10)**-700*l
    c["A4' r_e<=rho^32<=1/(20K_c)"] = re <= 32*lr <= -log(20*mpf(1)) - lKc
    c["A4' K_c Lambda u<=1e-3"] = lKc + lL + lu <= log(mpf(10)**-3)
    c["A4' K_c Lambda w^1/2<=1e-8"] = lKc + lL + lw/2 <= log(mpf(10)**-8)
    c["A4' 2^-m"] = -m*L2 <= log(cs) - 15*lKc - 2*lL + lw/2
    c["delta_*<=rho/100"] = log(mpf(13)) + (lK + lL + lw/2)/3 <= lr - log(mpf(100))
    c["T_eps upper (47.1)"] = log(4*pi/1536) - lk + 2*m*L2 <= l + l**(mpf(2)/3)
    c["T_eps lower l^40/eps"] = log(mpf(3)/1536) - lk + 2*m*L2 >= l + 40*ll
    return c, m, (2*m*L2 - l)/(sqrt(l)*ll**2), m/l

if __name__ == "__main__":
    grid = [mpf(i)/4 for i in range(4, 200)] + [mpf(i) for i in range(50, 601, 5)]
    for kap in ("1e-300", "1e-30", "1e-6", "1e-3", "0.1", "0.99"):
        last, who = None, ()
        for x in grid:
            c, m, r, ml = conditions(mpf(10)**x, kap); bad = tuple(k for k, v in c.items() if not v)
            if bad: last, who = x, bad
        nxt = [x for x in grid if last is None or x > last][0]; c, m, r, ml = conditions(mpf(10)**nxt, kap); r2 = conditions(mpf(10)**200, kap)
        print(f"kappa={kap}: all conditions hold for l = 10^y, y >= {mp.nstr(nxt, 5)}; last failure at y = {mp.nstr(last, 5)}: {who};  there m/l = {mp.nstr(ml, 4)}; at l = 1e200: m/l - 1/(2 log 2) = {mp.nstr(r2[3] - 1/(2*L2), 3)}, (2 m log2 - l)/(l^1/2 (log l)^2) = {mp.nstr(r2[2], 4)}")

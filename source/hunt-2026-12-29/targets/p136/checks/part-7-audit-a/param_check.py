#!/usr/bin/env python3
"""Audit 1 of Part 7: all inequalities between the parameters which are used in Step 3 of Proposition 40.4 and in Remark 40.5,
in logarithmic form (l = log(1/eps) up to 1e700), with generous explicit constants CC for the constants C(kappa) of (A2), (A3).
For each kappa and each choice of rho: the smallest exponent x such that all conditions hold for all l = 10^y, y >= x on the grid.
Illustration of the asymptotics only (900-digit floating point), not a proof."""
from mpmath import mp, mpf, log, ceil, pi
mp.dps = 900
c1 = mpf(160) ** -4; c2 = mpf(10) ** -4 * c1; cs = mpf(10) ** -9 * c1 * c2 ** 2
CC = mpf(10) ** 8                                                  # stands for the constants C in (A2), (A3)
L2 = log(2)

def conditions(l, kap, kind, par):
    lk, ll = log(mpf(kap)), log(l)
    def tail(lr):
        lu = -l - log(48) + 22 * lk + 24 * lr; lw = -l - log(48) + 38 * lk + 40 * lr; lL = -41 * lr
        return lu, lw, lL, (-log(cs) + 15 * ll + 2 * lL - lw / 2) / L2       # log_2 of the right side of the condition on m
    if kind == "power": lr = -(2 * par + 3) * ll
    elif kind == "exp": lr = -mp.sqrt(l)
    if kind != "remark":
        lu, lw, lL, q = tail(lr); m = max(1, int(ceil(q)))
    else:
        beta = mpf(par) / 115
        # 2^m >= A * 2^(102 beta (m+1)):  m (1 - 102 beta) >= log2 A + 102 beta
        _, _, _, q0 = tail(mpf(0)); m = max(1, int(ceil((q0 + 102 * beta) / (1 - 102 * beta))))
        lr = -beta * (m + 1) * L2; lu, lw, lL, q = tail(lr)
        assert m >= q and (m == 1 or m - 1 < tail(-beta * m * L2)[3])        # smallest m with the implicit condition
    K = m + 2; lK = log(mpf(K)); lr100 = lr - log(100)
    c = {}
    c["K<=l"] = K <= l
    c["kap rho<=1"] = lk + lr <= 0
    c["A1 upper U_j"] = 24 * log(24) - 24 * lr <= lL
    c["A1 upper U_m"] = 8 * log(24) - 15 * lk - 23 * lr <= lL
    c["A1 upper W_j"] = 40 * log(24) - 40 * lr <= lL
    c["A1 lower U_m"] = -15 * (lk + lr) >= 0
    c["A2"] = log(CC) + lK + lL + lu - 2 * lr <= -l / 2 and -l / 2 <= log(mpf(1) / 100)
    c["(40.13)"] = -l / 2 <= lr100
    c["A3"] = log(CC) + lK + lL + lu - 2 * lr <= log(mpf(10) ** -4)
    c["A4 r_e"] = 4 * (lk + lr) <= -log(20 * mpf(K)) and abs((lw - lu) / 4 - 4 * (lk + lr)) < mpf(10) ** -30 * l
    c["A4 KLu"] = lK + lL + lu <= log(mpf(10) ** -3)
    c["A4 KLsqrt(w)"] = lK + lL + lw / 2 <= log(mpf(10) ** -8)
    c["A4 2^-m"] = -m * L2 <= log(cs) - 15 * lK - 2 * lL + lw / 2
    c["delta_*<=rho/100"] = log(13) + (lK + lL + lw / 2) / 3 <= lr100
    c["m>=2"] = m >= 2
    lT = log(4 * pi / 48) - lk + 2 * m * L2
    if kind == "remark": c["T"] = lT <= (1 + mpf(par)) * l; c["rho^-30<=eps^-1/20"] = -30 * lr <= l / 20; c["rho<=l^-1/2"] = lr <= -ll / 2
    else: c["T (40.9)"] = lT <= l + 31 * ll - 204 * lr; c["rho<=l^-3"] = lr <= -3 * ll
    return c, m, lr

if __name__ == "__main__":
    grid = [mpf(i) / 2 for i in range(2, 200)] + [mpf(i) for i in range(100, 701, 4)]     # l = 10^1 ... 10^700
    kaps = ["1e-12", "1e-6", "1e-3", "0.1", "1", "10", "1e3", "1e6", "1e12"]
    for kind, pars in (("power", (0, 1, 5, 20)), ("exp", (0,)), ("remark", ("0.1", "0.01", "0.001"))):
        for par in pars:
            row = []
            for kap in kaps:
                last_bad, who = None, ()
                for x in grid:
                    c, m, lr = conditions(mpf(10) ** x, kap, kind, par)
                    bad = tuple(k for k, v in c.items() if not v)
                    if bad: last_bad, who = x, bad
                row.append(f"kappa={kap}: x>{float(last_bad) if last_bad is not None else '-'} (last: {', '.join(who)})")
            print(kind, par); print("   " + "\n   ".join(row))

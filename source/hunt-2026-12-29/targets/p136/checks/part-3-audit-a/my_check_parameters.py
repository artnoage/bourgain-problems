#!/usr/bin/env python3
"""Parameter check of 15.4, 15.5, 15.6, 15.11 in the log domain (all logs natural, exact up to float rounding).
For given ell=log(1/eps) and log Omega with ell<=Omega<=eps^(-1/10^4) check every inequality used in my part.
Constants C are represented by a number Cst (tested with 1e2, 1e3, 1e4)."""
import mpmath as math
math.mp.dps=60

def params(ell, LO):
    """LO=log Omega"""
    lr = -2 * LO                       # log rho
    LL = 2 * LO + math.log(ell)        # log Lambda_*
    lg = -100 * LL
    lw = 2 * lg + 3 * lr - 2 * ell
    # 1 <= 2^m w^(1/2) Lambda^-32 < 2
    m = int(math.ceil((-lw / 2 + 32 * LL) / math.log(2)))
    assert 0 <= m * math.log(2) + lw / 2 - 32 * LL < math.log(2)
    lof = lw / 2 + 40 * LL
    le = lw - 64 * LL
    return dict(ell=ell, LO=LO, lr=lr, LL=LL, lg=lg, lw=lw, m=m, lof=lof, le=le)

def checks(p, Cst):
    ell, LO, lr, LL, lg, lw, m, lof, le = (p[k] for k in ('ell', 'LO', 'lr', 'LL', 'lg', 'lw', 'm', 'lof', 'le'))
    lC = math.log(Cst); t = math.mpf(10) ** (-30) * ell
    lm = math.log(m + 1)
    R = {}
    R['rho^-1<=Lam'] = -lr <= LL + t
    R['ell^3<=Lam<=Omega^3'] = 3 * math.log(ell) <= LL + t and LL <= 3 * LO + t
    R['Lam^300<=eps^-0.09'] = 300 * LL <= math.mpf(9) / 100 * ell + t
    R['w^1/2<=eps'] = lw / 2 <= -ell + t
    R['eps^2<=w Lam^203'] = -2 * ell <= lw + 203 * LL + t
    R['eps Lam^300<=eps^0.9'] = -ell + 300 * LL <= -math.mpf(9) / 10 * ell + t
    R['m+1<=2ell'] = m + 1 <= 2 * ell
    R['C(m+1)^2<=Lam'] = lC + 2 * lm <= LL
    # (15.11)
    R['w<=wj<=w Lam^3'] = -3 * lr <= 3 * LL + t
    # (15.13): C(m+1) eps^2/g <= eps^(3/2)
    R['(15.13)'] = lC + lm - 2 * ell - lg <= -1.5 * ell
    # (15.21)
    R['(15.21) lower'] = -lC - 4 * lm + lw - lg >= lw + 98 * LL - t
    R['(15.21) L1 sqrt(lam*)'] = abs(-lw / 2 + 0.5 * (lw + 98 * LL) - 49 * LL) < 1e-6 * ell
    # (15.25) edge >= 4 L1:  2 pi 2^m sqrt10 >= 4 w^-1/2
    R['(15.25)'] = math.log(2 * math.pi * math.sqrt(10)) + m * math.log(2) >= math.log(4) - lw / 2
    # (15.41) eps^(1/4)<=eps^(1/8) Lam^-101
    R['(15.41)'] = -ell / 4 <= -ell / 8 - 101 * LL
    # Time: C 4^m/(|lam| eps^2) <= eps^-4 Lam^268 <= eps^-4 Omega^804
    R['time'] = lC + 2 * m * math.log(2) + 2 * ell <= 4 * ell + 268 * LL and 268 * LL <= 804 * LO + t
    # modes: 44(m+1)<=88 ell
    R['44(m+1)<=88ell'] = 44 * (m + 1) <= 88 * ell
    # weighted norm: (m+1) rho^(1/2) Omega/ell <= 2
    R['weighted sum'] = lm + 0.5 * lr + LO - math.log(ell) <= math.log(2) + 1e-9
    return R

for Cst in (1e2, 1e3, 1e4):
    # smallest ell for which everything holds, Sobolev-like Omega=ell^(1+s) C and the extreme case Omega=eps^-1e-4
    for name, f in (('Omega=ell^2', lambda l: 2 * math.log(l)), ('Omega=ell^4', lambda l: 4 * math.log(l)),
                    ('Omega=eps^(-1e-4)', lambda l: l / math.mpf(10) ** 4)):
        good = None
        for e in range(20, 400):
            ell = math.mpf(10) ** (math.mpf(e) / 20)
            LO = f(ell)
            if LO > ell / math.mpf(10) ** 4 * (1 + math.mpf(10) ** (-40)) or LO < math.log(ell): continue
            r = checks(params(ell, LO), Cst)
            if all(r.values()):
                if good is None: good = ell
            else:
                good = None
                bad = [k for k, v in r.items() if not v]
        print(f"C={Cst:.0e} {name:18s}: all inequalities hold for all ell >= {math.nstr(good, 4)} (tested up to 1e20)")
p = params(math.mpf(10) ** 7, 2 * math.log(math.mpf(10) ** 7)); print({k: math.nstr(v, 8) for k, v in p.items()}); print("m/ell =", p['m'] / 1e7, " number of modes 44(m+1)-2m =", 44 * (p['m'] + 1) - 2 * p['m'])

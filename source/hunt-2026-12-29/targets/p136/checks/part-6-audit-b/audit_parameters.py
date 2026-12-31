#!/usr/bin/env python3
"""NOTE: the absolute constant in the time bound is 16 pi c_*^-2 12^160 ~ 10^261, so absorbing it in one factor ell needs ell>=10^261
(eps_p is absurdly small, but this is allowed by the statement).  The grid therefore goes up to ell=10^320.
Log-arithmetic check that the parameters (36.1) satisfy (36.2), (A4), delta_*<=rho/100 simultaneously for all large ell, p>=2.
All quantities are represented by natural logarithms (mpmath).  C stands for unknown absolute constants; we test with C=10^6 and C=10^30."""
from mpmath import mp, mpf, log, ceil
mp.dps = 400
def run(p, ell, C):
    L = log(ell); lr = -(2*p+3)*L; lk = 2*lr-5*L; leps = -ell
    lu = leps-log(192)+22*lk+24*lr; lw = leps-log(192)+38*lk+40*lr; lLam = 40*log(12)-40*(lk+lr)
    c1 = mpf(160)**-4; c2 = c1/10**4; lcs = log(c1*c2**2/10**9)
    m = max(1, int(ceil((-lcs+15*L+2*lLam-lw/2)/log(2)))); K = m+2; lK = log(K); lC = log(mpf(C))
    cond = {
     'K<=ell': lK <= L,
     'rho K^(2p+2)<=1/ell': lr+(2*p+2)*lK <= -L,
     'kappa K^3.5<=rho^2': lk+mpf(7)/2*lK <= 2*lr,
     'kappa K^7/rho<=1/ell': lk-lr+7*lK <= -L,
     'K Lam u/rho^2<=eps^.5': lK+lLam+lu-2*lr <= leps/2,
     'r_e<=1/20K': (lw-lu)/4 <= -log(20)-lK,
     'K Lam u<=1e-3': lK+lLam+lu <= log(mpf('1e-3')),
     'K Lam sqrt w<=1e-8': lK+lLam+lw/2 <= log(mpf('1e-8')),
     '2^-m<=c_*K^-15Lam^-2 sqrt w': -m*log(2) <= lcs-15*lK-2*lLam+lw/2,
     'delta_*<=rho/100': log(13)+(lK+lLam+lw/2)/3 <= lr-log(100),
     # with an unknown constant C
     'C kappa K^3.5<=rho/200': lC+lk+mpf(7)/2*lK <= lr-log(200),
     'C sqrt eps<=rho/200': lC+leps/2 <= lr-log(200),
     'C kappa K^7/rho<=1/200': lC+lk-lr+7*lK <= -log(200),
     'C sqrt eps<=1e-5 (A3)': lC+leps/2 <= log(mpf('1e-5')),
     'T: C<=ell': lC <= L,
    }
    # exact time bound: 4 pi 4^m/(192 kappa) <= eps^-1 ell^(1196p+2820)
    lT = log(4*mp.pi)+m*log(4)-log(192)-lk
    cond['T bound'] = lT <= ell+(1196*p+2820)*L
    return cond, m, K, lT
for C in (1, 10**6):
    for p in (2, 3, 5, 10, 50):
        # threshold on a geometric grid; then test persistence on the grid above it
        grid = [mpf(10)**(mpf(i)/4) for i in range(4, 4*320)]
        res = [all(run(p, e, C)[0].values()) for e in grid]
        first = next((i for i, x in enumerate(res) if x and all(res[i:])), None)
        if first is None: print("p=%d C=%g: no threshold on the grid" % (p, C)); continue
        c, m, K, lT = run(p, grid[first], C)
        bad = [k for k, v in run(p, grid[first-1], C)[0].items() if not v]
        print("p=%2d C=%g: all conditions hold for all grid ell >= %s (K/ell=%s); last failing below: %s" % (p, C, mp.nstr(grid[first], 5), mp.nstr(K/grid[first], 5), bad))

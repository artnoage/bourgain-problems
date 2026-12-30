"""Exact bookkeeping of exponents (all quantities written as N^x or exp(N^x)); C9 and eps_a are free (C9>=1, eps_a<=1/4)."""
from fractions import Fraction as F
sigma = F(1,10**4); sigma0 = F(1,100); b = F(95,100); vp = F(1,960)
c3_lo, c3_hi = F(96,1000), F(97,1000)     # (20/21)^48 = 0.0961..
import math
assert float(c3_lo) < (20/21)**48 < float(c3_hi)
ok = lambda name, cond: print(('OK   ' if cond else 'FAIL ')+name)
for C9 in [1, 5, 10, 50, 1000]:
    for eps_a in [F(1,4), F(1,100), F(1,10**4), F(1,10**7)]:
        eps = min(sigma**2/100, F(1,200*C9), c3_lo*eps_a/20)
        m0, M0, Mt, K, M1, l0 = eps, 6*eps, 12*eps/sigma, 3*sigma, F(3,100), c3_lo
        tests = {
         '(6.1) m0^C9 <= N^.01': m0*C9 < F(1,100),
         '(6.1) M~ <= N^.01': Mt < F(1,100),
         '(6.1) M~^s >= m0^2': Mt*sigma > 2*m0,
         '(6.1) K >= m0^2': K > 2*m0,
         'K0 ~ K < k ~ N': K < 1,
         '(6.7)->6.7: 2K + max(m0 C9,K) + max(M~,K) < .025': 2*K + max(m0*C9, K) + max(Mt, K) < F(25,1000),
         'M~ >> m0 (6.5: e^{-c M~} against 1/rho)': Mt > m0,
         '(7.2) M0^{1/eps_a} <= l0': M0/eps_a < l0,
         '(7.2) M0^C9 <= l0^{4/5}/2': M0*C9 < F(4,5)*l0,
         '(7.2) M~ <= N^{c3/25}': Mt < c3_lo/25,
         '(7.2) M0^{1/5} >> m0': M0/5 > m0,
         '(7.2) M1^{s0} >= N^{3s} (equality allowed)': M1*sigma0 >= 3*sigma,
         'V1 L6.4 with eps1=6eps < c3/2': 6*eps < c3_lo/2,
         'c3/25 > 2 sigma': c3_lo/25 > 2*sigma,
         '(D2) .04+.8+.04<.9': F(4,100)+F(4,5)+F(4,100) < F(9,10),
         'step2 (D2): .03 < .9 c3': F(3,100) < F(9,10)*c3_lo,
         'step2 (D1\'): m0+M1 < 4/5, m0 C9 < 4/5': m0+M1 < F(4,5) and m0*C9 < F(4,5),
         'L7.1: c3-.03 > vp, .03 < c3': c3_lo - F(3,100) > vp,
         'L7.1: (gamma\'-gammaN)N: 1-.03vp>1/2, .03 vp < vp': 1-F(3,100)*vp > F(1,2),
         '6.7: K > 2 sigma exponent': K > 2*sigma and 2*sigma > sigma,
         '(8) C4 sigma > 4': sigma*sigma/(24*eps) > 4,
         '(8) M0 = (log W)^{sigma/4}': 6*eps*(sigma/(24*eps)) == sigma/4,
         '(8) M~ = (log W)^{1/2}': 6*eps*(sigma/(24*eps))*2/sigma == F(1,2),
         '(8.2) K1 sigma/4 /5 = 5/sigma': (100/sigma**2)*(sigma/4)/5 == 5/sigma,
         '(8.3) 2/sigma < 5/sigma': 2/sigma < 5/sigma,
         '(8.3) free sites: M\'^{1/6} >= log N: (2/s)/6>1': (2/sigma)/6 > 1,
         '(8.2) annuli: 1-6eps > 4/5': 1-6*eps > F(4,5),
         '(8.2) M4 C9 < 4/5': 6*eps*C9 < F(4,5),
         '(8.2) M4^{1/eps_a} <= N': 6*eps/eps_a <= 1,
         'c18: eps/20 < 6 eps/100': eps/20 < 6*eps/100,
         'C17: 4/eps^2 >= (2/eps)*(2/eps)': 4/eps**2 >= (2/eps)*(2/eps),
         'b48 exponent: .8+48vp+c3-1<0': F(4,5)+48*vp+c3_hi-1 < 0,
        }
        bad = [k for k, v in tests.items() if not v]
        print('C9=%d eps_a=%s eps=%.2e  failed: %s' % (C9, eps_a, float(eps), bad))

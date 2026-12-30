"""Second derivation (AUDIT-GIVEN-DATUM-A.md, Section 3): the finitely many inequalities 'm_0 large', checked for all n.
All inequalities have the form  a*m_n >= b*n + c  with m_n >= (5/4)^n m_0; for n >= 60 the left side grows faster, for n < 60 they are checked one by one
with the exact integers m_n (exponents in units of log2; margins are > 1e-3, so floating point is harmless here)."""
from math import log2, ceil, exp, e
def ms(m0, N=60):
    m = [m0]
    for _ in range(N): m.append(-((-5*m[-1])//4))
    return m
def ok(m0):
    m = ms(m0); res = {}
    for n in range(len(m)-1):
        a, b = m[n], m[n+1]
        chi = 0.099*b                          # log2 chi_{n+1}^{-s}
        lF = 0.1*log2(3)+chi                   # log2 of [[F_n]]/r_n
        lu = (n+8)+lF                          # log2 (u_n/r_n), u_n=(8/delta_n)[[F_n]]
        lrho = 0.5*(b-a)                       # log2 rho_n^{-s}
        # u_n <= f_n
        res.setdefault('u_n<=f_n', True); res['u_n<=f_n'] &= lu-0.4*a <= -0.265*a
        # rho^{-s} kappa^s <= 1
        res.setdefault('rho^-s kappa^s<=1', True); res['rho^-s kappa^s<=1'] &= lrho-0.265*a <= 0
        # 3 u_n (q_n+2^{-0.27m}r_n) <= 2^{-0.27 m} r_n
        res.setdefault('shifted Q_n', True); res['shifted Q_n'] &= log2(6)+lu-0.4*a <= -0.27*a
        # conditional expectation: 2rho^{-s}(8*2^{m}chi_{n+1}+3*2^{-0.27m}) <= 2^{-0.11m}
        t = 2*2**(lrho+0.11*a)*(8*2**(a-0.99*b)+3*2**(-0.27*a)) if a < 3000 else 2*(8*2**(lrho+0.11*a+a-0.99*b)+3*2**(lrho+0.11*a-0.27*a))
        res.setdefault('conditional expectation', True); res['conditional expectation'] &= t <= 1
        # eps_{n+1}
        res.setdefault('eps_{n+1}', True); res['eps_{n+1}'] &= 0.54*a >= 0.43*b
        res.setdefault('2 kappa_n<=1/2, kappa<=1/8', True); res['2 kappa_n<=1/2, kappa<=1/8'] &= 2.65*a >= 3
    return res
keys = ok(40000).keys()
for k in keys:
    lo = None
    for m0 in range(10, 40001):
        if all(ok(mm)[k] for mm in (m0,)):
            # smallest m0 from which on it holds (checked on a grid afterwards)
            lo = m0; break
    good = all(ok(mm)[k] for mm in range(lo+60, 40001, 97))
    last_bad = max([mm for mm in range(10, 6000) if not ok(mm)[k]] or [0])
    print("%-32s first m_0: %6d   largest failing m_0 <6000: %6d   holds on the grid up to 40000: %s" % (k, lo, last_bad, good))
print("sup (x+1)exp(-x/4) = 4exp(-3/4) = %.4f <= 2" % (4*exp(-0.75)))
print("|m| 8^{-(|m|-1)}, |m|=1..5:", [m*8.0**(1-m) for m in range(1, 6)])

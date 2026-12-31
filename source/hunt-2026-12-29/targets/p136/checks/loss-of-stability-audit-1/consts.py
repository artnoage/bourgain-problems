"""Own list of ALL inequalities 'for small eps' used in Sections 3 and 4 (Theorem 1 only), written as
log(lhs) - log(rhs) <= 0, or as plain numbers where no huge numbers occur.  l = sqrt(L).
For each (s,R,lam1,a1) find the smallest l on a fine grid from which on all of them hold."""
from mpmath import mp, mpf, log, sqrt, ceil, exp
mp.dps = 40

def lse(*a):
    M = max(a); return M + log(sum(exp(x - M) if x - M > -200 else mpf(0) for x in a))

def ineqs(l, s, R, lam1, a1):
    l = mpf(l); s = mpf(s); R = mpf(R); L = l * l; le = -L
    lm = l if l > 100 else log(ceil(exp(l)))
    d = ceil(60 * l); D = 2 * d; r = R / 4; Om = abs(mpf(lam1)) + a1 * R**2 + 1
    lmu = -lm / 4; lLam = 2 * L; ltau = log(8) - lmu - lLam
    lP = -2 * s * (log(2) + lm) - log(D) - D * log(L)
    lT1 = log(4 * R * sqrt(D)) + L - lP - lmu           # T'-tau
    lT = lse(ltau, lT1)
    C1 = 3 * R * Om / r**2
    o = {}
    # (3.1)
    o['3.1a T<=eps^-9/8'] = lT - mpf(9) / 8 * L
    o['3.1b T/tau<=eps^-4'] = lT - ltau - 4 * L
    o['3.1c T<=eps^-1 exp(125 l log L)'] = lT - L - 125 * l * log(L)
    # (3.2)
    o['3.2 2mu<=exp(-l/8)'] = log(2) + lmu + l / 8
    o['3.2a'] = lT - ltau + d * (log(2) + lmu) + 3 * L
    o['3.2b'] = lT - ltau + (D - 1) * (log(2) + lmu) + 10 * L
    # (3.3): log(4(1+8 Lam T/mu)) < m mu^2/128
    pre = log(4) + lse(mpf(0), log(8) + lLam + lT - lmu)
    o['3.3'] = log(pre) + log(128) - lm / 2
    o['8 Lam T/mu<=eps^-4'] = log(8) + lLam + lT - lmu - 4 * L
    # clock
    o['lam_n>=0'] = log(r**2) - lLam
    # gamma <= eps tau/2 small: Step 1 needs 1.01*(R/2+gamma)+R/4 <= 0.76 R, i.e. gamma <= 0.005R/1.01
    o['rho<=0.76R'] = le + ltau - log(2) - log(mpf('0.005') * R / mpf('1.01'))
    # Lemma 3
    o['3 sqrt eps<=mu'] = log(3) + le / 2 - lmu
    x = d * log(1 + 3 * exp(le / 2)) if le > -2000 else d * 3 * exp(le / 2)
    o['Gamma<=2'] = exp(x) + exp(3 * le) - 2
    # Step 1
    o['J box'] = log(4 * C1) + le + ltau + lT - (le / 2 - log(8))
    o['phi box'] = log(2 * C1) + le + ltau + lse(mpf(0), log(2 * r**2) + lT) + lT - (le / 2 - log(8))
    o['admissible'] = mpf(1) / 4 + r**2 * exp(ltau) / 16 * (1) - 1 / (1 + exp(le / 2)) if le > -2000 else mpf(1) / 4 - 1
    # Step 2
    o['|q_i|^D<=2'] = D * 3 * exp(le / 2) - log(2)
    o["|alpha'|<=Om"] = a1 * (mpf('0.77') * R)**2 + 16 * exp(le) / R - a1 * R**2 - 1
    o['alpha-theta'] = 4 * a1 * R * exp(le + ltau) + 16 * exp(le) / R - (Om + 1) / 2
    o['PDn^2s<=1'] = -D * log(L)
    o['eps^10<=Om tau'] = 10 * le - log(Om) - ltau
    o['(f)'] = lse(2 * log(Om) + 2 * ltau, 10 * le) - (log(D) + le / 2)
    o['(f) gamma/100'] = log(28) + mpf(3) / 2 * log(D) + le / 2 - lmu + log(100)
    o['rho<0.77R'] = log(2) + le + ltau - log(R / 100)
    o['|z|^2<=0.7R^2'] = mpf('0.77')**2 + (1 + exp(le / 2))**2 / 16 - mpf('0.7')
    # Section 5: the j=1 block is allowed to have rho/(rL)>1, only the tail matters
    return o

import itertools
params = [(1, 1, 0, 1), (0.1, 5, 3, 1), (3, 0.2, -2, 0.5), (6, 10, 1, 1), (0.01, 1, 0.3, 1), (20, 1, 0, 1),
          (1, 1000, 1e6, 1), (1, 1e-3, 1e6, 1e-6)]
for p in params:
    # threshold on a geometric grid
    grid = [mpf(10)**(mpf(k) / 50) for k in range(0, 50 * 9)]
    last_bad = {}
    for l in grid:
        for q, v in ineqs(l, *p).items():
            if v > 0: last_bad[q] = l
    worst = sorted(last_bad.items(), key=lambda t: -t[1])[:4]
    print("s=%s R=%s lam1=%s a1=%s: all hold for sqrt(L) > %s on the grid up to 1e9;" % (*p, mp.nstr(max(last_bad.values()), 5)),
          "last failures:", [(q, mp.nstr(v, 4)) for q, v in worst])
o = ineqs(3e4, 1, 1, 0, 1)
print("\nvalues at sqrt(L)=3e4, s=1,R=1,lam1=0,a1=1 (all must be negative):")
for q, v in o.items(): print("  %-36s %s" % (q, mp.nstr(v, 6)))

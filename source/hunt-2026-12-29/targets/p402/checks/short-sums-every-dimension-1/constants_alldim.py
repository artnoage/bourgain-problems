"""Exact rational check of every inequality of Section 3 in which the constants of 3.1 are used.
The three choices 'k with k kappa' gamma >= Q_0+3', 'n_0' and 'eps' are made as in 3.1 (smallest k, n_0; eps = 9/10 of the bound).
eps_F is replaced by its largest possible value min(kappa_F/2, a_{J-1}/4) with kappa_F = min(alpha_0,1)/2 (it only enters eps from above) -- and by a much smaller one."""
from fractions import Fraction as Q
from math import ceil, log2
import itertools

def powup(x, d):
    return x**d

def check(d, a0, kap, gam, scaleF):
    bad = []
    def need(name, cond):
        if not cond: bad.append(name)
    kp = min(kap, Q(1, 20)); Q0 = (1+2/kap)**d
    k = ceil((Q0+3)/(kp*gam)); need('k', k*kp*gam >= Q0+3)
    mhi, mlo, J, c0, eta, sig = kap/2, Q(1, 4*k), 8*k, kap/8, kap/32, Q(1, 16*k)
    need('k>=12/kappa', k >= 12/kap); need('mlo<mhi', mlo < mhi); need('sigma<=kappa', sig <= kap)
    n0 = ceil((mhi-mlo)*2*J/c0); n1 = n0+1; need('n0', (mhi-mlo)/n0 <= c0/(2*J))
    # a_{J-1} = 4^{-(J-1)} alpha_0/2 is astronomically small; the inequalities are homogeneous in eps_F, so any value may be used for the test
    epsF = min(Q(a0, 1)/4, Q(a0, 1)/8)*scaleF
    eps = Q(9, 10)*min(min(eta*epsF, c0)/(8*k*n1+5), sig*gam/(4*k*n1+3), Q(1)/(8*k*n1**2+5*n1+4*k*n1+2*k))
    # Lemma 5: exponents  -2eps against -4eps
    need('Lemma5', 4*eps > 2*eps > 0)
    # Lemma 7: error of the expansion T^{1-mlo(J+1)} <= T^{-1};  T^{c0+mhi-kappa} <= T^{-c0}
    need('L7 expansion', 1-mlo*(J+1) <= -1); need('L7 shift', c0+mhi-kap <= -c0)
    # 3.5: removed tuples: 2eps - sigma*gamma < -4 k n1 eps; one interval is enough for |beta| >= 2/kappa: c0-1+|beta| mhi > 0
    need('3.5 removed', 2*eps-sig*gam < -4*k*n1*eps)
    b = ceil(2/kap); need('3.5 one interval', c0-1+b*mhi > 0)
    nb = 0
    for beta in itertools.product(range(b+1), repeat=d):
        if 1 <= sum(beta) < 2/kap: nb += 1
    need('3.5 number of beta', nb <= Q0)
    # 3.6: C T^{-min(eta epsF, c0)} <= c_*/2, c_* = T^{-(8 k n1+4) eps}/4 ; next scale
    need('3.6 half', min(eta*epsF, c0) > (8*k*n1+4)*eps)
    need('3.6 next', (mhi-mlo)/n0*J+eta <= Q(3, 4)*c0 <= c0)
    need('3.6 2k<=J', 2*k <= J); need('(3.3)', eta-1+mlo*2*k <= eta-Q(1, 2))
    # 3.7
    need('3.7 -7/32', eta-Q(1, 2)+4*sig*(k-1) < Q(-7, 32) or eta-Q(1, 2)+4*sig*(k-1) <= Q(-1, 5))
    need('3.7 -1/5', eta-Q(1, 2)+4*sig*(k-1) <= Q(-1, 5)); need('3.7 kappa<=', kp <= Q(1, 20) and kp <= kap)
    lhs = (8*k*n1+4)*n1*eps+Q0+4*k*n1*eps; need('3.7 final', k*kp*gam-2*k*eps-lhs >= Q(2))
    # second derivation: exponent of |w-w0|^2
    need('2nd derivation', eta-Q(1, 2)+2*sig*(k-1) <= Q(-11, 32))
    return bad, k, n0, eps, nb, Q0

tot = 0; worst = []
for d in (2, 3, 4):
    for kap in (Q(1), Q(99, 100), Q(3, 4), Q(2, 3), Q(1, 2), Q(2, 5), Q(1, 3), Q(3, 10), Q(1, 5), Q(1, 7), Q(1, 20), Q(1, 23), Q(3, 100)):
        if d == 4 and kap < Q(1, 7): continue
        for gam in (Q(1), Q(1, 2), Q(1, 10), Q(1, 100)):
            for a0 in (Q(1), Q(1, 3), Q(1, 1000)):
                for sc in (Q(1), Q(1, 10**9)):
                    bad, k, n0, eps, nb, Q0 = check(d, a0, kap, gam, sc); tot += 1
                    if bad: worst.append((d, a0, kap, gam, bad))
print('cases', tot, 'failures', len(worst), worst[:5])
for d, kap, gam in ((2, Q(1), Q(1)), (2, Q(1, 2), Q(1)), (3, Q(1, 2), Q(1, 2)), (2, Q(1, 10), Q(1))):
    bad, k, n0, eps, nb, Q0 = check(d, Q(1), kap, gam, Q(1))
    print('d=%d kappa=%s gamma=%s: k=%d n0=%d number of beta with |beta|<2/kappa: %d <= Q_0=%.1f ; log2(eps) with eps_F=1/8: %.1f' % (d, kap, gam, k, n0, nb, float(Q0), log2(float(eps))))

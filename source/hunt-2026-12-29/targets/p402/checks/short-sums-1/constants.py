"""Exact (rational) check of every inequality between the constants of 2.1 at the places where they are used,
for many kappa in (0,1] (also 2/kappa not an integer) and gamma in (0,1].  Also the exponents of Section 5."""
from fractions import Fraction as F
from math import ceil, floor
import random
random.seed(3)

def ceilF(x): return -((-x.numerator)//x.denominator)

def check(ka, ga):
    k1 = min(ka, F(1, 10))
    k = ceilF((2/ka + 3)/(k1*ga))
    mhi, mlo, J, c0, eta, sig = ka/2, F(1, 4*k), 8*k, ka/8, ka/32, F(1, 8*k)
    n0 = max(1, ceilF((mhi-mlo)/(c0/(2*J))))
    n1 = n0+1
    m = lambda i: mhi-i*(mhi-mlo)/n0
    A = {}
    A['k>=20/ka'] = k >= 20/ka
    A['mlo<mhi'] = mlo < mhi
    A['sig<ka'] = sig < ka
    A['eta<=1/32'] = eta <= F(1, 32)
    A['ends'] = m(0) == mhi and m(n0) == mlo
    # 2.2: C0 T^-ka < C^-1 T^-m_i  and refinement
    A['m_i<=ka/2<ka'] = all(m(i) <= ka/2 < ka for i in (0, n0//2, n0))
    # Lemma 4: Taylor error T^{1-m_i(J+1)} <= T^-1 ; change z_a -> integral: c0+mhi-ka <= -c0
    A['taylor'] = 1-mlo*(J+1) <= -1
    A['z->int'] = c0+mhi-ka <= -c0
    # 4.1: number of j with m_hi j < 1 ; for m_hi j >= 1 the length is >= T^{c0}
    nj = sum(1 for j in range(1, min(J, int(2/ka)+2)+1) if mhi*j < 1)
    A['boxes'] = nj <= 2/ka and J >= int(2/ka)+2
    # each of the nj coordinates needs <= C T^{1-mhi j-c0} <= C T intervals
    A['boxes2'] = sum(max(F(0), 1-mhi*j-c0) for j in range(1, nj+1)) <= 2/ka
    # 4.2: N_{i+1} <= T^{J(m_i-m_{i+1})} N_i <= 2 T^{c0/2+eta} <= T^{c0}
    A['step'] = J*(mhi-mlo)/n0 <= c0/2 and c0/2+eta < c0 and eta == c0/4
    # (4.1)
    A['mlo 2k=1/2'] = mlo*2*k == F(1, 2) and 2*k <= J
    # 4.3
    e = eta-F(1, 2)+2*sig*(k-1)
    A['4.3'] = 2*sig*(k-1) < F(1, 4) and e <= F(1, 32)-F(1, 2)+F(1, 4) <= F(-1, 5) and F(-1, 10) <= -k1
    A['radius>=T^-ka'] = k1 <= ka
    A['count'] = k*k1*ga >= 2/ka+3
    for eF in (F(1, 10), F(1, 10**6)):
        eps = min(min(eta*eF, c0)/(8*k*n1), sig*ga/(4*k*n1+2), F(1, 8*k*n1**2+4*k*n1+2*k))*F(99, 100)
        A['eps%s' % eF] = (eps > 0 and 8*k*n1*eps < min(eta*eF, c0) and (4*k*n1+2)*eps < sig*ga
                           and (8*k*n1**2+4*k*n1+2*k)*eps <= 1
                           # final contradiction: exponent of the lower bound > exponent of the upper bound
                           and -(8*k*n1**2+4*k*n1)*eps-2/ka > 2*k*eps-k*k1*ga
                           # necessary restriction eps <= ka*ga (one ball) is respected
                           and eps < ka*ga)
    return A, k, J, n0

bad = 0
N = 0
kas = [F(1), F(1, 2), F(2, 3), F(3, 7), F(1, 10), F(1, 11), F(2, 21), F(1, 100), F(3, 1000), F(999, 1000), F(51, 100)] + \
      [F(random.randint(1, 1000), 1000) for _ in range(150)]
gas = [F(1), F(1, 2), F(1, 10), F(1, 1000)]+[F(random.randint(1, 1000), 1000) for _ in range(6)]
for ka in kas:
    for ga in gas:
        A, k, J, n0 = check(ka, ga)
        N += 1
        for a, b in A.items():
            if not b:
                bad += 1
                print('FAIL', a, ka, ga, k)
print('pairs (kappa,gamma):', N, ' failures:', bad)
A, k, J, n0 = check(F(1), F(1)); print('kappa=gamma=1: k=%d J=%d n0=%d' % (k, J, n0))
A, k, J, n0 = check(F(1, 10), F(1, 2)); print('kappa=1/10, gamma=1/2: k=%d J=%d n0=%d' % (k, J, n0))
# Section 5.4
ok = all(((ka+F(1, 2))/2+(ka-F(1, 2))/2 == ka and 1-2*((ka+F(1, 2))/2) == -2*((ka-F(1, 2))/2)
          and (ka-F(1, 2))/2 > 0 and (ka+F(1, 2))/2 < ka) for ka in kas if ka > F(1, 2))
print('5.4 exponents:', ok)

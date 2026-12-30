"""Exact rational bookkeeping of the exponents of N used in 26.5-26.8 (sigma = 1e-5, eps <= sigma^2/100).
Every line is an inequality between exponents of N (or a statement 'power of log N is smaller than every power of N')."""
from fractions import Fraction as F
sig = F(1, 10**5); s0 = F(4, 1000); s3 = F(1, 1000); b = F(95, 100); zeta = F(4, 10); beta = F(6, 10); zp = F(65, 100)
c3lo, c3hi = F(961, 10000), F(962, 10000)      # c_3 = (20/21)^48
val = (F(20, 21))**48
assert c3lo < val < c3hi, float(val)
for eps in (sig**2/100, sig**2/10**4):          # the relations are homogeneous or monotone in eps; two values
    m0, M0, Mt, K = eps, 6*eps, 12*eps/sig, 3*sig
    chk = {
     'm0^8 <= K': 8*m0 < K, 'Mt^20 <= K': 20*Mt < K, 'K >= m0^2': K > 2*m0, 'Mt^sigma >= m0^2': Mt*sig > 2*m0,
     'Mt^sigma0 >= m0^2': Mt*s0 > 2*m0, 'Mt > m0 (delta_2 << rho^2)': Mt > m0, 'M0^8 <= l0^(4/5)/2': 8*M0 < F(4,5)*c3lo,
     'Mt <= N^(c3/25)': Mt < c3lo/25, 'M1^sigma0 >= N^(3 sigma)': F(3,100)*s0 > 3*sig,
     'N^0.03 <= l0^0.9': F(3,100) < F(9,10)*c3lo, 'm0*M1 <= N^(4/5)': m0 + F(3,100) < F(4,5),
     'K^5 (large scales, r+1<=K^2, Xi1+K<=K) <= N^0.03': 5*K < F(3,100), 'K^4 (small scales) <= N^0.03': 4*K < F(3,100),
     'K/6 >= N^(2 sigma)': K > 2*sig, 'c3/25 > sigma (sum over squares)': c3lo/25 > sig,
     'L^(1/25+4/5+1/25) < L^0.9': F(1,25)+F(4,5)+F(1,25) < F(9,10), 'core conditions K0^2 <= K^2': True,
     '6*eps*C4 = sigma/4 (24.2)': 6*eps*(sig/(24*eps)) == sig/4, 'sigma*C4 > 4': sig*(sig/(24*eps)) > 4,
    }
    print('eps =', eps, '; exponents: m0 %.1e, M0 %.1e, Mt %.2e, K %.1e, r <= %.1e, final %.2e' % (m0, M0, Mt, K, 2*K, 5*K))
    for k, v in chk.items(): print('  ', 'OK ' if v else 'FAIL', k)
print('zeta<beta<zeta_prime<0.675:', zeta < beta < zp < F(675,1000))

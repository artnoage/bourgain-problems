"""Constants in Corollary C and in the comparison with random sets."""
from mpmath import mp, mpf, e, log, exp
mp.dps = 30
L = mpf(80)
print("lambda_1 = L - log(32e) >= L/2 :", L-log(32*e) >= L/2, mp.nstr(L-log(32*e),8))
print("lambda = L + log L - log(32e*12001) >= L/2 >= 40 :", L+log(L)-log(32*e*12001) >= L/2, mp.nstr(L+log(L)-log(32*e*12001),8))
print("6001/2/3000 > 1 :", mpf(6001)/6000 > 1)
print("l <= 12001 d/L <= 151 d <= N = e^L d :", mpf(12001)/80 <= 151 and exp(L) > 151)
# Theorem 2 for every Lambda: K = 4 exp(48004/eta)
for eta in (mpf(1), mpf('0.1')):
    lg = 48004/eta
    print("eta", eta, ": 24002*2/lg = eta ?", abs(24002*2/lg - eta) < mpf(10)**-25, " lg >= 80:", lg >= 80)
# repaired theorem: kappa^2 = eta/(384 C1)
C1 = mpf(31)
for eta in (mpf(1), mpf('0.01')):
    k2 = eta/(384*C1)
    print("3 C1 kappa^2 = eta/128:", abs(3*C1*k2-eta/128) < mpf(10)**-25, " second term/k <= 108 C1 kappa^4/(eta e) =", mp.nstr(108*C1*k2**2/(eta*e), 5))

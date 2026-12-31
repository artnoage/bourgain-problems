# size of lambda_* forced by the count in Lemma 4.2(d) (comment in Section 11 of v2), theta=1/100
from mpmath import mp, mpf, log10, loggamma, log
mp.dps=30
th=mpf(1)/100
best=None
for i in range(0,60000,10):
    B=mpf(2200)*(i+1)*(i+2); eps=mpf('0.005')/B
    # 2*( 1 + 2*Gamma(1+1/theta)*eps^{-1/theta} + 1 ) <= 0.001*1.01^i*lam0     (the term 1/(eps lam0) is negligible)
    L=log10(2)+log10(2)+loggamma(1+1/th)/log(10)-log10(eps)/th+3-i*log10(mpf('1.01'))
    if best is None or L>best[0]: best=(L,i)
print('log10 lambda_* from Lemma 4.2(d): %.1f (worst step i=%d)'%(best[0],best[1]))

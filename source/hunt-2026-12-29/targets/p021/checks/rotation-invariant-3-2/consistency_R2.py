# Example 15 against the hypotheses (6.1) and (7.1) of [R2] (Theorems D and E): both must fail, since neither (i) nor (b) holds.
# One summand with N = 30, exact coefficients; row i=(h,sigma) with w_sigma = w~_sigma = 1 on the block considered.
from fractions import Fraction as F
P=[2,3,5]; N=30
psi=lambda n: sum(1 for p in P if n%p)
S=lambda h,n: 1/(1+F(2)**h*psi(n))
kap=lambda h,n: S(h,n)-S(h+1,n)                      # E(n)_{ii} for i=(h,sigma)
print("(6.1): Sum_{2^s<=n<2^{s+1}} n |second difference of E(n)_ii|, h=8, a lower bound for the left side of (6.1):")
print("   ", " ".join("s=%d: %.3g" % (s, float(sum(n*abs(kap(8,n+1)-2*kap(8,n)+kap(8,n-1)) for n in range(2**s,2**(s+1))))) for s in range(5,14)))
def r_over_w(h,n,H=60):                               # r_i(n)/w_sigma(n) without the factor sum_sigma' w~_sigma' in [1,3]
    x=float(psi(n))
    if x==0: return 0.0
    u=(2.0**h*x)**.5/(1+2.0**h*x)
    return u*sum((2.0**k*x)**.5/(1+2.0**(k+1)*x) for k in range(-H,H+1))
for h in (0,4,8,16,24):
    v=[r_over_w(h,n) for n in range(1,31)]
    print("(7.1): h=%2d: r_i(n) (without a factor in [1,3]) for N not dividing n: min %.2e max %.2e ; m_h = %d blocks" % (h, min(x for x in v if x>0), max(v), 1 if h<=0 else 2**(h//4)))
# Lemma 7 / (1.3) of [R2]: for E(n) != 0 some row has r_j(n) >= 1 (idempotent of norm >= 1); here sup over h
print("(1.3): min over n<=30, N not dividing n, of max_h r_(h,sigma)(n)/w_sigma(n) (lower bound, factor in [1,3] omitted): %.3f" % min(max(r_over_w(h,n) for h in range(-10,5)) for n in range(1,30)))

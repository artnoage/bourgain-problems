"""Second derivation of the lower bound for ||pi_h-pi_{h+1}|| (Step 4).
p_t = sum_A q^{|A|}(1-q)^{d-|A|} theta_{A^c}, q=e^{-t};   lam e^{-lam t}dt  ->  lam q^{lam-1}dq on (0,1).
So pi_h = sum_A beta_lam(|A|) theta_{A^c}, beta_lam(k)=lam B(k+lam,d-k+1), lam=2^{-h}, and |A| has the distribution function
Q_lam(m)=P(|A|<=m)=prod_{j=m+1}^d j/(j+lam).
Checks: (1) exact comparison with the masses computed from the definition (exact_example.py), for small sets of primes;
(2) ||pi_h-pi_{h+1}|| >= 2 (Q_{lam/2}(m-1)-Q_lam(m-1)-sum 1/P_a);  (3) the numbers for large d."""
from fractions import Fraction as Fr
from math import prod, comb, lgamma, exp, log
from itertools import combinations
from exact_example import mass_pi, count, norm_diff

def beta(lam,k,d):           # exact: lam*k-fold product: int lam q^{lam-1+k}(1-q)^{d-k} dq = lam (d-k)! / prod_{i=0}^{d-k}(lam+k+i)
    r=lam
    for i in range(0,d-k+1): r/= (lam+k+i)
    for i in range(1,d-k+1): r*=i
    return r
def Q(lam,m,d):
    r=Fr(1)
    for j in range(m+1,d+1): r*=Fr(j)/(j+lam)
    return r

for P in [(2,3),(3,5,7),(2,3,5,7),(11,13,17,19),(101,103,107,109,113)]:
    d=len(P)
    for h in range(0,5):
        lam=Fr(1,2**h)
        assert sum(comb(d,k)*beta(lam,k,d) for k in range(d+1))==1
        for m in range(d+1):
            assert sum(comb(d,k)*beta(lam,k,d) for k in range(m+1))==Q(lam,m,d)
        direct=mass_pi(h,P)
        for B in direct:     # mass of a point x whose set of components =1 is B : sum over A subset B of beta(|A|) / prod_{a not in A} P_a
            s=Fr(0)
            for r in range(len(B)+1):
                for A in combinations(B,r):
                    s+=beta(lam,r,d)/prod(P[a] for a in range(d) if a not in A)
            assert s==direct[B]
        nd=norm_diff(h,h+1,P)
        low=max(2*(Q(lam/2,m-1,d)-Q(lam,m-1,d)-sum(Fr(1,p) for p in P)) for m in range(1,d+1))
        assert nd>=low
        if h in (0,4): print(P,"h=",h,"norm",float(nd),">= lower bound",float(low))
print("mixture representation and distribution function: exact agreement")

# large d: 2*max_m (Q_{lam/2}(m)-Q_lam(m)) by lgamma; limit 1/2
def lQ(lam,m,d): return lgamma(d+1)-lgamma(d+1+lam)+lgamma(m+1+lam)-lgamma(m+1)
def best(h,d):
    lam=2.0**-h; b=0
    # u=(m/d) with u^{lam/2} about 1/2
    for x in [i/50 for i in range(0,151)]:
        m=int(d*exp(log(0.5)*2/lam*x))
        b=max(b,2*(exp(lQ(lam/2,m,d))-exp(lQ(lam,m,d))))
    return b
for h in (0,1,2,3):
    print("h=",h,[(f"d=1e{e}",round(best(h,10**e),4)) for e in range(1,13,2)])
# h=4: lgamma differences lose accuracy for huge d, use Stirling-type series via mpmath
import mpmath as mp
mp.mp.dps=60
def bestmp(h,d):
    lam=mp.mpf(2)**-h; b=mp.mpf(0)
    lq=lambda l,m: mp.loggamma(d+1)-mp.loggamma(d+1+l)+mp.loggamma(m+1+l)-mp.loggamma(m+1)
    for i in range(0,101):
        m=mp.floor(d*mp.e**(mp.log(mp.mpf(1)/2)*2/lam*i/50))
        b=max(b,2*(mp.e**lq(lam/2,m)-mp.e**lq(lam,m)))
    return b
for e in (4,6,8,9,10,12,20):
    print("h=4, d=1e%d:"%e, mp.nstr(bestmp(4,mp.mpf(10)**e),6))
t0=2**5*mp.log(2); print("the text: d(4) = 8 e^{2 t_0} =",mp.nstr(8*mp.e**(2*t0),5))

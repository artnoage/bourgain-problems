# Lemma 4.2, Steps A and B, for the real kappa0=1/100 and m0=400 (exact rational arithmetic in units of Omega):
# for p in [p*,3p*] there are m of both parities with m((1-k)Om+2)<=p<=m(Om-2), m<=4m0, and in the recursion p'=p m/(m+1)
# stays admissible and p1=p-p'+[0,2 log 2] stays in [(1-k)Om,Om].  Omega>=800 is the condition kappa0*Omega>=8.
from fractions import Fraction as F
import math,random
random.seed(2); k=F(1,100); m0=400; bad=0; tests=0; mmax=0
for Om in [F(800),F(801),F(1000),F(12345),F(10**6),F(10**9)]:
    ps=[m0*Om,3*m0*Om]+[m0*Om*(1+2*F(random.randrange(10**9),10**9)) for _ in range(20000)]
    for p in ps:
        lo=math.ceil(p/(Om-2)); hi=math.floor(p/((1-k)*Om+2)); tests+=1
        if hi-lo<1: bad+=1
        mmax=max(mmax,hi)
        for m in (lo,lo+1):
            q=p; ok=m*((1-k)*Om+2)<=q<=m*(Om-2)
            step=q/m
            ok&=((1-k)*Om<=step) and (step+F(13863,10000)<=Om)   # p-p'=p/(m+1) is the same number p/m at every level
            if not ok: bad+=1
print('tests',tests,'failures',bad,'largest m used',mmax,'<=',4*m0)

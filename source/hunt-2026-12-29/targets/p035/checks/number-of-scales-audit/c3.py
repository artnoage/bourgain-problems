# (1.2), exact rational jets of order k-1 in d=1: |d^a(P_y-P_y')(x)| <= c_3 |y-y'|/R R^(k-a), c_3=2^(k-1) e
from fractions import Fraction as F
import random, math
random.seed(11)
for k in (1,2,3,4):
    worst=0
    for it in range(3000):
        R=F(1); y=F(0); yp=F(random.randint(1,2000),1000); x=F(random.randint(-1000,1000),1000)
        if random.random()<.5: yp=yp/F(10)**random.randint(0,4)
        rho=yp
        d=[F(random.choice([-1,1]))*rho**(k-i) for i in range(k)]      # d^i(P_y-P_y')(y), extreme values
        for a in range(k):
            v=abs(sum(d[a+b]*(x-y)**b/F(math.factorial(b)) for b in range(k-a)))
            worst=max(worst,float(v/rho)/(2**(k-1)*math.e))
    print("k=%d largest ratio to the bound: %.4f"%(k,worst))

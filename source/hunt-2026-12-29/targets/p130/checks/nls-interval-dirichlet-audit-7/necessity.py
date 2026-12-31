# f'(0) = 0: the coefficient of |q_1|^{2(p-1)} q_1 q_8 conj(q_4 q_7) in <|u|^{2p+2}>, u = sqrt2 sum q_j sin jx, is c_p = 2^{p+1} * mult * <sin^{2p-1}x sin8x sin4x sin7x>.
# Exact: Laurent polynomials in z=e^{ix}; closed formula with m=p-1:
#   <sin^{2m}x * sin x sin8x sin4x sin7x> = (1/8) 4^{-m} [ -C(2m,m-1)+C(2m,m-3)-C(2m,m-5)-C(2m,m-6)+C(2m,m-9)+C(2m,m-10) ]  (< 0 for all m>=1, = 0 for m=0)
from fractions import Fraction as F
from math import comb, factorial
def C(n,k): return comb(n,k) if 0<=k<=n else 0
def mul(a,b):
    r={}
    for i,x in a.items():
        for j,y in b.items(): r[i+j]=r.get(i+j,0)+x*y
    return r
def sin(j): return {j:1,-j:-1}          # 2i sin(jx)
def mean(m):                            # mean of sin^{2m+1}x sin8x sin4x sin7x; (2i)^{2m+4}=(-4)^{m+2}
    a={0:1}
    for _ in range(2*m+1): a=mul(a,sin(1))
    for j in (8,4,7): a=mul(a,sin(j))
    return F(a.get(0,0),(-4)**(m+2))
ok=True
for m in range(0,61):
    f=F(-C(2*m,m-1)+C(2*m,m-3)-C(2*m,m-5)-C(2*m,m-6)+C(2*m,m-9)+C(2*m,m-10),8*4**m)
    ok&=(mean(m)==f) and (f<0 if m else f==0)
print("closed formula = exact mean, and negative for m=1..60 (zero for m=0):",ok)
p=2; mult=F(factorial(p+1),2)*factorial(p+1)   # q_1^2 q_8 : 3!/2! ; conj q_1 q_4 q_7 : 3!
print("p=2: coefficient in (f_2/3)<|u|^6> =", F(1,3)*2**(p+1)*mult*mean(1), "f_2  (interval_nf: -3/2)")

# (4.11),(4.13) exact check with rational exponents; tau_j=2^{-t_j}, all logs base 2
from fractions import Fraction as Fr
import random
random.seed(2); bad=0
for trial in range(200000):
    m0=random.randint(4,3000); n=random.randint(0,12); m=m0
    for _ in range(n): m=-((-5*m)//4)
    m1=-((-5*m)//4)
    k=random.randint(1,4)
    t=[Fr(random.randint(0,4*m1*10),10)+m0 for _ in range(k)]   # tau_j=2^-t <= 2^-m0
    gn=max([Fr(0)]+[x-m for x in t]); gn1=max([Fr(0)]+[x-m1 for x in t])   # log2 g_n(l), g_{n+1}(l)
    fac=3+m-Fr(99,100)*m1
    lhs=gn1+min(Fr(0),fac+gn); rhs=fac+gn
    if lhs>rhs: bad+=1
    # b_{n,j}: smallest i>=0 with t+i>=m
    for x in t:
        i=0 if x>=m else -((-(m-x))//1)
        lb=-(x+i)                 # log2 b
        if not (lb<=-m and -lb<=1+m+max(Fr(0),x-m)): bad+=1
print("(4.11),(4.13): violations",bad)

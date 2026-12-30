# Remark 3.2: for which m does the two-sided bound of Theorem 2 leave room for an integer multiple of |Q|^2 ?
from mpmath import mp, mpf, sqrt, pi, ceil, floor
mp.dps=40
Qlo=mpf('11.7008965245596538'); Qhi=mpf('11.7008965245596540')
exc=[];ex_small=[]
import sys
for m in range(1,20001):
    lo=8*sqrt(3)*pi*m
    hi=lo/(1-mpf(1)/(3*m*m))
    a=lo/Qhi; b=hi/Qlo
    k=floor(a)+1
    if k<=b:
        exc.append(m)
print(len(exc),exc[:60])

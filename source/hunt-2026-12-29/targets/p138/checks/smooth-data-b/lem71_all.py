# Lemma 7.1 case (2): minimal value of sum k_j under the negation of the claim, k_i=1 (N=<i> is the worst case)
import numpy as np, math
mn=(9e9,None)
J=np.arange(1,200001,dtype=float); S=np.concatenate([[0],np.cumsum(J**-0.5)])
for i in range(1,200001):
    lo=math.ceil(i/100)              # smallest positive <j> with <j> >= i/100
    # modes with <j> >= i/100, |j|<=i, j != i
    cnt=2*(i-max(lo,1)+1)-1+(1 if 1>=i/100 else 0)   # j=0 has <0>=1
    pos=1+0.5*cnt
    # modes with <j> < i/100
    hi=lo-1                          # |j|=1..hi
    neg=0.0
    if 1<i/100: neg+=math.sqrt(i)    # j=0
    if hi>=1 and 1<i/100: neg+=2*math.sqrt(i)*S[hi]
    r=(pos-neg)/i
    if r<mn[0]: mn=(r,i)
print('min over i<=200000 of (min possible sum k_j)/(k_i <i>) =',mn)

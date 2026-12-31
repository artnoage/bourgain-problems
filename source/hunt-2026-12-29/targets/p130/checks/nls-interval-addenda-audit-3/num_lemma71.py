#!/usr/bin/env python3
"""Lemma 7.1, case (2): the contradiction needs, for all i>100,
 (N)  1+#{j!=i: i/100<=j<=i}/2 - sum_{0<=j<i/100} (i/<j>)^{1/2} > 0 ;  (DN) the same with odd i,j.   (elementary; exact counts, float sums)"""
import math
def test(odd,imax):
    worst=1e9;S=0.0 if odd else 1.0;nextj=1;step=2 if odd else 1
    for i in range(101,imax+1,step):
        while nextj*100<i: S+=nextj**-0.5; nextj+=step
        lo=-(-i//100)
        if odd and lo%2==0: lo+=1
        cnt=(i-lo)//step            # j in [i/100,i), admissible
        v=(1+cnt/2-math.sqrt(i)*S)/i
        if v<worst: worst=v;wi=i
    return worst,wi
print("(N) : min over 100<i<=10^6 of (...)/i =",test(False,10**6))
print("(DN): min over 100<i<=10^6 of (...)/i =",test(True,10**6))

# coefficients for f(y)=y: P_{4,0}, P_(4), hat F_(1) = P_(4)/D
from fractions import Fraction as Fr
from collections import Counter
from classG import ks
def k0(L):
    k=Counter()
    for n,s in L: k[n]-=s
    return not any(k.values())
def P40(L):
    c=Counter(L); return Fr(-1,12) if len(L)==4 and k0(L) and len(c)==2 else Fr(0)
def Pn(L): return Fr(0) if len(L)!=4 or k0(L) else Fr(1,12)
def F1(L): return Fr(0) if len(L)!=4 or k0(L) else Fr(1,12)/ks(L)[2]

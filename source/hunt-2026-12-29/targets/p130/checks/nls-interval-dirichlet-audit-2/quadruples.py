# Enumeration of all quadruples a<c<=d<b<=B with a^2+b^2=c^2+d^2; exact integer / rational checks of Lemma 3.11(a) and (3.20)
import sys
from fractions import Fraction as Fr
from math import isqrt
B=int(sys.argv[1]); Bl=int(sys.argv[2])
reps={}
for x in range(1,B+1):
    for y in range(x,B+1):
        reps.setdefault(x*x+y*y,[]).append((x,y))
n=0; mn=(10,None); mn2=(10,None); mx3=(0,None); mn320=(10**9,None); bad=0; nn=0
for s,l in reps.items():
    if len(l)<2: continue
    l.sort()
    for i in range(len(l)):
        for j in range(i+1,len(l)):
            a,b=l[i]; c,d=l[j]     # a<c<=d<b
            assert a<c<=d<b
            n+=1
            kz=Fr((a*a+b*b)*(c*c-a*a)*(d*d-a*a),(a*b*c*d)**2)
            r=float(kz*a**4)
            if r<mn[0]: mn=(r,(a,b,c,d))
            if b<=Bl:
                nn+=1
                assert kz==Fr(1,a*a)+Fr(1,b*b)-Fr(1,c*c)-Fr(1,d*d)
                P=[Fr(1,a**(2*k))+Fr(1,b**(2*k))-Fr(1,c**(2*k))-Fr(1,d**(2*k)) for k in range(1,7)]
                if not all(p>0 for p in P): bad+=1
                q=float(P[1]*a*a/kz)
                if q>mx3[0]: mx3=(q,(a,b,c,d))
                for L in ([1,a-1] if a>2 else ([1] if a==2 else [])):
                    G=lambda j:Fr(1,(j-L)**2)+Fr(1,(j+L)**2)
                    v=float((G(a)+G(b)-G(c)-G(d))/kz)
                    if v<mn320[0]: mn320=(v,(a,b,c,d,L))
print("quadruples with b<=",B,":",n," min of a^4 kappa.z:",mn)
print("exact checks for b<=",Bl,":",nn," quadruples with a wrong sign of some sum kappa_j j^{-2k}, k=1..6:",bad)
print(" max of a^2 sum kappa_j j^-4 / kappa.z (text: <=3):",mx3,"  min of sum kappa_j G_l(j^2)/kappa.z for l=1,a-1 (text: >=2):",mn320)

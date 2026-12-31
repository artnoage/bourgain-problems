# F9: exact examples (Fractions) with 6 and with 4 critical orbits for d=3; the count is repeated with the independent routine of follow.py
from fractions import Fraction as F
import numpy as np
from follow import counts
# type II: kappa=0, sigma=(-3/10,2/5,1/2), c=-4/5
k=F(0); s=(F(-3,10),F(2,5),F(1,2)); c=F(-4,5); S=sum(s); assert c*c+S*S==1
r=[abs(x) for x in s]; e2=s[0]*s[1]+s[1]*s[2]+s[2]*s[0]
# r0 r1 r2 e^{-i delta}=(c-iS)(i s0)(i s1)(i s2)=(c-iS)(-i) s0 s1 s2
p=s[0]*s[1]*s[2]; re=-S*p; im=-c*p; q=r[0]*r[1]*r[2]; cd,sd=re/q,-im/q; print('cos delta, sin delta',cd,sd); assert cd**2+sd**2==1
f=(r[0]*r[1])**2+(r[0]*r[2])**2+(r[1]*r[2])**2-2*q*cd; J2=(1-sum(x*x for x in r))**2-4*f
print('II: r',r,'e2',e2,'f',f,'J^2',J2,' formula (5.11):',(k*k-e2)*(3*k*k-2*c*k-e2),(c-k)**2*((c-k)*(c+3*k)+4*e2))
print('   count (independent routine):',counts([[*map(float,r),float(np.arctan2(float(sd),float(cd)))]]))
r=[F(1,5),F(2,5),F(1,2)]; q=r[0]*r[1]*r[2]; f=(r[0]*r[1])**2+(r[0]*r[2])**2+(r[1]*r[2])**2-2*q; J2=(1-sum(x*x for x in r))**2-4*f
print('I : r',r,'delta=0, 1/r0-1/r1-1/r2 =',1/r[0]-1/r[1]-1/r[2],'f',f,'J^2',J2); print('   count:',counts([[*map(float,r),0.0]]))

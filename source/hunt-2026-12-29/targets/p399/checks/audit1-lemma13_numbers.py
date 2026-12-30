# Check of all elementary numbers in the proof of Lemma 1.3 (units (rho H)^{1/2} = 1).
from mpmath import mp, mpf, sqrt, iv
import numpy as np
mp.dps = 30
def T(E): return sqrt(E+8)-sqrt(E+1)
def J(E):
    a = mpf(3)/8
    return 2*sqrt(E+a) if E<=a else sqrt(E+a)-sqrt(E-a)
def hull(E):
    a = mpf(3)/8
    return sqrt(E+8)+sqrt(E+a) if E<=a else sqrt(E+8)-sqrt(E-a)
r1=mp.inf; r2=0; r3=0; rJ=0
Es=[mpf(-3)/8+mpf(k)/1000 for k in range(0,751)]+[mpf(3)/8+mpf(10)**(mpf(k)/200)*mpf('1e-6') for k in range(0,3000)]
for E in Es:
    t=T(E); j=J(E); h=hull(E)
    if j>0: r1=min(r1,t/(j/2))
    r2=max(r2,h/t); r3=max(r3,3*t)
    if E>1: rJ=max(rJ, j*sqrt(E)/(mpf(3)/4))
print('min |T|/(|J|/2) =',mp.nstr(r1,8),' (needs >=1)')
print('max |hull|/|T|  =',mp.nstr(r2,8),' (needs <=3)')
print('max 3|T|        =',mp.nstr(r3,8),' (needs <=6)')
print('max |J|E^{1/2}/(3/4), E>1 =',mp.nstr(rJ,8),' (needs <=1)')
print('E=3/8: |T|=',mp.nstr(T(mpf(3)/8),8),' |J|=',mp.nstr(J(mpf(3)/8),8),' hull=',mp.nstr(hull(mpf(3)/8),8))
print('E=-3/8: |T|=',mp.nstr(T(-mpf(3)/8),8))
E=mpf(3)/8+mpf('1e-20'); print('E->3/8+: |T|/|J|=',mp.nstr(T(E)/J(E),8),' hull/T=',mp.nstr(hull(E)/T(E),8))

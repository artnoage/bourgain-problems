# quick numerical check of the elementary inequalities in Section 2 (evidence only)
from math import *
import random
random.seed(1)
# (mean value) 1/L int (1-cos(b+s b')) ds >= 0.009 b^2, |b|<=1/4 ; x=|b'|L/2
worst=9
for i in range(1,251):
    b=i/1000
    for sgn in (1,-1):
        for k in range(0,40001):
            x=k*0.0005 if k<20000 else 10+(k-20000)*0.01
            m = 1-cos(b+sgn*x)*(sin(x)/x if x>0 else 1.0)
            worst=min(worst,m/b**2)
print("min mean/b^2 =",worst)
# 1-|sin x|/x >= 0.15 min(1,x^2)
print("min (1-|sin x|/x)/min(1,x^2) =",min((1-abs(sin(x))/x)/min(1,x*x) for x in (k*1e-3 for k in range(1,200000))))
# 1-cos t >= 0.4 t^2 for |t|<=1
print("min (1-cos t)/t^2 on (0,1] =",min((1-cos(t))/t**2 for t in (k*1e-3 for k in range(1,1001))))
# Lemma 2.3 (a): chi in [0,2], G in [0,0.006], a in [0.979,1.02]
w1=w2=-9; w3=9
for _ in range(400000):
    chi=2*random.random()**2; G=0.006*random.random(); a=0.979+0.041*random.random()
    eta=0.99*G+0.07*chi; tau=0.8*eta
    nb=-chi/10+tau; b2=2*chi/100+tau*tau-tau*chi/5
    # upper bound of H(P_i+beta,X)-1/2
    w1=max(w1,a*nb+0.505*b2-(0.995*G-0.005*b2))
    bv=chi/10+tau*(1-chi)
    if chi+G>0: w3=min(w3,(bv)/(chi+G))
print("max of H(P_i+beta)-1/2 (must be <=0):",w1," min beta.v/(chi+G) (must be >= 1/50):",w3)
# Lemma 2.3 (b)
w=0
for _ in range(400000):
    c=0.5+0.5*random.random(); s=sqrt(1-c*c); a=0.979+0.041*random.random(); G=0.006*random.random(); b=1.2*random.random()
    lhs=(c/a)*(1.01*G-0.492*b*b)+s*b
    d=s*s+G
    if d>1e-12: w=max(w,lhs/d)
print("max of (P-P_i).v/(sin^2+G) (must be <=2):",w)
# constants of Section 2
c1=160**-4; c2=1e-4*c1; cs=1e-9*c1*c2**2
print("1/25/(5000^2) =",1/25/5000**2," vs 0.21e-9 ;  delta_* <=",13*(1e-8)**(1/3), " 825^(1/3) =",825**(1/3), " (8*51/0.495) =",8*51/0.495)
print("sqrt(23/12) =",sqrt(23/12)," 0.979/1.385 =",0.979/1.385, " 0.99/1.02 inverse =",1.02/0.99, " pi/1.02 =",pi/1.02)

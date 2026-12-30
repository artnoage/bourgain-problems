# Section 7 with free parameters nu=alpha^{-c}, varkappa=nu^{-A}, light with b<=alpha^{-c'}, nu_1=nu^{b1}: exact check of the conditions.
from fractions import Fraction as Fr
def conds(p,A=Fr(10),b1=Fr(1,16)):
    q=p/2; c=(2-q)/100; c5=c/2**8; cp=28*c/(q-1)
    return {
     "low part  (4+2A)c < 2-q":            (2-q)-(4+2*A)*c,
     "generic   A(q-1/10) >= 4":           A*(q-Fr(1,10))-4,
     "light     c'(q-1)/2 >= (4+A(2-q))c": cp*(q-1)/2-(4+A*(2-q))*c,
     "Stage 2   (8A+1)c+2c_5 < 1":         1-(8*A+1)*c-2*c5,
     "Stage 1   (1/4-2b1)c-4c_5 >= c/64":  (Fr(1,4)-2*b1)*c-4*c5-c/64,
     "Stage 2   b1 c-2q c_5 > c/64":       b1*c-2*q*c5-c/64 }
grid=[2+Fr(2*k,400) for k in range(1,400)]+[2+Fr(1,10**6),4-Fr(1,10**6)]
for name in conds(Fr(3)): print(f"{name:42s} min over the grid = {float(min(conds(p)[name] for p in grid)):.3e}")

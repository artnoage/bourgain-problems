# exact rational check of all relations between the exponents in (6.1), (7.1), (7.2), (8.1), (8.2)
from fractions import Fraction as F
import math
c3=(F(20,21))**48
for i in (1000,1001,5000,10**6):
    for Cint in (3,10,60,1000):
        g3=F(1,i); r0=g3; s0=F(1,2*i); s=s0/100; Cs=Cint+8
        for ea in (F(1,4),F(1,50),F(1,10**4)):
            eps=r0*min(s*s/50,ea/40,F(1,50*Cs)); e2=3*eps/r0
            U=4+math.ceil(20*(1+g3)*Cint)
            assert e2/ea<=F(3,40)<c3 and e2*Cs<=F(3,50)<F(4,5)*c3          # M_0^{1/eps_a}<=l_0, M_0^{C_s}<=l_0^{4/5}/2
            assert 2*e2/s<=6*s/50<c3/25 and 2*e2/s<F(1,100)                  # Mtilde<=N^{c3/25}, N^{0.01}
            assert F(3,100)*s0==3*s and eps*Cs<F(1,100) and e2>=eps and 2*eps<=3*s
            assert e2*r0==3*eps>eps                                          # 2exp(-M_0^{rho_0})<=rho^2
            assert c3/25>2*s and F(4,100)+F(8,10)+F(4,100)<F(9,10) and F(3,100)<F(9,10)*c3
            assert 6*s+F(2,100)<=F(25,1000)                                  # K^2 Xi
            C4=s/(4*e2); assert s*C4>=F(50,12)>4
            K1=20/(s*s*r0); assert K1*s*r0/4==5/s and 2/s<5/s
            assert e2<c3/2 and e2<F(1,5) and c3-F(3,100)>F(1,960)
            assert 65<=U<=5+40*Cint
print("c3 =",float(c3),"; all relations hold for the tested (i, C_int, eps_a)")

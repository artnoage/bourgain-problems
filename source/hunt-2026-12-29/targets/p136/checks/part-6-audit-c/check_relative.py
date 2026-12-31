# size of the relative changes in Theorem 12 (limit eps -> 0, rho -> 0)
from fractions import Fraction as Fr
from math import sqrt
SD=[1,2,3,5,8,10,11,12]; SY=[13,14,15,17,20,22,23,24]
def S(r,J=400):
    s=0
    for j in range(J):
        s+=6*2.0**(-j)*(sum((24*j+n)**r for n in SD)+sum((24*j+n)**r for n in SY))
    return s
# change of the momentum: from v0/|v0| to vN/|vN|
a0=1/sqrt(4/3); aN=1/sqrt(11/6)
ch5=(439200+219600)*aN-439200*a0
ch4=1440*3*aN-1440*2*a0
print("mu_N=",aN," change of J_n, n in S(Y_0): +-",2*0.5*aN," relative ",aN/6)
print("sum n^5 J^0 =",S(5)," change",ch5," relative",ch5/S(5))
print("sum n^4 J^0 =",S(4)," change",ch4," relative",ch4/S(4))
print("sum n   J^0 =",S(1),"  (J_0 ~ 2 pi kappa * this, constant)")

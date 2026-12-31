# exponents in Lemma 8.1 with the numbers of S.4, exact rational arithmetic; per unit x (additive constants separately)
from fractions import Fraction as F
g=F(1,10**4); mu=F(1,1000)
a=F(98999,100000)          # a_j <= 2^{-a x^-}
def check(xm,xp):          # xm=x^-/x, xp=x'/x
    G=max(F(0),F(495,1000)*xm-F(6,10)*xp)
    out={}
    # (8.1) case 1 is possible only if a*xm <= (1.2+g+2e-7) xp
    if a*xm<=(F(12,10)+g+F(2,10**7))*xp:
        out['c1']=F(1,10**4)-G            # need alpha=1 <= 2^{-G+1e-4 x}
    # case 2: 0.6(x-x')>=G
    out['c2']=F(6,10)*(1-xp)-G+F(1,10**4)
    # case 3: exponent -a/2 xm+0.6xp+1e-7 (and <=0) against -G+1e-4
    e=min(F(0),-a/2*xm+F(6,10)*xp+F(1,10**7))
    out['c3']=(-G+F(1,10**4))-e
    # conclusion
    e4=-F(2385,1000)*xp-4*G+F(6,10**4)
    e6=-F(2385,1000)*xp+F(120021,10**5)-F(12,10)*xp-6*G+F(6,10**4)
    out['r4']=-F(1965,1000)-e4
    out['r6']=-F(175383,10**5)-e6
    return out
mn={}
N=4000
for xm in (F(999,1000),F(9995,10000)*F(1),F(1000,1001),F(1)):
    for i in range(0,N+1):
        xp=xm*F(i,N)
        for k,v in check(xm,xp).items():
            if k not in mn or v<mn[k][0]: mn[k]=(v,xm,xp)
for k,v in mn.items(): print(k,float(v[0]),'at x^-/x=%.6f x\'/x=%.6f'%(float(v[1]),float(v[2])))
print('0.1753 margin per x:',0.175383-0.1753)

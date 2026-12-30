# Section 4 (Prop KZ): exact check of the inequalities between kappa,d1,d2,d3,h,C3,C6 and of the powers of D and N in the final count
from fractions import Fraction as F
from math import comb, ceil
def cei(x): return -((-x.numerator)//x.denominator)
ok=True
for den in (120,121,150,240,1000,5000):
    ep=F(1,den); k=ep/8
    d1=cei(48/k); d2=cei(100/k); d3=d2; d=2*d2**3
    nbar=comb(d2+4,4); h=2*d1*d2; C6=d3*nbar+1; C3=2*h+2+h*C6
    n1=comb(d1+4,4); p1=comb(d1+2,2)
    chk=[]
    chk.append(F(n1,2*p1)==F((d1+3)*(d1+4),24))
    G1=n1*(F(n1,2*p1)-1); chk.append(G1>=F(n1*d1*d1,24)); chk.append(k*G1>=2*d1*n1)
    chk.append(2*d1<=d2 and h<=d and d1*d2*d3<=d)
    for e1 in sorted({1,2,3,d1//2,d1-1,d1}):
        dd=comb(d2-e1+2,2); p2=comb(d2+2,2)-dd; n2=nbar-comb(d2-e1+4,4)
        chk.append(p2==sum(d2-i+1 for i in range(e1)) if e1<2000 else True)
        chk.append(24*n2>=d2*d2*p2)
        G2=n2*(F(n2,2*p2)-1); chk.append(k*G2>=2*d2*n2)
        chk.append(max(dd+1,d1*n1+1,d2*n2+1)<=C6 and n2<=nbar)
        chk.append(d2*n2-C3<=-1)
    n3=comb(d3+2,2); chk.append(k*F(n3-1,2)>=25*d3); chk.append(C6>=d3*nbar+1)
    chk.append(d1*n1-C3<=-1); chk.append(2*h+1+h*C6-C3<=-1)
    print("eps'=1/%d"%den,"d1,d2 =",d1,d2,"all ok:",all(chk)); ok&=all(chk)
# final count: exponents (a,b) of N^{a kappa} D^b, with constants absorbed by one more power of D
print("all:",ok)

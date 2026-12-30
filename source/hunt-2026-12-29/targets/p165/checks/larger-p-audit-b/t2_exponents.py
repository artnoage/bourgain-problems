# Exact check of all exponents used in Section 2 and in the proofs of A', D', E'. gamma=min(1,p-1), 0<delta<=gamma/1000.
# Every condition is affine in delta for fixed p, so delta in {gamma/1000, gamma/10^9} plus affinity covers the range (strict inequalities with a margin c*delta).
from fractions import Fraction as Fr
ps=[1+Fr(i,200) for i in range(1,200)]+[2+Fr(i,20) for i in range(0,400)]+[Fr(10**4)]
n=0
for p in ps:
    g=min(Fr(1),p-1); k0=g/100; g2=Fr(48,100)*g; Cs=12*p/g
    for d in (g/1000,g/10**9):
        g1=g*(Fr(1,2)-d)
        T=[]
        T.append(g1>=Fr(499,1000)*g)                       # (1.3)
        T.append(g1-k0/2>=g2)                              # Case 2 of (2.5): loss (N'/N)^{k0/2}
        T.append(g1>=g2)                                   # Case 1
        T.append(-g1+d < -g/2+3*d)                         # Case 3, N=R and N<=R/2 (logs absorbed)
        T.append(Fr(-3) < -g/2+3*d)                        # tails R^-3
        # (e): mollification at s0=Lambda^{-10p/g}
        T.append(p-10*p/g*g/5<=0 and p-10*p/g*g1<=0)       # |b-b_sharp|<=C
        # (f): powers of Lambda with N0>=Lambda^{Cs}/2, Cs=12p/g
        e=[p-Cs*g2/2, 10*p/g+p-Cs, 20*p/g+p-2*Cs, p-2*Cs, 2*p-Cs*(2+g2), 2*p-2*Cs]
        T.append(all(x<0 for x in e)); T.append(e[0]==p-Fr(288,100)*p and e[1]==p-2*p/g and e[2]==p-4*p/g)
        T.append(-g+6*d < -g+7*d)                          # Lambda^2 R^{-g+6d} <= R^{-g+7d}
        # Theorem C', (2.11)
        T.append(g/4-g+8*d < -Fr(3,4)*g+9*d and -g+7*d < -g+8*d)  # Prop.1 with the factor R^{g/4}
        T.append(-Fr(3,4)*g+9*d<0 and 2*(-Fr(3,4)*g+9*d) < -g+8*d and -1+2*d<0 and 2*(-1+2*d)+1 < -g+8*d)
        T.append(Fr(-6) < -g+8*d)
        # k=1: R_(1) L^{-2eta} with L^{eta}>=R_(0)^8>=R_(1)^16 -> 1-32 ; R_(1)^{-7}
        T.append(1-32<-6 and -7<-6)
        # (2.12): M=R_n^{g/8}, alpha+1/2<1
        T.append(g/8-Fr(3,8)*g+5*d < -g/5)
        # E'
        if p>5:
            a=(p+3)/(p-5); dd=Fr(1,1000)
            T.append(2*(p-1)/(p+3)==1+1/a)
            T.append(Fr(1,4)-1+7*dd < -Fr(3,4)+8*dd and Fr(1,16)-Fr(3,8)+4*dd < -Fr(1,4))
            T.append(-Fr(1,2)+dd < -Fr(2,5) < -Fr(1,3) and Fr(1,4)*8 > Fr(1,3))   # R^{-1/4}<=M0^{-2}<=M0^{-1/3}
        # D1
        dp=g/1000
        T.append(g/4-g+7*dp < -Fr(3,4)*g+8*dp and -Fr(3,8)*g+4*dp<0)
        assert all(T),(p,d,T); n+=1
# remark on (Y2) and (0.4) for p<=5
assert all((Fr(1,2)<=1/(p-1))==(p<=3) for p in ps) and all((2*(p-1)/(p+3)<=1)==(p<=5) for p in ps)
# alpha: delta<=(1/2-alpha)/4 -> alpha-1/2+delta<=-3 delta
for i in range(0,50):
    al=Fr(i,100); d=(Fr(1,2)-al)/4; assert al-Fr(1,2)+d<=-3*d
# integer parts: R_n>=R_0^{2^-n}/4 etc. (exact integers): dyadic rounding
import math
def ld(x_num_exp): return 2**math.floor(x_num_exp)      # largest dyadic number <= 2^{x}
for e0 in range(8,400):
    R=[Fr(2)**e0]; ex=[e0]
    for k in range(1,5):
        ex.append(ex[-1]//2)                            # largest dyadic <= (2^e)^{1/2}
        assert 2*ex[-1]<=ex[-2]<=2*ex[-1]+2 and ex[-1]>=Fr(e0,2**k)-2
# log(R_k+|x|)<=3 log(R_{k+1}+|x|):  4R^2+x <= (R+x)^3 for R>=4, x>=0
for r in range(2,12):
    Rr=2**r
    for x in range(0,3000,7): assert 4*Rr**2+x<=(Rr+x)**3 and 2+Rr**2<=Rr**3 and Rr+Rr**2<=Rr**3
print('all exponent conditions verified for',n,'pairs (p,delta)')

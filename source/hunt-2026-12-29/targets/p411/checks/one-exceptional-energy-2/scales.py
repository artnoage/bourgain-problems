# Exponents alpha of LL = log A: quantity X = exp(-(const) LL^alpha) or X = LL^alpha. Every comparison used in Sections 5-7 (exact fractions).
from fractions import Fraction as F
def check(A0):
    A0=F(A0); d1=1/(100*A0); k=d1; rho=2*k; kap=60*A0+1000; s=2*A0+30; T1=F(1,20); T3=A0+20; T2=T3+3*A0; l=A0
    sig=F(1,40); vs=F(1,30); r3=A0+10; TT=A0+15
    L=[]
    def gt(name,a,b): L.append((name,a>b))
    gt('5.1 claim: LL^{1/45} >> K_{2M+1} (2 d1 A0)',F(1,45),2*d1*A0)
    gt('5.1 error e^{-3 gamma kappa} << l',kap,F(1,45)); gt('5.1 sigma << l',sig,F(1,45)); gt('5.1 |compl T_flat| << l',TT,F(1,45)); gt('5.1 (log k0)^2 >> LL^{1/45}',2,F(1,45))
    gt('(5.1) rho_flat << exp(-k_A^{1/2})',rho,k/2); gt("(5.1') kappa^{0.8} >> s",F(8,10)*kap,s); gt("(5.1') s >> l_{4N0}",s,l)
    gt('5.2(a) kappa^{0.86} >> s^2 (inside r1)',F(86,100)*kap,2*s); gt('5.2(c) vs << rho_flat',vs,rho); gt('5.2(c) vs << sigma',vs,sig)
    gt('5.2(c) kappa >> LL (norms)',kap,1); gt('5.2(d) e^{-s} << vs',s,vs); gt('5.2(d) s >> l_M',s,l); gt('5.2(e) kappa >> s',kap,s)
    gt('5.3 T1 >> k_A',T1,k); gt('5.3 T1 >> LL^{1/30} (vs >= 3e^{-T1/C})',T1,vs); gt('5.3 d << sigma^4',T1,sig); gt('5.3(d) kappa^{0.89} >> LL^{1/40}',F(89,100)*kap,sig)
    gt('5.4 T>=LL^{1/10} >> T1',F(1,10),T1); gt('5.4 LL^{1/10} >> LL^{1/30}',F(1,10),vs); gt('5.4 kappa >> T3',kap,T3)
    gt('5.5 r4 << 1/A',T3,1); gt('5.5(b) T3 >= l_{2A}',T3,l); gt('5.6 kappa^{1/2} >= T2',F(kap,2),T2)
    gt('6 T2 >> LL',T2,1); gt('6 kappa^{1.6} >> T2',F(16,10)*kap,T2); gt('6 st.3 r4 << r3^3',T3,r3); gt('6 st.3 kappa^{0.85} >> LL^{A0+10}',F(85,100)*kap,r3)
    gt('6 st.3 |compl T_flat| << r3^3',TT,r3); gt('6 st.3 r3 << 1/A',r3,1); gt('6 st.2 |compl| << r2',TT,1); gt('6 st.3 e^{-gamma kappa} << r3^3',kap,r3)
    gt('6 log h <= LL <= |n1|',F(16,10)*kap,1); gt('7.1 kappa^{0.01} >= LL^{10}',F(kap,100),10-F(1,10**9)); gt('7.2 r3 << d^{104}',r3,T1); gt('7.2 mu: r3^{1/2} << sigma',r3,sig)
    gt('7.3 d2 << exp(-LL^{1/45})',T1,F(1,45)); gt('7.3 LL >> LL^{1/45}',1,F(1,45)); gt('7.3 LL >> LL^{1/20} (d^{-7} << A^{1/200})',1,T1)
    return L
bad=0
for A0 in [2+F(j,20) for j in range(0,2001)]+[1000,10000]:
    for n,ok in check(A0):
        if not ok: bad+=1; print('FAIL',A0,n)
print('comparisons per A0:',len(check(2)),' failures:',bad)
# powers of A
P={'M2':F(40,100),'N0':F(50,100),'boxes':F(45,100),'n1':F(1,100),'M3':F(35,100)}
print('A^0.4-A^0.01=0.39 > 0.385 > 0.383 > 0.38 > 0.35:', F(39,100)>F(385,1000)>F(383,1000)>F(38,100)>F(35,100), '| 0.45*1.01 < 0.49:', F(45,100)*F(101,100)<F(49,100), '| k0^2=A^0.1<=N0:',F(1,10)<=F(1,2))

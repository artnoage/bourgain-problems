"""All inequalities used in the second derivation (Section 4 of the report), in logarithms, for sample constants."""
from math import log, floor, ceil, sqrt, exp, log1p
def lse(*a):
    m=max(a); return m+log(sum(exp(x-m) for x in a))
def check(L,p,Cs,g,al,lam=1.0,nu=1.0,Cloc=1.0,C1=1.0):
    c0=1/(48*p*Cs); K=floor(c0*L/log(L))
    if K<1: return None
    m=2*p*K+2; r=ceil(2/g*(K+2)*L); R=8*(K+1)*r; n=2*R+1
    lk=-L/4; lth=-(K+2)*L; lgam=-2*Cs*log(R); lT=K*L/4
    out={}
    out['L<=R<=L^3']=L<=R<=L**3
    out['kappa<=R^{-C*m}']=lk<=-Cs*m*log(R)+1e-9
    out['p0<=R^-2']=lse(log(Cloc)+4*log(n)+2*lth,-5*log(R))<=-2*log(R)
    out['n^{1/2}theta<=1']=.5*log(n)+lth<=0
    out['R-(2K+1)r>=r']=R-(2*K+1)*r>=r
    lGam=log(2*(p*K+1)*abs(lam))+(p+1)*log(n)+p*(log(2*R+3)-L)-lk
    out['Gamma<=mu^{1/2}']=lGam<=-L/2
    lCU=log(4*n)-lgam
    ldel=lse(log(4)+.5*log(n)+lth, log(2*n)-lgam+(K+1)*lGam, log(8*(p*K+1)*n)-lgam+log(5*p*abs(lam)*n+2)+lth)
    out['delta<=mu^{K/2}']=ldel<=-K*L/2
    out['delta*T<=1']=ldel+lT<=0
    leta=-log(48*(2*R+3))-lCU
    out['eta(R+1)<=log2']=leta+log(R+1)<=log(log(2))
    k=ceil(L**2.5); X=k*n
    out['kn<=L^6']=X<=L**6
    out['4n(2/R)^k<=e^-k']=log(4*n)+k*log(2/R)<=-k
    l1eta=-leta
    out['1/eta<=L^{7+6C*}']=l1eta<=(7+6*Cs)*log(L)
    out['nu e^{-eta Z/2}<=mu/6']=(exp(min(700,leta+lT-log(2))))>=L+log(6*nu)
    lD=log(2)+lse(log(2*X+1),log(4)+l1eta)
    out['M(t2)>=mu/L^{8+6C*}']=lD<=(8+6*Cs)*log(L)
    out['>=mu^2']=(8+6*Cs)*log(L)<=L
    out['20nu/T<mu^2']=log(20*nu)-lT<-2*L
    out['(2T+3)(T^2+1)<=T^4']=lT>=2
    out['Z+R+1<=L0/2']=log(R+3)+lT<=2*lT-log(4)
    out['union: log(3T^4)-L^{2.5}<=-10 log T']=log(3)+4*lT-L**2.5<=-10*lT
    return K,R,out
for par in ((1,1,1,1),(3,1,1,1),(1,10,.1,.5)):
    p,Cs,g,al=par; L=50.; last=None
    while L<1e9:
        z=check(L,p,Cs,g,al)
        bad=['K<1'] if z is None else [k for k,v in z[2].items() if not v]
        if bad: last=(L,bad)
        L*=1.07
    print('p,C*,g,alpha=',par,'last failure: L=%.3g'%last[0],last[1])
    K,R,o=check(1e7,p,Cs,g,al); print('   L=1e7: K=%d R=%.3g all true: %s'%(K,R,all(o.values())))

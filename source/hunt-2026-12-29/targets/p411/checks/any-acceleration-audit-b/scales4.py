"""
All inequalities between the scales in Sections 6 and 7, evaluated at the level of logarithms.
LL = log A.  Constants (gamma, J, C0', C1, C7, ...) are parameters; for each choice we look for the threshold in LL beyond
which every inequality holds (it must hold for all larger LL on the test grid).
Quantities q are stored as log q (natural log).
"""
import math, itertools
def lse(*xs):
    m=max(xs); return m+math.log(sum(math.exp(x-m) for x in xs))
def log(x): return math.log(x)

def step1(LL,A0,g,J,C0p,C1,Cgen):
    """returns dict name -> margin (>=0 means OK); margins are in log units or relative"""
    C7=200*(J+1)/g; c0=g/200; c8=C7/(2*J+3)
    r={}
    Kn=C0p*(2*LL+1e-9)**A0                 # K_n, n=A^2
    logM=LL+log(2*C7+1); K=C0p*(logM+1)**A0; l=C1*(logM+1)**A0
    kap=LL**(A0+5); nk=(2*J+1)*(32*kap+1)
    C10=100/g
    r['kappa>=C10(K+logM)']=kap/(C10*(K+logM))-1
    logeta=log(3*Kn)-2*LL
    r['eta<=A^-1.9']=-1.9*LL-logeta
    r['r*>=e^{-A/2}']=(LL-log(2))-log(6*Kn)
    r['rho_k<=r*^1.5']=-9*Kn-lse(2*log(nk)+log(Cgen)-12*Kn, 2*log(nk)+log(2)-2*g*kap)
    s0=0.71*LL
    # eps
    logeps=log(Cgen)+log(LL)+lse(log(l+K)-log(kap), log(l+K)-s0, logeta, log(3*Kn)-(2-0.29)*LL)
    r['eps<=L^-3.5']=-3.5*log(LL)-logeps
    r['24eps/c0<=L^-3']=-3*log(LL)-(log(24/c0)-3.5*log(LL))
    # Lambda_p
    logLam=lse(log(2)+LL/4, log(6*Kn+Cgen*LL+3))
    r['Lam_p<=3A^.25']=log(3)+LL/4-logLam
    loga1=LL-log(40*nk)-(log(3)+LL/4)
    r['a1>=A^.74']=loga1-0.74*LL
    r['a1>=8(|L2|eta+K)']=loga1-(log(8)+lse(log(5*C7)+LL+logeta,log(K)))
    r['a1>=100 l^2 kap']=loga1-(log(100)+2*log(l)+log(kap))
    r['s0<=a1/(10c0l^2)']=loga1-(log(10*c0)+2*log(l))-s0
    r['A2<=A"']=loga1-(log(4)+2*log(l))-0.72*LL
    # distance: c8 A >= 16 kap + C7 A'' + 3 with the largest possible A''= A/(160 nk l^2 *2.38)
    logApp=LL-(log(160*2.38)+log(nk)+2*log(l))
    r['c8A>=16k+C7A"+3']=log(c8)+LL-lse(log(16*kap),log(C7)+logApp,log(3))
    # 6.5: loss 0.5*A^.74 > C12*2*A^.72
    r['6.5: .5A^.74>C12 A^.72']=0.74*LL-log(2)-(log(Cgen)+0.72*LL)
    r['pairs: A^3>=(2M+1)^2*2']=3*LL-2*log(4*C7+7)-2*LL-log(2)
    return r

def step2(LL,A0,g,J,C0p,C1,Cgen,C9):
    C7=200*(J+1)/g; c0=g/200; c8=C7/(2*J+3)
    r={}
    B=4*A0+20
    lL=log(LL)
    Kn1=C0p*(2*LL)**A0
    A2=0.72*LL
    logM=A2+log(2*C7+1); K=C0p*(logM+1)**A0; l=C1*(logM+1)**A0
    kap=LL**(A0+5); nk=(2*J+1)*(32*kap+1)
    C10=100/g
    r['kappa>=C10(K+logM)']=kap/(C10*(K+logM))-1
    logr=-0.5*C9*lL**A0; logrho=2*logr
    # eta: choose n = ceil(L^{B+1}); need 5K_n <= -log(r*+2rho), then eta<=3K_n/n
    n=(B+1)*lL; Kn=C0p*(n+1)**A0
    r['r*+2rho<=e^{-5K_n}, n=L^{B+1}']=-(logr+log(3))-5*Kn
    r['3K_n/n<=L^-B']=-B*lL-(log(3*Kn)-n)
    r['r*<=L^{-10A0-50}']=-(10*A0+50)*lL-logr
    r['rho_k<r*/4']=logr-log(4)-lse(2*log(nk)+log(Cgen)+logrho, 2*log(nk)+log(2)-2*g*kap)
    logeta=-B*lL
    s0=A2-(4*A0+7)*lL
    logeps=log(Cgen)+lL+lse(log(l+K)-log(kap), log(l+K)-s0, logeta, logeta+(4*A0+7)*lL)
    r['eps<=L^-3.5']=-3.5*lL-logeps
    Lam=Cgen*LL-logr+12*Kn1+3
    r['Lam<=Cgen^2*L^A0']=log(Cgen**2*4*C0p*12)+A0*lL-log(Lam)
    loga1=A2-log(40*nk)-log(Lam)
    r['a1>=A2 L^{-2A0-6}']=(2*A0+6)*lL-log(40*nk)-log(Lam)
    r['a1>=8(|L2|eta+K)']=min(-log(40*nk)-log(Lam)-(log(16)+log(5*C7)+logeta), loga1-log(16*K))
    r['a1>=100l^2kap']=loga1-(log(100)+2*log(l)+log(kap))
    r['s0<=a1/(10c0l^2)']=(4*A0+7)*lL-log(40*nk)-log(Lam)-log(10*c0)-2*log(l)
    r['A^.7<=a1/(4l^2)']=loga1-(log(4)+2*log(l))-0.7*LL
    r['nk<=L^{A0+6}']=(A0+6)*lL-log(nk)
    r['2nk(Cv+1)<=L^{2A0+12}']=(2*A0+12)*lL-log(2*nk*(Cgen+1))
    r['(6.4): e^{-A\'^{1/4}} , A\'=L^5']=LL**1.25-(C9*lL**A0+(2*A0+14)*lL)
    r['6.5: a1/2>C12 A^.7']=loga1-log(2)-log(Cgen)-0.7*LL
    return r

grid=[10**(k/4) for k in range(4,4*60)]
for (A0,g,J,C0p,C1,Cgen) in [(2,1.0,1,5,20,50),(2,0.1,2,50,500,1e3),(3,0.3,2,20,100,1e3),(5,0.05,4,100,1e4,1e5),(10,0.01,10,1e3,1e6,1e8)]:
    for name,f in (('step1',lambda L: step1(L,A0,g,J,C0p,C1,Cgen)),
                   ('step2',lambda L: step2(L,A0,g,J,C0p,C1,Cgen,C9=20*C0p*(2*(4*A0+21))**A0+20*A0+100))):
        last={}
        for LL in [x for x in grid if (A0+5)*math.log10(x)<300]:
            try: r=f(LL)
            except OverflowError: continue
            for k,v in r.items():
                if not v>=0: last[k]=LL
                else: last.setdefault(k,0)
        worst=max(last.items(),key=lambda kv:kv[1])
        print("A0=%d gamma=%g J=%d C0'=%g C1=%g C=%g %s: all inequalities hold for log A > %.3g (last failure: %s)"%(A0,g,J,C0p,C1,Cgen,name,worst[1],worst[0]))
        bad=[k for k,v in last.items() if v>=grid[-1]*0.99]
        order=sorted(last.items(),key=lambda kv:-kv[1])[:6]
        print("     thresholds (log A):",", ".join("%s: %.2g"%kv for kv in order))

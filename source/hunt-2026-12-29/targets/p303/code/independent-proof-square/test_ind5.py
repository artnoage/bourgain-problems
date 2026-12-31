"""Test of (5.7) (coefficient of t^3 log|t| at a fold) on scalar models M=K+c0*phi00(theta)/vs+c1*vs*phi10(theta), s=vs^6, t=theta*vs^4:
I(t)=int_{-1}^{1}|1/M|^2 ds by high precision quadrature for t=+-eps^4, fitted with powers of eps and eps^{12+4i} log|t|."""
import sys
from mpmath import *
mp.dps=16 if '-v' in sys.argv else 60
In=lambda n,b: ((-1)**n+expjpi(-mpf(n+1)/3))/3*beta(mpf(n+1)/3,-b-mpf(n+1)/3)
co=lambda m,k: binomial(-mpf(1)/2,k)*3**k*In(m+k,-mpf(1)/2-k)
A0,A1,B0_,B2_=co(0,0),co(0,1),co(1,0),co(1,2)
f12=lambda p: mpf(p)/12
def phi(theta,z):
    F=lambda a,b,c: hyp2f1(f12(a),f12(b),mpf(c)/3,z)
    return A0*F(1,7,2)+A1*theta*F(5,11,4), B0_*F(-1,5,1)+B2_*theta**2*F(7,13,5)
tiny=mpf(10)**(-75)
EM=mpf('0.25')
def M(s,t,K,c0,c1):
    vs=s**(mpf(1)/6) if s>0 else (-s)**(mpf(1)/6)*expjpi(mpf(1)/6)
    th=t/vs**4; z=4*t**3/s**2
    if t>0 and z>1: z=mpc(z,-tiny*z) if s>0 else mpc(z,tiny*z)
    p,q=phi(th,z); return K+c0*p/vs+c1*vs*q
if '-v' in sys.argv:
    s=mpf('0.3'); 
    for t in (mpf('0.02'),mpf('0.3'),-mpf('0.3')):   # direct check of phi00/vs = int (s-x^3+3tx)^(-1/2) dx for s slightly above the axis
        for s in (mpf('0.13'),-mpf('0.4')):
            ss=mpc(s,'1e-9'); sq=lambda w: sqrt(w) if im(w)>=0 else -sqrt(w)
            g=lambda x: 1/sq(ss-x**3+3*t*x)
            br=sorted(set([re(r) for r in polyroots([-1,0,3*t,s],maxsteps=200,extraprec=200) if abs(im(r))<1e-20]))
            d=quad(g,[-inf,-30,-3]+[x for x in br if x>-3]+[3,30,inf]); print(nstr(t,3),nstr(s,3),nstr(d,8),nstr(M(s,t,0,1,0),8))
def I(t,*c):
    a=abs(t)**(mpf(3)/2); f=lambda s: abs(1/M(s,t,*c))**2
    pts=[mpf(1)]; 
    while pts[-1]>40*a: pts.append(pts[-1]/6)
    pts=sorted(pts+[8*a,3*a,2*a,a,a/8]); return quad(f,[mpf(0)]+pts)+quad(f,[-p for p in reversed(pts)]+[mpf(0)])
def series_B(kap,K,c0,c1,W=8,KK=4):
    """N=1/M as a double series in vs, theta; then (5.7)"""
    ph0=[co(0,k) for k in range(KK+1)]; ph1=[co(1,k) for k in range(KK+1)]
    # vs*M = c0 phi00 + K vs + c1 vs^2 phi10 =: D ; N=vs/D
    D={}
    for k in range(KK+1): D[(0,k)]=c0*ph0[k]; D[(2,k)]=c1*ph1[k]
    D[(1,0)]=mpf(K); inv={}
    for w in range(W+1):
        for k in range(KK+1):
            r=mpf(1) if (w,k)==(0,0) else mpf(0)
            for (a,b),x in D.items():
                if (a,b)!=(0,0) and a<=w and b<=k: r-=x*inv[(w-a,k-b)]
            inv[(w,k)]=r/D[(0,0)]
    N=lambda w,k: inv.get((w-1,k),mpf(0)) if w>=1 else mpf(0)
    tot=mpf(0)
    for k in range(kap+1):
        k2=kap-k
        for w in range(0,4*kap-6+1):
            w2=4*kap-6-w; tot+=(1-expjpi(mpf(w2-4*k2)/3))*conj(N(w,k))*N(w2,k2)
    return tot
if __name__=='__main__' and '-v' not in sys.argv:
    import time
    for c in ((mpf('0.8'),mpf(1),mpf('0.4')),(mpf('1.3'),mpf('0.7'),mpf(0))):
        print('B_2,B_3 by (5.7):',nstr(series_B(2,*c),5),nstr(series_B(3,*c),12)); T=time.time()
        J=30; Lg=4; n=J+1+Lg
        for sg in (1,-1):
            eps=[EM*(mpf('0.95'))**i for i in range(n)]; A=matrix(n,n); b=matrix(n,1)
            for r,e in enumerate(eps):
                t=sg*e**4; b[r]=I(t,*c)
                for j in range(J+1): A[r,j]=(e/EM)**j
                for i in range(Lg): A[r,J+1+i]=(e/EM)**(12+4*i)*log(e**4)
            x=lu_solve(A,b); print('  sign t',sg,' coefficient of t^3 log|t|: fit',nstr(x[J+1]/EM**12*sg,10),' -(3/2)B_3 =',nstr(-mpf(3)/2*series_B(3,*c),10),' t^4 log|t|: fit',nstr(x[J+2]/EM**16,6),nstr(-mpf(3)/2*series_B(4,*c,W=12,KK=5),6),'time %.0f'%(time.time()-T),flush=True)

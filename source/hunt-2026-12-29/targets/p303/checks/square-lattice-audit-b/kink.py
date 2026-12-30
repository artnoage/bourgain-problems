"""Is the class b_j flat across a crossing of a complex pair in an N-phase?  beta(s) = (Omega,S_b), rho(s) = |(Omega,R)|"""
from periods import *
import sys
def herm(rng):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2
    H-=np.trace(H).real/4*np.eye(4); return H/np.linalg.norm(H)
def expi(H,t):
    e,V=np.linalg.eigh(H); return (V*np.exp(1j*t*e))@V.conj().T
def data(C):
    K=Coin2(C); P=Per(K); L,idx=arcs(K); return K,P,L,idx
rng=np.random.default_rng(int(sys.argv[1])); want=[int(x) for x in sys.argv[2].split(',')]
import types
def crossing(C,H,smax=0.8,ds=0.004):
    """first crossing in an N phase: returns s0, index of N phase, tracked p"""
    K,P,L,idx=data(C); f0=''.join(l for l,_,_ in L); n0=len(L); prev=K; s=0
    while s<smax:
        s+=ds; K1=Coin2(C@expi(H,s)); 
        if K1.dup or len(K1.real_crit())!=n0: return None
        ok,f,L1=check(K1)
        if not ok: return None
        A=[t for t in prev.complex_crit() if abs(t[2])<1]; B=K1.complex_crit()
        for X,Y,w in A:
            j=min(range(len(B)),key=lambda j:abs(B[j][0]-X)+abs(B[j][1]-Y)+abs(B[j][2]-w))
            if abs(B[j][2])>1+1e-7 and abs(B[j][2]-w)<0.05 and abs(np.log(abs(X)))+abs(np.log(abs(Y)))>0.05:
                th=np.angle(w)%(2*np.pi)
                for i in range(len(L1)):
                    a,b=L1[i][2]
                    if L1[i][1]=='N' and (a<th<b or a<th+2*np.pi<b): return s-ds,s,th,(X,Y,w)
        prev=K1
    return None
for t in range(max(want)+1):
    C=haar(rng); K=Coin2(C)
    if len(K.real_crit())==16: continue
    H=herm(rng)
    if t not in want: continue
    r=crossing(C,H)
    print('coin',t,r)
    if r is None: continue
    s1,s2,th,_=r
    # locate s0 by |p|=1
    def nearest(s):
        K=Coin2(C@expi(H,s)); return K,min(((X,Y,w) for X,Y,w in K.complex_crit()),key=lambda u:abs(u[2]-np.exp(1j*th)))
    def g(s):
        """signed log|p| for the branch that is inside before"""
        K,_=nearest(s); c=[u for u in K.complex_crit() if abs(u[2]-np.exp(1j*th))<0.05]
        return c
    Xr=_[0]
    def slog(s,ref):
        c=g(s); u=min(c,key=lambda u:abs(u[0]-ref[0])+abs(u[1]-ref[1])); return np.log(abs(u[2])),u
    lo,hi=s1,s2; ref=_
    for it in range(40):
        mid=(lo+hi)/2; v,u=slog(mid,ref)
        if v<0: lo=mid
        else: hi=mid
        ref=u
    s0=(lo+hi)/2
    print('  s0 = %.10f, critical point at crossing |x|=%.5f |y|=%.5f'%(s0,abs(ref[0]),abs(ref[1])))
    def beta_rho(s):
        K,P,L,idx=data(C@expi(H,s))
        i=[i for i in idx if min(abs(np.exp(1j*q)-np.exp(1j*th)) for q in np.linspace(*L[i][2],50))<0.03][0]
        a,b=L[i][2]
        v,u=slog(s,ref); w=u[2]; w_in=w if abs(w)<1 else 1/np.conj(w)
        # arc integral with break at arg p (log singularity close to the path)
        x,gq=np.polynomial.legendre.leggauss(40); tp=np.angle(w)%(2*np.pi)
        if not a<tp<b: tp+=2*np.pi
        tot=0
        for A,B in ((tp,a),(tp,b)):
            # graded mesh towards tp
            ed=np.concatenate([[0],0.5**np.arange(18,-1,-1.)]) 
            for u0,u1 in zip(ed[:-1],ed[1:]):
                for xi,gi in zip(x,gq):
                    tt=A+(B-A)*(u0+(u1-u0)*(xi+1)/2)
                    tot+=P.realimag(np.exp(1j*tt))[1]*gi*(u1-u0)/2*abs(B-A)
        w1=np.exp(1j*(a+tp)/2)
        rho=4*np.pi*abs((P.I(w1)-P.I(w_in)).imag)
        return tot,rho
    h=0.01
    ss=np.array([-6,-5,-4,-3,-2,-1])*h; bl=[beta_rho(s0+x)[0] for x in ss]
    pol=np.polyfit(ss,bl,5)
    print('   s-s0    beta(s)        rho(s)       extrapolated flat   beta+rho-extrap   beta-extrap')
    for x in (-0.03,-0.01,0.002,0.005,0.01,0.015,0.02):
        be,rh=beta_rho(s0+x); ex=np.polyval(pol,x)
        print('  %+.3f  %.9f  %.9f   %.9f   %+.2e   %+.2e'%(x,be,rh,ex,be+(rh if x>0 else 0)-ex,be-ex))

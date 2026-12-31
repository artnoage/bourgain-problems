# End-to-end test of (L*)_M : for H~_t = B(H_t^U-E)B on Q_M(n), n=(0,0), compute the smallest residual  rho(M,t)=min{ ||H~g-delta_n|| : supp g in Q_M(n) }
# and the norm of the minimizer; compare -log(rho)/M with L (kind II, |q|>=q_0), several lambda; also the limit operator H~^inf and kind (I).
import numpy as np, scipy.linalg as sl
gold=(np.sqrt(5)-1)/2
v=lambda z:np.cos(2*np.pi*z); dv=lambda z:-2*np.pi*np.sin(2*np.pi*z)
def lyap(f,s,e,N=200000,om=gold,x=.1234):
    fm,f0,f1=f; q=f1+fm-2*f0; a,b=1.,.3; L=0.
    for n in range(N):
        y=x+n*om; dp=v(y+om)-v(y)+f1-f0; dm=v(y)-v(y+om)+fm-f0; p=dp*dm/q; S=s+e*dv(y)
        b=S*a+b; a=a+p*b; m=abs(a)+abs(b); L+=np.log(m); a/=m; b/=m
    return L/N
def test(f,s,e,lam,M,t,kind='II',limit=False,om=gold):
    fm,f0,f1=f; E=f0+s/lam**2; eta=e/lam**2; Q=max(abs(s),abs(e))/lam**2
    beta=lam if kind=='II' else 2**(.5*np.ceil(np.log2(1/Q)))  # Q/2<beta^-2<=Q
    r=np.arange(-M-1,M+2); n1,n2=np.meshgrid(r,r,indexing='ij'); d=n1-n2; K=len(r)
    U=np.where(d==0,f0,np.where(d==1,f1,np.where(d==-1,fm,0.)))
    if limit:
        V=v(t+n1*om)-v(t+n2*om)+U-f0; V=np.where(d==0,-(s+e*dv(t+n1*om)),V)
    else:
        V=v(t+n1*om)-v(t+n2*om+eta)+U-E; V=np.where(d==0,beta**2*V,V)
    B=np.where(d==0,beta,1.)
    idx=np.arange(K*K).reshape(K,K); A=np.zeros((K*K,K*K)); A[idx.ravel(),idx.ravel()]=V.ravel()
    for a,b in ((idx[:-1,:],idx[1:,:]),(idx[:,:-1],idx[:,1:])):
        a=a.ravel(); b=b.ravel(); h=B.ravel()[a]*B.ravel()[b]/lam
        if limit: h=np.where((d.ravel()[a]==0)|(d.ravel()[b]==0),1.,0.)
        A[a,b]=h; A[b,a]=h
    ins=idx[1:-1,1:-1].ravel(); A=A[:,ins]; rhs=np.zeros(K*K); rhs[idx[M+1,M+1]]=1
    g,_,_,_=sl.lstsq(A,rhs,lapack_driver='gelsy',cond=1e-15); return np.linalg.norm(A@g-rhs),np.linalg.norm(g)
rng=np.random.default_rng(5)
if __name__=="__main__":
    for f,s,e in (((1.2,2.5,1.2),6.5,0.),((0.2,0.8,-0.3),-3.,0.),((0.2,0.8,-0.3),0.4,1.0),((1.,.8,1.1),1.5,0.)):
        L=lyap(f,s,e); print("\nf/lambda",f,"s",s,"eta'",e," L=%.4f, gamma_*=min(1/20,L/8)=%.4f"%(L,min(.05,L/8)))
        for lam,limit in ((0,True),(200.,False),(30.,False)):
            for M in (8,14):
                R=np.array([test(f,s,e,lam or 1.,M,t,limit=limit) for t in rng.random(12)])
                rate=-np.log(R[:,0])/M
                print("  %-12s M=%2d : -log(residual)/M  median %.3f  min %.3f ;  log||g||/M max %.3f"%("H~^inf" if limit else "lambda=%g"%lam,M,np.median(rate),rate.min(),(np.log(R[:,1])/M).max()),flush=True)
    print("\nkind (I): s large")
    for f,s,e,lam in (((1.2,2.5,1.2),60.,0.,60.),((0.2,0.8,-0.3),-60.,0.,60.),((0.2,0.8,-0.3),0.,60.,60.)):
        for M in (8,14):
            R=np.array([test(f,s,e,lam,M,t,kind='I') for t in rng.random(12)]); rate=-np.log(R[:,0])/M
            print("  f",f,"s",s,"eta'",e,"lambda",lam," M=%2d : rate median %.3f  min %.3f ;  log||g||/M max %.3f"%(M,np.median(rate),rate.min(),(np.log(R[:,1])/M).max()),flush=True)

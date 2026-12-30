# Linearised "hidden case" near an even potential v0: a-variation = sum_k b_k g_k(e) (b_k ~ e^{-2 pi k h}); is it injective?
# points e with y_+(e)=h, equidistributed in Im w; matrix g_k(e_p) e^{-2 pi k h}; smallest singular value for growing K.
import numpy as np, sys
om=(np.sqrt(5)-1)/2
def pot(cs,z): return sum(c*np.cos(2*np.pi*k*z) for k,c in cs.items())
def riccati(cs,es,y,n=600,G=256):
    x=np.arange(G)/G
    es=np.asarray(es,complex)[:,None]
    m=np.full((len(es),G),1j*5.0+0j)
    dm=np.zeros_like(m)
    for j in range(n,-1,-1):
        T=es-pot(cs,x-j*om+1j*y)[None,:]
        dm=1+dm/m**2
        m=T-1/m
    return x,m,dm
def w_and_dw(cs,es,**kw):
    x,m,dm=riccati(cs,es,0.0,**kw)
    return np.mean(np.log(m),axis=1),np.mean(dm/m,axis=1)
def level_points(cs,h,ell,P=80,n=600):
    # solve w(e)=ell+2 pi h + i*phi, phi=pi(p+1/2)/P, continuation from Re w = large
    phi=np.pi*(np.arange(P)+0.5)/P
    top=np.log(60.0)
    e=60*np.exp(1j*phi)
    ss=np.linspace(top,ell+2*np.pi*h,60)
    for s in ss:
        for _ in range(8 if s!=ss[-1] else 40):
            w,dw=w_and_dw(cs,e,n=n if s==ss[-1] else 200)
            st=(w-(s+1j*phi))/dw
            r=np.abs(st); lim=0.3*np.maximum(e.imag,1e-3)
            st=np.where(r>lim,st*lim/np.maximum(r,1e-300),st)
            e=e-st
            if np.max(np.abs(w-(s+1j*phi)))<1e-10: break
    w,_=w_and_dw(cs,e,n=2*n)
    return e,np.max(np.abs(w-(ss[-1]+1j*phi)))
def green(cs,es,y,n=600,G=512):
    x=np.arange(G)/G; es=np.asarray(es,complex)[:,None]
    def it(sgn):
        m=np.full((len(es),G),5.0+1j)
        for j in range(n,0,-1):
            m=es-pot(cs,x+sgn*j*om+1j*y)[None,:]-1/m
        return 1/m
    return x,1/(es-pot(cs,x+1j*y)[None,:]-it(-1)-it(1))
def gmat(cs,es,y,K,h,**kw):
    x,Gz=green(cs,es,y,**kw)
    ks=np.arange(1,K+1)
    F=np.exp(-2j*np.pi*np.outer(x,ks))
    return (Gz@F)/len(x)*np.exp(2*np.pi*ks*(y-h))[None,:]
if __name__=='__main__':
    for lam in (1.05,1.2,1.5,2.0,3.0):
        for h in (0.05,0.1,0.2):
            cs={1:2*lam}
            e,err=level_points(cs,h,np.log(lam))
            dy=0.03
            M=gmat(cs,e,h+dy,60,h,n=1200)
            A=np.concatenate([M.real,M.imag])/np.sqrt(len(e))
            sv=[np.linalg.svd(A[:,:K],compute_uv=False)[-1] for K in (5,10,20,40,60)]
            top=np.linalg.svd(A[:,:60],compute_uv=False)[0]
            print(f'AMO lam={lam} h={h}: w-err {err:.1e} smallest s.v. K=5,10,20,40,60:',' '.join(f'{s:.4f}' for s in sv),f' largest {top:.3f}; min Im e {e.imag.min():.2e}')
            sys.stdout.flush()

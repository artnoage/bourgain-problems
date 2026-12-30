# (9.2),(9.3): Fourier coefficients g_k(e) of the Green function of the cosine; first-order formula in 9.3
import numpy as np
from t2_a import V, m_fun
import importlib
def G00(c,s,e,y,om,G=256,n=400):
    # G=<d0,(e-h(x+iy))^-1 d0> = 1/(T(x)-tau(x)-sigma(x+om)), tau(x+om)=1/m(x), sigma(x)=1/(T(x)-sigma(x+om))
    x=np.arange(G)/G
    # tau(x)=1/m(x-om)
    m=np.full(G,5.0+0j)
    for j in range(n,0,-1):
        m=e-V(c,s,x-j*om+1j*y)-1/m
    tau=1/m
    q=np.full(G,5.0+0j)
    for j in range(n,0,-1):
        q=e-V(c,s,x+j*om+1j*y)-1/q
    sig=1/q
    return x,1/(e-V(c,s,x+1j*y)-tau-sig)
def gk(lam,e,om,y,K=6):
    x,G=G00({1:2*lam},{},e,y,om)
    return np.array([np.mean(G*np.exp(-2j*np.pi*k*(x+1j*y))) for k in range(0,K+1)])
if __name__=='__main__':
    for om in ((np.sqrt(5)-1)/2, np.sqrt(2)-1, 0.123456789, 0.4999):
        for lam in (1.2,2.0):
            y=max(0.45,np.log(8/lam)/(2*np.pi))
            es=np.linspace(-1,1,9)
            M=np.array([gk(lam,e,om,y) for e in es])
            out=[]
            for k in range(1,7):
                p=np.polyfit(es,M[:,k],k+1)      # degree k+1 fit : two highest coefficients must vanish
                out.append((k,abs(p[0]),abs(p[1]),p[2].real*lam**k,np.abs(p.imag).max()))
            print(f'om={om:.6f} lam={lam}: g_0 max {np.abs(M[:,0]).max():.1e};',' '.join(f'[k={k}: hi {a:.0e},{b:.0e} lead*lam^k={l:.6f} im {i:.0e}]' for k,a,b,l,i in out))
    # first-order formula: Im dW/de(e,1) = sum b_k g_k'(e) + O(b*kappa)
    om=(np.sqrt(5)-1)/2; lam=1.5; y=0.3
    for kap in (0.1,0.03,0.01):
        b={2:kap,3:-0.6*kap,4:0.3*kap}
        c={1:2*lam,2:0.7*kap,3:-0.2*kap}; s={k:-2*bk for k,bk in b.items()}
        res=[]
        for e in (-0.8,0.1,0.9):
            h=1e-4
            x,m=m_fun(c,s,e,y); mp=(m_fun(c,s,e+h,y)[1]-m_fun(c,s,e-h,y)[1])/(2*h)
            lhs=np.mean(mp/m).imag
            gp=(gk(lam,e+h,om,y)-gk(lam,e-h,om,y))/(2*h)
            rhs=sum(bk*gp[k].real for k,bk in b.items())
            res.append((lhs,rhs))
        print('kappa',kap,' '.join(f'lhs {l:.6e} rhs {r:.6e} diff/kap^2 {(l-r)/kap**2:.3f};' for l,r in res))

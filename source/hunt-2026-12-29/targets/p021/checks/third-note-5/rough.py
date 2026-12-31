# Stress test of Lemma 2.3, Steps 3 and 4, for ROUGH psi with (L):  psi(n)=sum_l w_l (1-cos(2 pi n 2^-l)),
# w_l = 2^{alpha l} xi_l, xi_l random in [1/3,3]. Then psi(n) is comparable to |n|^alpha, so (L) holds, but the
# multipliers exp(-u psi) are not smooth and no classical multiplier theorem applies. Floating point, evidence only.
import numpy as np, math
rng=np.random.default_rng(11)
def tau(x): return np.minimum(1,np.maximum(0,2-np.abs(x)))
def L1(mult,n,G):
    a=np.zeros(G,complex); a[np.mod(n,G)]=mult
    return np.abs(np.fft.ifft(a)*G).mean()
def make(alpha,rough):
    w=2.0**(alpha*np.arange(1,56))*(3.0**rng.uniform(-1,1,55) if rough else 1.0)
    def f(n):
        s=np.zeros(n.shape); n=n.astype(np.int64)
        for l in range(1,56):
            s+=w[l-1]*(1-np.cos(2*np.pi*np.mod(n,1<<l)/float(1<<l)))
        return s
    return f
for alpha in (.25,.5,1.,1.5):
    for rough in (False,True):
        psi=make(alpha,rough)
        for j in (4,7,10,13,15):
            n=np.arange(-2**(j+2),2**(j+2)+1); G=2**(j+5)
            v=psi(n); tab=psi(np.arange(1,2**j+1)); om=tab.max()
            wt=tau(n/2.0**(j+1))-tau(n/2.0**(j-2)); w=tau(n/2.0**j)-tau(n/2.0**(j-1))
            r=[L1(wt*np.exp(-u*v/om),n,G) for u in (1,4,16,64)]
            vv=np.where(n!=0,v,1)
            A=om*L1(np.where(n!=0,w/vv,0),n,G)
            i=max(1,math.floor(math.log2(om)))
            B=L1(np.where(n!=0,w*(1+2.0**i/vv),0),n,G)
            q=(tab/np.maximum.accumulate(tab)).min()
            print('alpha=%.2f rough=%d j=%2d  ||W~mu_{u/om}||: %s  om||A_j|| %.2f  ||B_ij|| %.2f  inf psi(s)/psi*(s) %.3f'%(alpha,rough,j,' '.join('%.4f'%x for x in r),A,B,q))

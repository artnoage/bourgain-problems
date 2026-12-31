# Lemma 2.3 Steps 3,4: L1 norms of kernels, psi=|n|^alpha (L holds) against psi of Theorem S(d) and Prop 2.6 (L fails)
import numpy as np, math
def tau(x): return np.minimum(1,np.maximum(0,2-np.abs(x)))
lam=np.sqrt(np.log(np.arange(1,80)+2.0))
def cantor(w):
    def f(n):
        s=np.zeros(n.shape)
        for l in range(1,45):
            s+=w[l-1]*(1-np.cos(2*np.pi*np.mod(n,1<<l)/float(1<<l)))
        return s
    return f
psis={'|n|^0.5':lambda n:np.abs(n.astype(float))**.5,'|n|':lambda n:np.abs(n.astype(float)),'|n|^2':lambda n:n.astype(float)**2,
      'S(d)':cantor(lam),'2.6':cantor(np.ones(80))}
def L1(mult,n,G):
    a=np.zeros(G,complex); a[np.mod(n,G)]=mult
    return np.abs(np.fft.ifft(a)*G).mean()
print('||W~_j mu_{u/omega_j}||_1 for u=1,4,16,64 and omega_j||A_j||_1, ||B_ij||_1 with 2^i<=omega_j<2^{i+1}')
for name,psi in psis.items():
    for j in (4,7,10,13):
        n=np.arange(-2**(j+2),2**(j+2)+1); G=2**(j+6)
        v=psi(n); om=psi(np.arange(1,2**j+1)).max()
        wt=tau(n/2.0**(j+1))-tau(n/2.0**(j-2)); w=tau(n/2.0**j)-tau(n/2.0**(j-1))
        r=[L1(wt*np.exp(-u*v/om),n,G) for u in (1,4,16,64)]
        vv=np.where(v>0,v,1)
        A=om*L1(np.where(n!=0,w/vv,0),n,G)
        i=max(1,math.floor(math.log2(om)))
        B=L1(np.where(n!=0,w*(1+2.0**i/vv),0),n,G)
        print('%-8s j=%2d '%(name,j),' '.join('%.4f'%x for x in r),'  A %.2f  B %.2f'%(A,B))

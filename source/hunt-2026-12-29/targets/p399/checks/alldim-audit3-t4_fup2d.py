# d=2: norm of 1_X B 1_Y, B kernel (2 pi h)^{-1}|x-y|^{2i/h} chi(|x-y|), X=Y=Lambda(h) for the reflection group of group.py. Sanity only.
import numpy as np, math, time, sys
import scipy.fft as sf
from group import orbit
def dist_set(C,xs,h):
    n=len(xs); ind=np.zeros((n,n),bool); dx=xs[1]-xs[0]
    for (a,b,r) in C:
        i0=max(0,int((a-r-2*h-xs[0])/dx)); i1=min(n,int((a+r+2*h-xs[0])/dx)+2); j0=max(0,int((b-r-2*h-xs[0])/dx)); j1=min(n,int((b+r+2*h-xs[0])/dx)+2)
        X=xs[i0:i1,None]-a; Y=xs[None,j0:j1]-b
        ind[i0:i1,j0:j1]|=np.abs(np.hypot(X,Y)-r)<=h
    return ind
def bump(t,a,b,w):
    f=lambda s: np.where(s>0,np.exp(-1/np.maximum(s,1e-12)),0.)
    st=lambda s: f(s)/(f(s)+f(1-s)); return st((t-a)/w)*st((b-t)/w)
res=[]
for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 3,int(sys.argv[1])+1):
    h=2.0**-k; dx=h/2.2; L=1.0+3*h; n=int(2*L/dx)+1; xs=-L+dx*np.arange(n); C=orbit(h/10)
    X=dist_set(C,xs,h); circ=dist_set([(0,0,1.0)],xs,h)
    N=sf.next_fast_len(2*n); t=np.minimum(np.arange(N),N-np.arange(N))*dx; R=np.hypot(t[:,None],t[None,:])
    K=np.where(R>.1,np.exp(1j*(2/h)*np.log(np.maximum(R,1e-9))),0)*bump(R,.25,2.3,.2)/(2*math.pi*h)*dx*dx
    KF=sf.fft2(K,workers=-1); del K,R
    rng=np.random.default_rng(0)
    def nrm(A,Bm,its=60):
        v=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))*Bm; s=0
        for it in range(its):
            v/=np.linalg.norm(v); w=sf.ifft2(sf.fft2(v,(N,N),workers=-1)*KF,workers=-1)[:n,:n]*A
            s2=np.linalg.norm(w)
            u=sf.ifft2(sf.fft2(w,(N,N),workers=-1)*np.conj(KF),workers=-1)[:n,:n]*Bm
            v=u
            if it>8 and abs(s2-s)<1e-4*s2: break
            s=s2
        return s2
    one=np.ones((n,n),bool)
    a=nrm(X,X); b=nrm(X,X&~circ); c=nrm(circ,circ); e=nrm(one,one,30); nh=X&~dist_set(C[C[:,2]>=0.05],xs,3*h); g=nrm(X,nh) if nh.any() else 0
    res.append((k,a,b,c,e,g)); print("h=2^-%d n=%d #circ=%d |X|=%.4f  ||1_X B 1_X||=%.4f  Y=X minus C0(h): %.4f  C0 only: %.4f  no cut: %.4f  Y away from circles of radius>=.05: %.4f"%(k,n,len(C),X.sum()*dx*dx,a,b,c,e,g),flush=True)
r=np.array(res)
for j,nm in ((1,'X,X'),(2,'X,X-C0'),(3,'C0,C0'),(4,'full'),(5,'X,nonspherical')): 
    m=r[:,j]>0; print(nm,'fitted exponent %.3f'%(-np.polyfit(r[m,0],np.log2(r[m,j]),1)[0]))

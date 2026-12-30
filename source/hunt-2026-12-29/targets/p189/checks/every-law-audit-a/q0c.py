# lower bounds for q_0 = ||M pi(J) M||: f in span{e^{ik t}, |k|<=K even}; M f resolved with |k|<=K1, M pi(J) M f with |k|<=K2 (no middle truncation error if K1 is large)
import numpy as np, time
def P(Ginv,krow,kcol):
    N=8*max(np.abs(krow).max(),np.abs(kcol).max())
    N=int(2**np.ceil(np.log2(N)))
    th=2*np.pi*np.arange(N)/N
    x=Ginv[0,0]*np.cos(th)+Ginv[0,1]*np.sin(th); y=Ginv[1,0]*np.cos(th)+Ginv[1,1]*np.sin(th)
    r=np.hypot(x,y); thp=np.arctan2(y,x)
    out=np.empty((len(krow),len(kcol)),dtype=complex)
    for j,k in enumerate(kcol):
        F=np.fft.fft(np.exp(1j*k*thp)/r)/N
        out[:,j]=F[krow%N]
    return out
def run(s,p,K,m1,m2):
    k0=np.arange(-K,K+1,2); K1=m1*K; k1=np.arange(-K1,K1+1,2); K2=m2*K1; k2=np.arange(-K2,K2+1,2)
    Gi=np.array([[1.,s],[0,1.]])
    A=p*P(Gi,k1,k0); A[np.searchsorted(k1,k0),np.arange(len(k0))]+=1-p
    lost1=1-np.linalg.norm(P(Gi,k1,k0),axis=0).min()
    A=np.exp(-1j*k1*np.pi/2)[:,None]*A
    u,sv,vh=None,None,None
    B=p*P(Gi,k2,k1); B[np.searchsorted(k2,k1),np.arange(len(k1))]+=1-p
    C=B@A
    w=np.linalg.eigvalsh(C.conj().T@C)
    return np.sqrt(w[-1]),lost1
if __name__=="__main__":
  for s,p in [(0.1,.5),(0.3,.5),(1,.5),(2,.5),(0.3,.1),(1,.1),(2,.1)]:
      o=[]
      for K,m1,m2 in [(60,6,3),(120,6,3),(200,6,2)]:
          t=time.time(); q,l=run(s,p,K,m1,m2); o.append("K=%d: %.6f (norm lost %.1e)"%(K,q,l))
      print("sigma=%g p=%g  "%(s,p),"  ".join(o),flush=True)

# Label relation (3.4) + Lemma 3.2(a) with the offset a(e), and slopes of Lemma 4.3 (d), for v = lam*(cos 2 pi x + eps sin 4 pi x)
import numpy as np, sys, time
from scipy.linalg import eigh_tridiagonal
lam=float(sys.argv[1]) if len(sys.argv)>1 else 5.0
eps=float(sys.argv[2]) if len(sys.argv)>2 else 0.1
x0=float(sys.argv[3]) if len(sys.argv)>3 else 0.31415926
om=(np.sqrt(5)-1)/2
v=lambda z: lam*(np.cos(2*np.pi*z)+eps*np.sin(4*np.pi*z))
dv=lambda z: lam*(-2*np.pi*np.sin(2*np.pi*z)+eps*4*np.pi*np.cos(4*np.pi*z))
NB=2500
n=np.arange(-NB,NB+1)
d=v(x0+n*om)
E,V=eigh_tridiagonal(d,np.ones(2*NB))
nc=n[np.argmax(np.abs(V),axis=0)]
g=(dv(x0+n*om)[:,None]*V**2).sum(0)
sel=np.where(np.abs(nc)<=NB-200)[0]
E=E[sel]; nc=nc[sel]; g=g[sel]
print("eigenvalues used:",len(E))
# IDS by Sturm oscillation along a long orbit
t=time.time()
NL=1500000
r=np.full(len(E),1.0); cnt=np.zeros(len(E))
xs=np.modf(0.1234567+np.arange(NL)*om)[0]; vs=v(xs)
for k in range(NL):
    r=(E-vs[k])-1/r
    cnt+=(r<0)
ids=1-cnt/NL           # number of negative ratios = eigenvalues above E
print("ids time",time.time()-t)
# a(e) from the holomorphic function W at height y
def W(e,y,M=512,it=200):
    x=np.arange(M)/M; k=np.fft.fftfreq(M,1/M)
    T=e[:,None]-v(x+1j*y)[None,:]
    sh=np.exp(-2j*np.pi*k*om)
    tau=np.zeros_like(T)
    for _ in range(it):
        m=T-tau
        tau=np.fft.ifft(np.fft.fft(1/m,axis=1)*sh,axis=1)   # tau(x)=1/m(x-om)
    m=T-tau
    f=-m*np.exp(2j*np.pi*1*x)[None,:]
    return f
def aW(e,y):
    f=W(e,y)
    ph=np.unwrap(np.angle(f),axis=1)
    wind=(ph[:,-1]-ph[:,0])/(2*np.pi)
    L=np.log(np.abs(f)).mean(1); im=ph.mean(1)
    return L-2*np.pi*y, im/(2*np.pi), wind
for y in (0.12,0.16):
    l,a,w=aW(E.astype(complex),y)
    print("y",y,"ell range",l.min(),l.max(),"a range",a.min(),a.max(),"max |winding| dev",np.abs(w).max())
l,a,w=aW(E.astype(complex),0.14)
a=np.unwrap(2*np.pi*a[np.argsort(E)])/(2*np.pi); aa=np.empty_like(a); aa[np.argsort(E)]=a; a=aa
sg=np.sign(g)
frac=lambda t: t-np.round(t)
def fit(offset):
    out={}
    for s in (1,-1):
        I=np.where(sg==s)[0]
        rr=frac(x0+nc[I]*om-s*(ids[I]-1)/2-offset[I])
        best=None
        for c0 in rr[:40]:
            dd=np.array([np.abs(frac(rr-c0-j*om)) for j in range(-4,5)])
            mm=dd.min(0); 
            q=np.median(mm)
            if best is None or q<best[0]: best=(q,c0,mm,dd.argmin(0)-4)
        out[s]=(len(I),best[1],np.median(best[2]),np.quantile(best[2],.9),best[2].max(),np.unique(best[3],return_counts=True))
    return out
print("with offset a(e):"); 
for s,o in fit(a).items(): print(s,o)
print("without the offset:")
for s,o in fit(np.zeros_like(a)).items(): print(s,o)
o=np.argsort(np.abs(nc))
ag=np.abs(g[o]); nn=np.abs(nc[o])
for k in (10,30,100,300,1000,2300):
    print("k",k,"min |g_a| for |n_a|<=k:",ag[nn<=k].min())

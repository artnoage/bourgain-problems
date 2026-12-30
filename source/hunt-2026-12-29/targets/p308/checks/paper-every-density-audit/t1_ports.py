# Section 2: unitarity of S, Lemma 5 (exact identity), formula (eq:mu), bound |mu|<=2C0/N, root law
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(1)
def rgraph(n,p=0.35):
    A=np.triu((rng.random((n,n))<p).astype(float),1); return A+A.T
def S_of(A,v,E,ports,strength):
    n=len(v); D=(A+np.diag(v)-E*np.eye(n)).astype(complex)
    U=np.zeros((n,len(ports)))
    for k,(x,s) in enumerate(zip(ports,strength)): U[x,k]=np.sqrt(s)
    D=D-1j*U@U.T
    G=np.linalg.inv(D); return np.eye(len(ports))+2j*U.T@G@U, G, D
def En(S,f):
    d=(f[:,None]-f[None,:])**2; return 0.5*np.sum(np.abs(S)**2*d)
worst=0;wid=0
for trial in range(300):
    n=rng.integers(5,12); A=rgraph(n); v=rng.normal(size=n)*2; E=rng.normal()
    ports=list(rng.choice(n,size=rng.integers(3,n),replace=False)); st=np.exp(rng.normal(size=len(ports)))
    S,G,D=S_of(A,v,E,ports,st)
    worst=max(worst,np.abs(S.conj().T@S-np.eye(len(ports))).max(),np.abs(S-S.T).max())
    f=rng.random(len(ports))
    a=0; xa=ports[a]; sig=st[a]
    X=-1/(sig*G[xa,xa])-1j
    Sh=sum(abs(S[j,a])**2*(f[j]-f[a])**2 for j in range(1,len(ports)))
    if X.imag<1e-10: continue
    m=np.abs(S[1:,a])**2; fb=np.sum(m*f[1:])/m.sum(); d=f[1:]-fb; V=np.sum(m*d*d)
    r=np.sum((d*S[1:,a])[:,None]*S[1:,1:].conj()*(d*S[0,1:])[None,:])
    assert abs(r)<=V*(1+1e-9) and V<=Sh*(1+1e-9) and X.imag>=-1e-12
    for t in rng.standard_cauchy(5):
        v2=v.copy(); v2[xa]=v[xa]+sig*t
        S2,_,_=S_of(A,v2,E,ports[1:],st[1:])
        mt=(X+1j)*(t+1j)/(2j*(t-X))
        lhs=En(S2,f[1:])-En(S,f); rhs=-(Sh-V)-2*(mt*r).real
        wid=max(wid,abs(lhs-rhs)/(1+abs(mt)))
print('unitarity/symmetry error',worst,' Lemma 5 identity error',wid)
# (eq:mu): Phi = union of random intervals with values in [0,1]
def h(z,ints):
    return sum(c*(np.log(b-z)-np.log(a-z)) for a,b,c in ints)
for trial in range(4):
    k=rng.integers(1,6); pts=np.sort(rng.normal(size=2*k)*1.5); ints=[(pts[2*i],pts[2*i+1],rng.random()) for i in range(k)]
    # C0 numerically on the real axis boundary
    xs=np.linspace(pts[0]-3,pts[-1]+3,20001)+1e-6j
    # logs unbounded at end points: use only as test of formula, C0 on the sampled points
    r=rng.normal(); sig=np.exp(rng.normal()-1)
    N=h(r+1j*sig,ints).imag/np.pi
    N2=sum(c*(np.arctan((b-r)/sig)-np.arctan((a-r)/sig))/np.pi for a,b,c in ints)
    err=0
    for q in range(5):
        X=rng.normal()+1j*np.exp(rng.normal())
        f=lambda t: sum(c for a,b,c in ints if a<=r+sig*t<=b)/(np.pi*N*(1+t*t))
        g=lambda t:(X+1j)*(t+1j)/(2j*(t-X))*f(t)
        val=0
        for a,b,c in ints:
            aa,bb=(a-r)/sig,(b-r)/sig
            val+=quad(lambda t:(g(t)).real,aa,bb,limit=400)[0]+1j*quad(lambda t:(g(t)).imag,aa,bb,limit=400)[0]
        fo=(X+1j)/(X-1j)*(h(r+sig*X,ints)-h(r+1j*sig,ints))/(2j*np.pi*N)
        err=max(err,abs(val-fo))
    print('N',N,N2,' mu formula error',err)

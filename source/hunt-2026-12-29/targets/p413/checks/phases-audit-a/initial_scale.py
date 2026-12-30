# Lemma 25.1(b): start of the induction with and without the weight B. M=5, alpha=1/2, lambda=1e12 (so lambda^{alpha/2}=1000 >= 8 e^{2 sqrt M}=700).
# J_{M,gamma}(n;H,0)=min_g |Hg-delta_n|^2+kappa0^2|g|^2, kappa0^2=exp(-2 gamma M-2M^b), supp g in Q_M(n).
import numpy as np
rng=np.random.default_rng(0)
om=(np.sqrt(5)-1)/2; b=.95; varpi=1/960; g3=1/20
def gam(M): return .5*g3*(1+M**-varpi)
def J(n,t,lam,eta,E_minus_f0,f0,M,beta,fo):
    G=gam(M); k0=np.exp(-2*G*M-2*M**b)
    r=range(-M-1,M+2); pts=[(n[0]+i,n[1]+j) for i in r for j in r]; idx={p:i for i,p in enumerate(pts)}
    inner=[p for p in pts if max(abs(p[0]-n[0]),abs(p[1]-n[1]))<=M]
    phi=.5+eta; E=f0+E_minus_f0
    T=np.zeros((len(pts),len(inner)))
    B=lambda p: beta if p[0]==p[1] else 1.
    for c,p in enumerate(inner):
        j=p[0]-p[1]
        if j==0: V=-2*np.sin(np.pi*eta)*np.cos(2*np.pi*t+np.pi*(phi+2*p[0]*om)) - E_minus_f0   # 2cos(pi phi)=-2 sin(pi eta)
        else: V=2*np.cos(np.pi*(phi-j*om))*np.cos(2*np.pi*t+np.pi*(phi+(p[0]+p[1])*om))+fo.get(j,0.)-E
        T[idx[p],c]=B(p)**2*V
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            q=(p[0]+d[0],p[1]+d[1]); T[idx[q],c]+=B(p)*B(q)/lam
    d=np.zeros(len(pts)); d[idx[n]]=1.
    A=np.vstack([T,np.sqrt(k0)*np.eye(len(inner))]); y=np.concatenate([d,np.zeros(len(inner))])
    g=np.linalg.lstsq(A,y,rcond=None)[0]
    return np.sum((A@g-y)**2),np.exp(-2*G*M)
M=5; lam=1e12; al=.5; f0=.7; fo={1:.3,-1:-.4,2:1.1}
print('threshold e^{-2 gamma M} = %.3f'%np.exp(-2*gam(M)*M))
for eta,de in ((0.,lam**(-2+al)),(0.,-lam**(-2+al)),(1e-20,-3*lam**(-2+al)),(lam**(-2+al)/2,0.),(lam**(-2+al)/2,lam**(-2+al)),(0.,1e-6),(1e-3,2e-3),(0.,.3),(.1,.1)):
    a=2*abs(np.sin(np.pi*eta)); w=min(1.,max(abs(de),a)); i=0
    while not (w/2<2.**(-i) <=w): i+=1
    beta=2.**(i/2)
    bad=[0,0]; tot=0; worst=0
    for _ in range(150):
        t=rng.uniform(); n1=int(rng.integers(-50,50)); n=(n1,n1+int(rng.integers(-3*M,3*M+1)) if rng.uniform()<.5 else n1)
        for z,be in enumerate((beta,1.)):
            v,thr=J(n,t,lam,eta,de,f0,M,be,fo); bad[z]+= v>thr
        tot+=1
    print('eta=%.1e E-f0=%+.1e: weight beta^2=%.2e: not M-good: %d of %d with the weight, %d of %d without'%(eta,de,beta**2,bad[0],tot,bad[1],tot))

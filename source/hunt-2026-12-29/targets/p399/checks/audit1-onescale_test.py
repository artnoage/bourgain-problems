# One-scale inequality (2.10) with omega=1 on the gasket: mu(A)= largest eigenvalue of P_S (eta^2 - A^2 1_U) P_S,
# i.e. the best eps^2 in ||eta(D)u||^2 <= A^2||1_U u||^2 + eps^2||u||^2 for spec(u) in S(1), S=lambda*Lambda-xi0 (window |xi|<=F).
# Holes U: discs of radius 0.3 at the integer points: the complement contains horizontal strips, the worst case for vertical frequency lines.
import numpy as np, pickle, sys
from scipy import fft
from scipy.sparse.linalg import eigsh, LinearOperator
circ,cen,rad=pickle.load(open('tetra_fast_m7.pkl','rb')); sgn=circ[:,2]-circ[:,3]
lam=2000.0; P=8; F=48; N=2*F*P
rng=np.random.default_rng(1)
fr=np.fft.fftfreq(N,d=1.0/N)/P    # frequencies in units, spacing 1/P, range [-F,F)
KX,KY=np.meshgrid(fr,fr,indexing='ij')
x=np.arange(N)*(P/N); XX,YY=np.meshgrid(x,x,indexing='ij')
dx=(XX+0.5)%1-0.5; dy=(YY+0.5)%1-0.5; U=(np.hypot(dx,dy)<0.3)
R=np.hypot(KX,KY); t=np.clip(2-R,0,1); eta=t*t*(3-2*t)
def smask(z0,tau):   # frequency (KX,KY) -> point z0+ (KX*n+KY*tau)/lam, tau unit tangent (vertical), n=-i tau
    n=-1j*tau; p=z0+(KX*n+KY*tau)/lam; ok=np.ones((N,N),bool); h=1/lam; Rw=np.sqrt(2)*F/lam
    s=(rad>h)&((sgn>0)|(np.abs((cen[:,0]+1j*cen[:,1])-z0)<rad+Rw))
    for c,r,g in zip(cen[s],rad[s],sgn[s]):
        d=np.abs(p-(c[0]+1j*c[1]))
        ok&=(d>=r-h) if g<0 else (d<=r+h)
    return ok
def noncirc(z,ls=range(1,6)):
    out=[]
    for l in ls:
        s=2.0**l/lam; b=rad>=s; d=np.abs(np.abs((cen[b,0]+1j*cen[b,1])-z)-rad[b]); i=d.argmin(); out.append(d[i]/s)
    return np.array(out)
# candidate points: (A) on the largest circle; (B) best non-circular among random points of Lambda (points on tiny circles)
i0=np.argsort(-rad)[1]; phi=1.234; zA=cen[i0,0]+1j*cen[i0,1]+rad[i0]*np.exp(1j*phi); tauA=1j*np.exp(1j*phi)
small=np.where(rad<0.0006)[0]; best=None
for j in rng.choice(small,20000):
    z=cen[j,0]+1j*cen[j,1]+rad[j]*np.exp(2j*np.pi*rng.random())
    if abs(z)>1.8: continue
    q=noncirc(z).min()
    if best is None or q>best[0]: best=(q,z)
zB=best[1]
print('A: point on a circle of radius %.3f, dist/s at scales 2..32:'%rad[i0],np.round(noncirc(zA),3))
print('B: non-circular point, dist/s at scales 2..32:',np.round(noncirc(zB),3),flush=True)
def mu(mask,A2):
    idx=np.where(mask.ravel())[0]; e2=(eta.ravel()[idx])**2
    def mv(v):
        w=np.zeros(N*N,complex); w[idx]=v.ravel(); u=fft.ifft2(w.reshape(N,N),norm='ortho',workers=8); u[~U]=0
        return e2*v.ravel()-A2*fft.fft2(u,norm='ortho',workers=8).ravel()[idx]
    L=LinearOperator((len(idx),len(idx)),matvec=mv,dtype=complex)
    v0=rng.normal(size=len(idx))*(0.05+e2)
    return eigsh(L,k=1,which='LA',v0=v0,tol=1e-3,ncv=60,maxiter=400)[0][0]
for name,z0,taus in [('A circular',zA,[tauA]),('B non-circular',zB,[np.exp(1j*a) for a in (0,np.pi/4,np.pi/2,3*np.pi/4)])]:
    for tau in taus:
        m=smask(z0,tau); print(name,' direction %.2f'%np.angle(tau),' density of S(1) in window: %.3f'%m.mean(),end='  ')
        for A2 in [1,10,100,1000]:
            try: print('mu(A^2=%d)=%.4f'%(A2,mu(m,A2)),end='  ',flush=True)
            except Exception as ex: print('mu(A^2=%d): no conv'%A2,end='  ',flush=True)
        print()

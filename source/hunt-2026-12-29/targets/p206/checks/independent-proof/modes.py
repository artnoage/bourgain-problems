# check of the mode algebra on cyclic lines and of the kernel of the static problem (model lemma)
import numpy as np
rng=np.random.default_rng(1)
def e(x): return np.exp(2j*np.pi*x)
def Salpha(alpha,a):
    q=len(a); ah=np.fft.fft(a)/q      # a_j = sum_c ah_c e(cj/q)
    return np.fft.ifft(alpha*ah)*q
def mode(kind,psi,r=1,tau=1):
    q=len(psi); j=np.arange(q); u=np.exp(1j*psi)
    if kind=='tan':
        z=np.tan(psi); a=1+1j*z; al=np.ones(q); al[0]=-1; kap=z.mean(); return a,al,kap,np.ones(q),-1
    xi=1/np.tan(psi)
    if kind=='cot1':
        h=e(j/q); al=-np.ones(q); al[1]=1; kap=xi.mean()
    else:
        c0=1; c1=(c0+r)%q
        if c1==0: c0=2; c1=(c0+r)%q
        Cr=np.mean(xi*e(-r*j/q)); C0=xi.mean(); g=np.angle(Cr)
        h=(e(c0*j/q)-tau*np.exp(1j*g)*e(c1*j/q))/np.sqrt(2); al=-np.ones(q); al[c0]=1; al[c1]=1; kap=C0-tau*abs(Cr)
    return 1j*(xi+1j)*h,al,kap,h,1
for q in (5,7,10,11):
    for kind in ('tan','cot1','cot2'):
        for r in range(1,q):
            for tau in (1,-1):
                psi=rng.uniform(0,2*np.pi,q); u=np.exp(1j*psi)
                a,al,kap,h,sg=mode(kind,psi,r,tau)
                res=np.conj(u)*a+u*Salpha(al,a)
                err=np.abs(res-sg*2j*kap*u*h).max()/np.abs(a).max()
                E=np.abs(a)**2
                nat=abs((E*np.sin(2*psi)).sum()-2*q*kap)/E.max()
                assert err<1e-9 and nat<1e-9 and al[0]==-1,(q,kind,r,tau,err,nat)
print('mode algebra ok')
# kernel: K=5, iid phases with law M; solve resonance by moving one phase
K=5
def sampleM(n):
    out=[]
    while len(out)<n:
        p=rng.uniform(0,2*np.pi); 
        if rng.uniform(0,1.5)<1+.5*np.cos(3*p): out.append(p)
    return np.array(out)
from scipy.optimize import brentq
def resonant(kind,r,tau):
    while True:
        psi=sampleM(K); j=rng.integers(K)
        def kap(x):
            p=psi.copy(); p[j]=x; return mode(kind,p,r,tau)[2]
        base=0 if kind!='tan' else np.pi/2
        lo=base+1e-6; hi=base+np.pi-1e-6
        a,b=kap(lo),kap(hi)
        if a*b<0:
            x=brentq(kap,lo,hi,xtol=1e-14); psi[j]=x+np.pi*rng.integers(2)
            a,al,k,h,_=mode(kind,psi,r,tau)
            if abs(k)<1e-6 and np.abs(a).max()<30: return psi,np.abs(a)**2
deg=6
def feats(psi,E):
    v=[]
    for i in range(K):
        v+= [E[i]*np.cos(m*psi[i]) for m in range(deg+1)]+[E[i]*np.sin(m*psi[i]) for m in range(1,deg+1)]
    v=np.array(v); return v/E.max()
rows=[]
for kind in ('cot1','cot2','tan'):
    for r in ((1,2) if kind=='cot2' else (1,)):
        for tau in ((1,-1) if kind=='cot2' else (1,)):
            for _ in range(400):
                psi,E=resonant(kind,r,tau); rows.append(feats(psi,E))
Mx=np.array(rows); 
for name,sel in (('cot1 only',slice(0,400)),('cot1+cot2',slice(0,2000)),('all',slice(0,None))):
    s=np.linalg.svd(Mx[sel],compute_uv=False); print(name,Mx[sel].shape,'smallest sing. values',s[-8:]/np.sqrt(Mx[sel].shape[0]))
_,s,Vt=np.linalg.svd(Mx); v=Vt[-1].reshape(K,-1); print('null vector, coefficient index of sin2psi =',deg+2); print(np.round(v,4))

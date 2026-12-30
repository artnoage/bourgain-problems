# One set of exactly resonant waves with the correction of all harmonics, on one orbit H = Z/5 x (Z/5)^2 (Sections 1.2-1.5 of INDEPENDENT-PROOF.md).
# Tested: conj F = S F with S = -1 at the trivial character, vanishing of the first order, cancellation of all second-order oscillations,
# size of the remaining error (expected order (energy)^(3/2)).  Floating point; not part of the proof.
import numpy as np, itertools
from scipy.optimize import brentq
K=5; M=2; sh=(K,)*(1+M); e=lambda x: np.exp(2j*np.pi*x)
pts=[tuple(p) for p in itertools.product(range(K),repeat=1+M)]
add=lambda p,V,j: tuple((np.array(p)+j*np.array(V))%K)
def shift(F,V,j): return np.roll(F,[-(j*x)%K for x in V],axis=tuple(range(1+M)))
def kal(al): return [sum(al[c]*e(-c*j/K) for c in range(K))/K for j in range(K)]
def S(F,V,al): k=kal(al); return sum(k[j]*shift(F,V,j) for j in range(K))
def carriers(I):
    ks=[];L=set();k=1
    for _ in range(I):
        while True:
            new=[k,2*k]+[k-a for a in ks]+[k+a for a in ks]
            if not set(new)&L: break
            k+=1
        L|=set(new);ks.append(k);k+=1
    return ks
def mode(om,kind,q=1,s=1):
    al=-np.ones(K,int); j=np.arange(K)
    if kind=='tan1': al=-al; al[0]=-1; z=np.tan(om); return 1+1j*z,z.mean(),al
    al[1]=1; x=1/np.tan(om)
    if kind=='cot1': return 1j*(x+1j)*e(j/K),x.mean(),al
    al[1+q]=1; Cq=(x*e(-q*j/K)).mean(); g=np.angle(Cq); h=(e(j/K)-s*np.exp(1j*g)*e((1+q)*j/K))/2**.5
    return 1j*(x+1j)*h,x.mean()-s*abs(Cq),al
def build(rng,I):
    while True:
        Psi=rng.uniform(0,2*np.pi,sh); lines=[];used=set();ok=True
        kinds=[('cot1',1,1),('tan1',1,1),('q',1,1),('q',1,-1),('q',2,1),('q',2,-1)]
        for i in range(I):
            V=(1,)+tuple(rng.integers(0,K,M)); p0=pts[rng.integers(len(pts))]; lines.append((kinds[i%6],V,[add(p0,V,j) for j in range(K)]))
        for i,(kd,V,ln) in enumerate(lines):          # tune one private site of every line to exact resonance
            priv=[p for p in ln if sum(p in l[2] for l in lines)==1]
            if not priv: ok=False;break
            p=priv[0];jj=ln.index(p)
            def kap(om0):
                om=np.array([Psi[x] for x in ln]);om[jj]=om0;return mode(om,*kd)[1]
            g=np.linspace(.15,np.pi-.15,60) if kd[0]!='tan1' else np.linspace(-np.pi/2+.15,np.pi/2-.15,60)
            v=[kap(x) for x in g];r=[n for n in range(59) if v[n]*v[n+1]<0]
            if not r: ok=False;break
            Psi[p]=brentq(kap,g[r[0]],g[r[0]+1],xtol=1e-15)
        if ok and min(abs(np.sin(2*Psi[p])) for l in lines for p in l[2])>.15: return Psi,lines
def run(delta,seed,I=6):
    rng=np.random.default_rng(seed); Psi,lines=build(rng,I); u=np.exp(1j*Psi); ks=carriers(I); W=[];As=[];Ash=[]
    for kd,V,ln in lines:
        a,kap,al=mode(np.array([Psi[x] for x in ln]),*kd); assert abs(kap)<1e-12
        A=np.zeros(sh,complex)
        for x,z in zip(ln,a): A[x]=z
        A*=np.sqrt(delta/I)/abs(a).max(); As.append(A);Ash.append(np.conj(S(A,V,al)))
        best=None                                      # direction V' of Lemma 1.3, the same for all points of the line
        for v in itertools.product(range(K),repeat=M):
            d=(1,)+v; m=1e9
            for p in ln:
                o=[Psi[add(p,d,j)] for j in range(K)]; m=min(m,min(abs(np.sin(o[1:]))),abs(np.cos(o[0])+np.sin(o[0])*sum(1/np.tan(o[1:]))))
            if best is None or m>best[0]: best=(m,d)
        W.append(best)
    R={}
    for i in range(I):
        R[2*ks[i]]=(As[i]*np.conj(Ash[i]),i)
        for j in range(i):
            R[ks[i]-ks[j]]=(As[i]*np.conj(As[j])+np.conj(Ash[i])*Ash[j],i); R[ks[i]+ks[j]]=(As[i]*np.conj(Ash[j])+np.conj(Ash[i])*As[j],i)
    al1=-np.ones(K,int);al1[1]=1;D={}
    for r,(Rr,i) in R.items():
        d=W[i][1];Dr=np.zeros(sh,complex);done=set()
        for p in pts:
            if abs(Rr[p])<1e-18 or p in done: continue
            L=[add(p,d,j) for j in range(K)];o=np.array([Psi[x] for x in L]);Rj=np.array([Rr[x] for x in L]);s=np.sin(o);x=1/np.tan(o[1:]);hh=e(np.arange(K)/K)
            Th=np.cos(o[0])+s[0]*x.sum();cR=(np.conj(hh[1:])*Rj[1:]/s[1:]).sum();c=-(Rj[0]+s[0]*cR)/(2*Th)
            Dr[p]=(Rj[0]*(x.sum()-1j)-np.exp(1j*o[0])*cR)/(2j*Th)
            for j in range(1,K): Dr[L[j]]=(Rj[j]+2*c*np.exp(1j*o[j])*hh[j])/(2j*s[j])
            done|=set(L)
        assert abs(np.conj(u)*Dr+u*S(Dr,d,al1)+Rr).max()<1e-10
        D[r]=(Dr,np.conj(S(Dr,d,al1)))
    th=rng.uniform(0,1,2000);Z=0;Z2=0
    for i in range(I): Z=Z+As[i][...,None]*e(ks[i]*th)+Ash[i][...,None]*e(-ks[i]*th)
    for r,(a,b) in D.items(): Z2=Z2+a[...,None]*e(r*th)+b[...,None]*e(-r*th)
    en=sum(abs(a)**2+abs(b)**2 for a,b in zip(As,Ash))
    defect=abs(abs(u[...,None]+Z+Z2)**2-1-en[...,None]).max()
    nocorr=abs(abs(u[...,None]+Z)**2-1-en[...,None]).max()
    bad=0;neg=np.meshgrid(*[(-np.arange(K))%K]*(1+M),indexing='ij')
    for a,b in list(zip(As,Ash))+list(D.values()):
        fa=np.fft.fftn(a)
        if abs(fa).max()<1e-300: continue
        q=np.conj(np.fft.fftn(b)[tuple(neg)]);bad=max(bad,(np.minimum(abs(q-fa),abs(q+fa))).max()/abs(fa).max(),abs(q[0,0,0]+fa[0,0,0])/abs(fa).max())
    return en.max(),nocorr,defect,defect/en.max()**1.5,bad,min(w[0] for w in W)
if __name__=='__main__':
    print('seed  max energy   error without Z_2   error with Z_2   ratio to energy^1.5   sign relation (rel.)   min(sin,Theta)')
    for seed in (1,2,3):
        for d in (1e-2,1e-4,1e-6,1e-8): print(seed,' '.join('%12.3g'%x for x in run(d,seed)))

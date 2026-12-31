# attempt to break Theorems 1 and 2: smallest gap between eigenvalues of R_N(C) for coins in every kind of component (d=3, both signs of J), random coins for d=4
import numpy as np, sys, collections
from evolve import Rseq,TRI,SQ_EWNS
from follow import counts
from flood import fJh
rng=np.random.default_rng(int(sys.argv[1])); m3=int(sys.argv[2]); m4=int(sys.argv[3])
def coin(r0,r1,r2,d,sg):
    f,J2,h=fJh(r0,r1,r2,d); J=sg*np.sqrt(J2); q=1-r0*r0-r1*r1-r2*r2; E=np.exp(1j*d)
    m01=(q+2*r2*r2+J)/2; m12=(q+2*r0*r0+J)/2
    C=np.diag([r0,r1,r2]).astype(complex); C[0,1]=np.sqrt(m01); C[1,2]=np.sqrt(m12); C[1,0]=(r0*r1-r2*E)/C[0,1]; C[2,1]=(r1*r2-r0*E)/C[1,2]
    C[0,2]=-(r0*np.conj(C[1,0])+C[0,1]*r1)/C[1,2]; C[2,0]=(r0*r2-r1*E)/C[0,2]
    assert np.allclose(C@C.conj().T,np.eye(3),atol=1e-7),(C@C.conj().T); return C
want=collections.OrderedDict([('I f>0 h<=0',0),('I f<0',0),('I f>0 h>0',0),('II f>0',0),('II f<0',0)]); out={k:[] for k in want}
while min(want.values())<m3:
    n=4000; r=np.sort(rng.random((n,3)),1); d=rng.uniform(0,np.pi,n)*rng.choice([1,rng.random()**3],n); f,J2,h=fJh(*r.T,d); ok=J2>1e-6
    r,d,f,h=r[ok],d[ok],f[ok],h[ok]; c=counts(np.c_[r,d])
    for i in range(len(r)):
        if c[i] not in (4,6): continue
        key='II f>0' if c[i]==6 and f[i]>0 else 'II f<0' if c[i]==6 else 'I f<0' if f[i]<0 else 'I f>0 h<=0' if h[i]<=0 else 'I f>0 h>0'
        if want[key]>=m3: continue
        want[key]+=1; sg=1 if want[key]%2 else -1; C=coin(*r[i],d[i],sg); R,_,_=Rseq(C,TRI,160); e=np.linalg.eigvalsh(R[-1]); e2=np.linalg.eigvalsh(R[80])
        out[key].append((np.min(np.diff(e)),np.max(np.abs(e-e2)),*r[i],d[i],sg))
for k,v in out.items():
    v=np.array(v); g=np.sort(v[:,0]); j=np.argmin(v[:,0]); print('%-12s coins %d  gaps: min %.2e  5%% %.2e  median %.2e   R_160-R_80 at the minimum %.1e   point'%(k,len(v),g[0],g[len(g)//20],np.median(g),v[j,1]),np.round(v[j,2:],4),flush=True)
g=[]
for _ in range(m4):
    X=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); Q,T=np.linalg.qr(X); C=Q*(np.diag(T)/abs(np.diag(T))); R,_,_=Rseq(C,SQ_EWNS,100); e=np.linalg.eigvalsh(R[-1]); e2=np.linalg.eigvalsh(R[50]); g.append((np.min(np.diff(e)),np.max(np.abs(e-e2))))
g=np.array(g); s=np.sort(g[:,0]); print('d=4 Haar coins',m4,'min gap %.2e 5%% %.2e median %.2e; largest R_100-R_50 %.1e'%(s[0],s[len(s)//20],np.median(s),g[:,1].max()))
print('fraction of d=4 coins with gap < t:',[(t,float(np.mean(s<t))) for t in (.02,.01,.005,.0025)])

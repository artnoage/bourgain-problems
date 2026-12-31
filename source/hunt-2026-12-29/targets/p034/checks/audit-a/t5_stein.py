# Check of the ingredients of the SECOND derivation of Lemma 5 (integration by parts):
# (1) psi = s U - dbar U with U(s)=int_0^inf omega(|s|^2+tau)e^{-tau}dtau ;
# (2) E prod psi(S_x)^{+-} = sum_{x != x0} c_{x0 x} E dbar_x H(S) + O(d'^{-1/2}) .
import numpy as np, math, mpmath as mp
om=lambda t: 1/mp.sqrt(t) if t>1 else mp.mpf(1)
def u(t):
    # closed form: t<1: int_t^1 e^{t-r}dr + e^t int_1^inf r^{-1/2}e^{-r}dr ; t>=1: e^t Gamma(1/2,t)
    G=lambda a: mp.gammainc(mp.mpf(1)/2,a)
    return (1-mp.e**(t-1))+mp.e**t*G(1) if t<1 else mp.e**t*G(t)
for t in (0.0,0.3,0.9,1.5,4.0,20.0):
    du=mp.diff(u,t) if t>0 else mp.diff(u,mp.mpf('1e-9'))
    print("t=%5.2f  u-u'=%.10f  omega=%.10f"%(t,u(t)-du,om(t)))
rng=np.random.default_rng(11)
from scipy.special import erfcx, erfc
def U(s):
    t=np.abs(s)**2
    # Gamma(1/2,x)=sqrt(pi) erfc(sqrt x)
    a=math.sqrt(math.pi)*erfc(1.0)
    return np.where(t<1,(1-np.exp(np.minimum(t,1)-1))+np.exp(np.minimum(t,1))*a, math.sqrt(math.pi)*erfcx(np.sqrt(t)))
def dU_dbar(s):
    t=np.abs(s)**2; return s*(U(s)-1/np.maximum(1,np.sqrt(t)))
def psi(s): return s/np.maximum(1,np.abs(s))
def dpsi(s):  # d/ds
    a=np.abs(s); return np.where(a<1,1.0,.5/np.maximum(a,1))
def dbpsi(s): # d/dsbar of s*omega(|s|^2) = s^2 omega'
    a=np.abs(s); return np.where(a<1,0,-.5*s**2/np.maximum(a,1)**3)
s=rng.normal(size=10)+1j*rng.normal(size=10)
print("max|psi-(sU-dbarU)| =",np.abs(psi(s)-(s*U(s)-dU_dbar(s))).max())
def sample(Ps,eps,ny,n):
    y=np.exp(2j*np.pi*rng.random((n,ny))); d=len(Ps[0]); out=[]
    for P,e in zip(Ps,eps):
        S=np.zeros(n,complex)
        for p,ep in zip(P,e): S+=ep*np.prod(y[:,list(p)],axis=1)
        out.append(S/math.sqrt(d))
    return out
def c(Ps,eps,i,l):
    di=dict(zip(Ps[i],eps[i])); dl=dict(zip(Ps[l],eps[l])); return sum(di[p]*np.conj(dl[p]) for p in di if p in dl)/len(Ps[0])
# |I|=2: E psi(S1) conj psi(S2)  vs  c12 E[U(S1) conj(dpsi(S2))]
# |I|=3: E psi(S1) psi(S2) conj psi(S3): b=0 -> degree unbalanced -> 0 for equal petals; |I|=4: (+,+,-,-)
for j in (2,3):
    for d in (4,16,64):
        base=[tuple(range(i*(j-1),(i+1)*(j-1))) for i in range(d)]; ny=d*(j-1)
        for tr in range(2):
            eps=[np.exp(2j*np.pi*rng.random(d)) for _ in range(4)]; Ps=[base]*4
            if tr==1: # strongly correlated signs
                eps[1]=eps[0]*np.exp(1j*rng.normal(size=d)*0.8)
            L2=[];R2=[];L4=[];R4=[]
            for rep in range(8):
                S=sample(Ps,eps,ny,60000)
                L2.append((psi(S[0])*np.conj(psi(S[1]))).mean()); R2.append(c(Ps,eps,0,1)*(U(S[0])*np.conj(dpsi(S[1]))).mean())
                # H = U(S0) psi(S1) conj(psi(S2)) conj(psi(S3))
                L4.append((psi(S[0])*psi(S[1])*np.conj(psi(S[2])*psi(S[3]))).mean())
                R4.append(c(Ps,eps,0,1)*(U(S[0])*dbpsi(S[1])*np.conj(psi(S[2])*psi(S[3]))).mean()
                          +c(Ps,eps,0,2)*(U(S[0])*psi(S[1])*np.conj(dpsi(S[2]))*np.conj(psi(S[3]))).mean()
                          +c(Ps,eps,0,3)*(U(S[0])*psi(S[1])*np.conj(psi(S[2]))*np.conj(dpsi(S[3]))).mean())
            f=lambda v:(np.mean(v),np.std(v)/math.sqrt(len(v)))
            print("j=%d d'=%2d tr=%d |c12|=%.3f: |I|=2: lhs=%.4f rhs=%.4f |diff|=%.4f(+-%.4f) ; |I|=4: |lhs|=%.4f |rhs|=%.4f |diff|=%.4f(+-%.4f); d'^-1/2=%.3f"%(
                j,d,tr,abs(c(Ps,eps,0,1)),abs(f(L2)[0]),abs(f(R2)[0]),abs(f(L2)[0]-f(R2)[0]),f(L2)[1],abs(f(L4)[0]),abs(f(R4)[0]),abs(f(L4)[0]-f(R4)[0]),f(L4)[1],d**-.5))

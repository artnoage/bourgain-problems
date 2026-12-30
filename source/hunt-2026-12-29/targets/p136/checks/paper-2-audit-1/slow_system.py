"""Test of (4.11)-(4.12), of the time direction in Section 9.1 and of the reduction (4.13)-(4.15), m=1.
Full system: i dw_n/dt = d(Lambda+Z4+P)/d conj(w_n) with ALL active harmonics of the cells C_0, C_1.
Slow system: (4.12) with sigma = -lambda eps^2 t, solved with real sigma-derivatives; also the reduced system on N^perp."""
import pickle, numpy as np
from scipy.integrate import solve_ivp
K0=[dict(k) for k in pickle.load(open('K0.pkl','rb'))]
def V(s):
    d={}
    for n,c in s: d[n]=d.get(n,0)+c
    return d
def tau(k,j): return {n+44*j:c for n,c in k.items()}
L1=V([(2,-1),(8,1),(14,1),(24,-1),(38,-1),(42,1)]); L2=V([(35,1),(37,-1),(68,-1),(76,1),(81,1),(87,-1)])
L3=V([(0,1),(14,-1),(15,-1),(36,1),(59,1),(66,-1)]); S0=V([(0,1),(3,-1),(20,-1),(29,1),(33,1),(39,-1)])
S1=V([(24,1),(27,-1),(28,-1),(33,1),(37,1),(39,-1)])
kA=V([(20,1),(21,-2),(23,2),(24,-1)]); kB=V([(8,1),(9,-2),(11,2),(12,-1)])
kP=V([(4,-1),(9,1),(11,1),(21,-1),(23,-1),(28,1)]); kM=V([(4,1),(9,-2),(19,2),(24,-1)])
m=1
act=[(k,-1.0) for k in K0]+[(tau(L1,0),-1.),(tau(L1,1),-1.),(L2,-1.),(L3,-1.),(tau(S0,1),-1.),(tau(S1,1),-1.)]
for j in (0,1): act+=[(tau(kA,j),-1.),(tau(kB,j),-1.),(tau(kP,j),.5),(tau(kM,j),.5)]
# an active vector must live on A (no switch mode of C_0)
A=[n for n in range(88) if n not in (33,39)]
assert all(set(k)<=set(A) for k,_ in act)
idx={n:i for i,n in enumerate(A)}; nn=np.array(A,float)
KM=np.zeros((len(act),len(A)))
for r,(k,_) in enumerate(act):
    for n,c in k.items(): KM[r,idx[n]]=c
sk=np.array([s for _,s in act]); absK=np.abs(KM)
print('active harmonics',len(act),'modes',len(A))
weak=[9,11,19,21,23]
kap=[1.0,0.5]; vs=0.3
J0=np.array([kap[n//44]*(vs if n%44 in weak else 1.0) for n in A])
def monos(w):  # w^{[k]}
    mod=np.abs(w); ph=w/mod
    return np.exp(absK@np.log(mod))*np.exp(1j*(KM@(-np.angle(w))))
def full_rhs(lam):
    def f(t,w):
        M=np.sum(np.abs(w)**2)
        mk=monos(w)                                 # = prod I^{|k|/2} e^{i k theta}
        # d/d conj w_n of Re w^[k] = (1/2)(d w^[k]/d conj w_n + conj(d w^[k]/d w_n))
        # w^[k] has conj(w_n)^{k_n} (k_n>0) and w_n^{-k_n} (k_n<0)
        pos=np.where(KM>0,KM,0.); neg=np.where(KM<0,-KM,0.)
        c1=(lam*sk*mk)@pos/np.conj(w)*0.5
        c2=np.conj((lam*sk*mk)@neg/w)*0.5
        dH=nn**2*w+2*lam*M*w-lam*np.abs(w)**2*w+c1+c2
        return -1j*dH
    return f
def H_full(w,lam):
    I=np.abs(w)**2
    return np.sum(nn**2*I)+lam*I.sum()**2-lam/2*np.sum(I**2)+lam*np.sum(sk*monos(w).real)
def slow_rhs(eps):
    def f(s,y):
        J,phi=y[:len(A)],y[len(A):]
        W=eps**2*sk*np.exp(absK/2@np.log(J)); c=np.cos(KM@phi); si=np.sin(KM@phi)
        dphi=J-((W*c)@(absK/2))/J
        dJ=-(W*si)@KM
        return np.concatenate([dJ,dphi])
    return f
rng=np.random.default_rng(1)
for lam in (1.3,-0.7):
    eps=0.5
    th0=rng.uniform(0,2*np.pi,len(A)); J=J0*(1+0.2*rng.uniform(-1,1,len(A)))
    w0=eps*np.sqrt(J)*np.exp(-1j*th0)
    T=1.5
    sol=solve_ivp(full_rhs(lam),(0,T),w0,method='DOP853',rtol=1e-11,atol=1e-13,max_step=1e-4*3)
    wT=sol.y[:,-1]
    s1=-lam*eps**2*T
    ss=solve_ivp(slow_rhs(eps),(0,s1),np.concatenate([J,th0]),method='DOP853',rtol=1e-12,atol=1e-13)
    JT=ss.y[:len(A),-1]; phT=ss.y[len(A):,-1]
    M=np.sum(np.abs(w0)**2)
    thT=phT-(nn**2+2*lam*M)/(lam*eps**2)*s1
    err=np.max(np.abs(np.abs(wT)**2/eps**2-JT)); eph=np.max(np.abs(wT-eps*np.sqrt(JT)*np.exp(-1j*thT)))
    print(f'lambda={lam}: sigma_1={s1:.4f}, max|dJ|={np.max(np.abs(JT-J)):.3e}, error in J {err:.2e}, error in w {eph:.2e}, energy drift {abs(H_full(wT,lam)-H_full(w0,lam)):.1e}')
    # time direction: the reversed solution (J(-s),-phi(-s))
    r=solve_ivp(slow_rhs(eps),(0,-s1),np.concatenate([J,-th0]),method='DOP853',rtol=1e-12,atol=1e-13)
    print('   reversal: max|J(-s) - J~(s)| =',np.max(np.abs(r.y[:len(A),-1]-JT)))
    # reduction: J stays in J(0)+N^perp
    def col(f): return np.array([f(n) for n in A],float)
    Nb=np.array([col(lambda n:n//44==j and n%44 not in weak and n%44 not in (33,39)) for j in (0,1)]+[col(lambda n:n//44==j and n%44 in weak) for j in (0,1)]+[col(lambda n:n//44==1 and n%44 in (33,39)),col(lambda n:n%2),nn,nn**2])
    print('   max |N-component of J(T)-J(0)| =',np.max(np.abs(Nb@(JT-J))/np.linalg.norm(Nb,axis=1)))

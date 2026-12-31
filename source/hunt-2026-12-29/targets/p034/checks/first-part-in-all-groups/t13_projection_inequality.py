# Test of Proposition 4 / Theorem 1 in the new form: |Pi_T a|^2 <= int int k conj(a)a' + (2/log 2) int log(1+r) dnu
# (r = K_W/kappa - 1), for finite groups Z/n and Z/m x Z/n; also Lemma 1 (monotone, <= log|S|) and the value of J at other weights.
import numpy as np, math
rng=np.random.default_rng(5)
def chars(ms):
    g=np.stack(np.meshgrid(*[np.arange(m) for m in ms],indexing='ij'),-1).reshape(-1,len(ms)); return g
def ker(S,w,nu,g,ms):
    V=np.exp(2j*np.pi*((g/np.array(ms))@np.array(S).T))*(w*np.sqrt(nu))[:,None]
    Q,R=np.linalg.qr(V); return Q@Q.conj().T/np.sqrt(np.outer(nu,nu))
def J(S,w,nu,g,ms): return float(np.log(np.maximum(np.real(np.diag(ker(S,w,nu,g,ms))),1e-300))@nu)
def add(S,T,ms): return sorted({tuple((a+b)%m for a,b,m in zip(s,t,ms)) for s in S for t in T})
bad=0; rat=[]; mx=-9; mono=-9; other=-9; n1=0; mn=9; atoms=0
for trial in range(160):
    ms=[(12,),(16,),(30,),(4,6),(3,9),(2,2,5),(6,6)][trial%7]; g=chars(ms); n=len(g)
    nu=rng.exponential(size=n)**(1+2*(trial%4))+1e-4
    if trial%4==3: nu[rng.integers(n)]+=nu.sum()*rng.random()*2
    nu/=nu.sum(); zero=tuple([0]*len(ms))
    gens=[tuple(int(v) for v in g[rng.integers(1,n)]) for _ in range(int(rng.integers(1,3)))]
    T0=sorted({zero}|set(gens)|{tuple((-a)%m for a,m in zip(t,ms)) for t in gens}); T=T0
    S1=[zero]
    for _ in range(int(rng.integers(0,4))): S1=add(S1,T0,ms)
    S2=add(S1,T0,ms); w=np.ones(n)
    for _ in range(3000):
        K=ker(S1,w,nu,g,ms); kap=np.real(np.diag(K)); m=(np.abs(K)**2/kap[None,:])@nu; w=w*m**-.5; w/=w.max(); w=np.maximum(w,1e-6)
    K1=ker(S1,w,nu,g,ms); K2=ker(S2,w,nu,g,ms); k1=np.real(np.diag(K1)); k2=np.real(np.diag(K2))
    k=np.abs(K1)**2/np.sqrt(np.outer(k1,k1)); com=max(0,2-2*float(nu@k@nu));
    if com>1e-3: continue
    n1+=1; J1=float(np.log(k1)@nu); mx=max(mx,J1-math.log(len(S1))); mn=min(mn,J1); atoms+=int(nu.max()*len(S1)>1); mono=max(mono,J1-float(np.log(k2)@nu))
    other=max(other,max(J(S1,w*np.exp(.7*rng.normal(size=n)),nu,g,ms)-J1 for _ in range(5)))
    gam=float(np.log(np.maximum(k2/k1,1))@nu)
    tv=np.exp(2j*np.pi*((g/np.array(ms))@np.array(T).T)); Q,_=np.linalg.qr(np.sqrt(nu)[:,None]*tv)
    for _ in range(6):
        c=int(rng.integers(3)); a=np.exp(2j*np.pi*rng.random(n)) if c==0 else (np.exp(2j*np.pi*(g/np.array(ms))@g[rng.integers(n)]) if c==1 else (rng.random(n)*np.exp(2j*np.pi*rng.random(n))))
        h=(Q@(Q.conj().T@(np.sqrt(nu)*a)))/np.sqrt(nu); lhs=float((np.abs(h)**2)@nu); I=float(np.real((nu*a.conj())@k@(nu*a))); err=3*math.sqrt(com)*max(1,np.abs(h).max())
        rhs=I+2/math.log(2)*gam; bad+= lhs>rhs+err+1e-9; rat.append((lhs/rhs if rhs>1e-9 else 0,gam))
r=np.array(rat); z=r[r[:,1]>.01]
print("cases",n1,"functions",len(r),"violations",bad,"; max quotient (gamma>0.01)",round(float(z[:,0].max()),4),"of",len(z),"; max quotient all",round(float(r[:,0].max()),6))
print("min J(W) =",mn,"; cases with an atom > 1/|S1|:",atoms)
print("J(W')-log|S'| max",mx,"; J(W')-J(W) max",mono,"; J(other weight)-J(W') max",other)

"""perturbations of coins with a type IV fibre over w = 1 (3.1 with Re T_2 = 0): the four critical points near k = 0, w = 1, found by Newton's method. auditor's code"""
import numpy as np, sys, itertools
from collections import Counter
from t3 import expH
def coin4(a,tau,x,y,T00,T2=None):
    b=np.sqrt(1-a*a); s=2**-.5; phi=np.array([a,a,b,b])*s; e1=np.array([1,-1,0,0])*s; e2=np.array([0,0,1,-1])*s; e0=np.array([b,b,-a,-a])*s
    T=np.zeros((3,3),complex); T[:2,:2]=np.array([[0,1j*tau],[-1j*tau,0]]) if T2 is None else T2
    xy=np.array(x)+1j*np.array(y); T[:2,2]=xy; T[2,:2]=xy.conj(); T[2,2]=T00
    V=(T+1j*np.eye(3))@np.linalg.inv(T-1j*np.eye(3)); E=np.stack([e1,e2,e0],1); return np.outer(phi,phi)+E@V@E.T
S=[c for n in range(5) for c in itertools.combinations(range(4),n)]
ex=np.array([(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)]); EX=np.array([ex[list(s)].sum(0) if s else np.zeros(3) for s in S]).astype(float)
def coef(C): return np.array([(-1)**len(s)*(np.linalg.det(C[np.ix_(s,s)]) if s else 1) for s in S])
def jet(m,u):
    """u = (k1,k2,theta), z = e^{i theta}: f, gradient, Hessian"""
    e=m*np.exp(1j*(u@EX.T)); f=e.sum(-1); g=1j*(e@EX); H=-np.einsum('...s,si,sj->...ij',e,EX,EX); return f,g,H
def four(C,rad,rng,n=400):
    m=coef(C); u=(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))*rad*np.array([1,1,rad])
    for _ in range(40):
        f,g,H=jet(m,u); F=np.stack([f,g[:,0],g[:,1]],1); J=np.stack([g,H[:,0,:],H[:,1,:]],1)
        try: d=np.linalg.solve(J,F[...,None])[...,0]
        except np.linalg.LinAlgError: return None
        sc=np.minimum(1,2*rad/np.maximum(np.linalg.norm(d,axis=1),1e-300)); u=u-d*sc[:,None]
    f,g,H=jet(m,u); r=abs(f)+abs(g[:,0])+abs(g[:,1]); ok=(r<1e-12)&(np.linalg.norm(u,axis=1)<12*rad); sol=[]
    for v in u[ok]:
        if all(np.linalg.norm(v-w)>1e-5*rad for w in sol): sol.append(v)
    out=[]
    for v in sol:
        f,g,H=jet(m,v); real=np.linalg.norm(v.imag)<1e-7*rad; h=np.linalg.det(-H[:2,:2]/g[2]); out.append((v,real,h.real if real else None))
    return out
if __name__=='__main__':
    rng=np.random.default_rng(5); cnt=Counter(); between=Counter(); miss=0
    for it in range(int(sys.argv[1])):
        a=rng.uniform(.2,.9); tau=rng.choice([-1,1])*rng.uniform(.3,2); x=rng.normal(size=2); y=rng.choice([-1,1],2)*rng.uniform(.3,2,2); T00=rng.normal(); C0=coin4(a,tau,x,y,T00)
        for eps in (1e-3,1e-5):
          for k in range(10):
            A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; C=C0@expH(H/np.linalg.norm(H),eps); o=four(C,eps**.5,rng)
            if o is None or len(o)!=4: miss+=1; continue
            re=sorted([(v[2].real,'s' if h<0 else 'e') for v,r,h in o if r]); nr=[v for v,r,h in o if not r]; key=(''.join(t for _,t in re),len(nr)); cnt[key]+=1
            if len(nr)==2 and len(re)==2: between[(key[0],bool(re[0][0]<nr[0][2].real<re[1][0]))]+=1
    print('coins with exactly 4 critical points found near the triple point:',sum(cnt.values()),'others',miss); print(cnt); print('level of the non-real pair (angle) between the two real levels?',between)

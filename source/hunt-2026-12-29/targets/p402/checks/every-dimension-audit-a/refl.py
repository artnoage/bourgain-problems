# Sanity experiment (floating point, not a proof): reflection groups in N disjoint balls of R^3; law of Z(b;q_a,p_a') under theta_{a,a'}.
import numpy as np, sys
rng=np.random.default_rng(7)
def R(v): v=v/np.linalg.norm(v); return np.eye(len(v))-2*np.outer(v,v)
def J(v): return v/np.dot(v,v)
def Jp(v): return R(v)/np.dot(v,v)
class El:
    __slots__=('p','q','l','O','w')
    def __init__(s,p,q,l,O,w): s.p,s.q,s.l,s.O,s.w=p,q,l,O,w
    def __call__(s,x): return s.p+s.l*s.O@J(x-s.q)
def mul(a,b):
    w=b.p-a.q; n=w@w
    return El(a(b.p), b.q+b.l*b.O.T@J(a.q-b.p), a.l*b.l/n, a.O@R(w)@b.O, a.w+b.w)
def words(C,r,tau):
    N=len(C); gens=[El(C[i],C[i],r[i]**2,np.eye(3),(i,)) for i in range(N)]
    out=[];st=list(gens)
    while st:
        g=st.pop()
        if g.l<=tau: out.append(g); continue
        for i in range(N):
            if i!=g.w[-1]: st.append(mul(g,gens[i]))
    return gens,out
def delta(C,r,n=5):
    # critical exponent estimate: spectral radius of sum over words of length n via partition function ratio
    N=len(C); gens=[El(C[i],C[i],r[i]**2,np.eye(3),(i,)) for i in range(N)]
    lev=[gens]
    for k in range(n-1): lev.append([mul(g,gens[i]) for g in lev[-1] for i in range(N) if i!=g.w[-1]])
    L1=np.array([g.l for g in lev[-1]]);L0=np.array([g.l for g in lev[-2]])
    lo,hi=0.01,3
    for _ in range(60):
        m=(lo+hi)/2
        if (L1**m).sum()>(L0**m).sum(): lo=m
        else: hi=m
    return m
def check_chain(gens,out,k=2):
    pass
def experiment(C,r,tau,name,npairs=60):
    gens,S=words(C,r,tau); d=delta(C,r); idx=rng.integers(0,len(S),(npairs,2))
    P=np.array([g.p for g in S]);Q=np.array([g.q for g in S]);L=np.array([g.l for g in S]);O=np.array([g.O for g in S])
    first=np.array([g.w[0] for g in S]); last=np.array([g.w[-1] for g in S])
    lam=[];dets=[]
    for i,j in idx:
        a,ap=S[i],S[j]
        ok=(first!=a.w[-1])&(last!=ap.w[0])
        y,x=a.q,ap.p
        U=P[ok]-y; V=x-Q[ok]
        nu=(U**2).sum(1); nv=(V**2).sum(1)
        w=(1/nu)**(d)*(L[ok]/nv)**d; w/=w.sum()
        RU=np.eye(3)[None]-2*U[:,:,None]*U[:,None,:]/nu[:,None,None]
        RV=np.eye(3)[None]-2*V[:,:,None]*V[:,None,:]/nv[:,None,None]
        Z=(L[ok]/tau/nu/nv)[:,None,None]*(RU@O[ok]@RV)
        F=np.concatenate([Z.reshape(len(Z),9),np.ones((len(Z),1))],1)
        sc=np.sqrt((w[:,None]*Z.reshape(len(Z),9)**2).sum()); F[:,:9]/=sc
        M=(F*w[:,None]).T@F
        lam.append(np.linalg.eigvalsh(M)[0])
    lam=np.array(lam)
    print(f'{name}: N={len(C)} delta~{d:.3f} #S_tau={len(S)} smallest eigenvalue of E[(Z,1)(Z,1)^T]: median {np.median(lam):.2e} min {lam.min():.2e} max {lam.max():.2e}')
    return lam
def balls(N,flat,rad,kind='plane'):
    while True:
        if kind=='plane':
            C=np.column_stack([rng.uniform(-1,1,N),rng.uniform(-1,1,N),flat*rng.uniform(-1,1,N)])
        elif kind=='circle':
            t=rng.uniform(0,2*np.pi,N); C=np.column_stack([np.cos(t),np.sin(t),0*t])+flat*rng.uniform(-1,1,(N,3))
        elif kind=='sphere':
            C=rng.normal(size=(N,3)); C/=np.linalg.norm(C,axis=1)[:,None]; C=C*(1+flat*rng.uniform(-1,1,(N,1)))
        D=np.linalg.norm(C[:,None]-C[None],axis=2)+10*np.eye(N)
        if D.min()>2.2*rad: return C,np.full(N,rad)
for kind in ('plane','circle','sphere'):
    for flat in (1,0.3,0.1,0.03,0.0):
        N,rad=(8,0.22) if kind!='circle' else (6,0.28)
        C,r=balls(N,flat,rad,kind)
        if kind=='sphere' and flat==0:
            # limit set of the reflection group in balls orthogonal to S^2: centres at distance sqrt(1+r^2)
            C=C/np.linalg.norm(C,axis=1)[:,None]*np.sqrt(1+rad**2)
        experiment(C,r,3e-4,f'{kind} flat={flat}')

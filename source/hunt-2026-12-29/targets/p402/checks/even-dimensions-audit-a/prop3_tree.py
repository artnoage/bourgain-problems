import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(11)
def randO(d):
    q,r=np.linalg.qr(rng.standard_normal((d,d))); return q*np.sign(np.diag(r))
def expskew(v,d):
    from scipy.linalg import expm
    A=np.zeros((d,d)); A[np.triu_indices(d,1)]=v; return expm(A-A.T)
# ---- Prop 3: four products close to one matrix c, norms rho0-separated: how big can c be?
def worst(p,rho0,tries=12):
    d=2*p; n=d*(d-1)//2; best=np.inf
    for _ in range(tries):
        S=[randO(d) for _ in range(4)]
        r=[1.0,1.0+rho0,1.0,1.0+rho0]
        def f(z):
            Y=[r[i]*S[i]@expskew(z[i*n:(i+1)*n],d) for i in range(4)]
            P=[Y[a]@Y[b] for a in (0,1) for b in (2,3)]; P=[A[:p,:p] for A in P]
            c=sum(P)/4; nc=np.linalg.norm(c)
            return sum(np.linalg.norm(A-c)**2 for A in P)/(nc**2+1e-300)
        z=np.zeros(4*n)
        for _ in range(3):
            o=minimize(f,z,method='BFGS',options={'maxiter':400}); z=o.x
        best=min(best,np.sqrt(f(z)))
    return best
for p in (1,2):
    print("p=%d: min over configurations of (spread/|c|)/rho0^2 :"%p,[ (r,round(worst(p,r,8 if p==1 else 3)/r**2,3)) for r in (.4,.2,.1,.05)])
# ---- Prop 4: the tree inequality for finite laws, all classes, no '*' part (e0=0)
def J(nu,wn,Xs,ps,P,wP,M):
    acc=0
    for X,p in zip(Xs,ps): acc=acc+p*np.exp(1j*M*(nu@X@P.T))
    return (np.abs(acc)*wn[:,None]*wP[None,:]).sum()
def prod(laws):
    Xs,ps=[np.eye(2)],[1.0]
    for L,q in laws: Xs,ps=[A@B for A in Xs for B in L],[s*t for s in ps for t in q]
    return Xs,ps
def child(nu,wn,L,q):      # law of X^T xi - X'^T xi'
    fl=np.array([X.T@x for X in L for x in nu]); wf=np.array([s*t for s in q for t in wn])
    if len(fl)>40:      # exact merge impossible; keep exact (sizes are small by design)
        pass
    return np.array([x-y for x in fl for y in fl]),np.array([s*t for s in wf for t in wf])
mx=0
for trial in range(400):
    M=10**rng.uniform(0,2.5); k=4
    laws=[]
    for _ in range(k):
        a=int(rng.integers(1,4)); laws.append(([rng.uniform(.5,2)*randO(2) for _ in range(a)],rng.dirichlet(np.ones(a))))
    nu=rng.uniform(-1,1,(2,2)); wn=rng.dirichlet(np.ones(2)); P=rng.uniform(-1,1,(2,2)); wP=rng.dirichlet(np.ones(2))
    lhs=J(nu,wn,*prod(laws),P,wP,M)
    # one level on each side, random partition of the values into classes
    def classes(L,q):
        lab=rng.integers(0,len(L),len(L)); out=[]
        for t in set(lab): 
            idx=[i for i in range(len(L)) if lab[i]==t]; m=sum(q[i] for i in idx); out.append((m,[L[i] for i in idx],[q[i]/m for i in idx]))
        return out
    tot=0
    for m,L,q in classes(*laws[0]):
        n2,w2=child(nu,wn,L,q)
        for m2,L2,q2 in classes([X.T for X in laws[3][0]],laws[3][1]):
            P2,wP2=child(P,wP,L2,q2)
            tot+=m*m2*J(n2,w2,*prod(laws[1:3]),P2,wP2,M)
    mx=max(mx,lhs/tot**.25)
print("tree inequality (3.11), one level on each side, no exceptional class: max lhs/rhs =",mx)

# Lemma 3Z and Lemma 4Z: random regions in Z^2, random potentials, several couplings; exact rational identities for (a), floats for (b)-(d)
import numpy as np, random, itertools
from flint import fmpq, fmpq_mat
rng=np.random.default_rng(5); random.seed(5)
def lap(L):
    idx={p:i for i,p in enumerate(L)}; n=len(L); M=np.zeros((n,n))
    for p,i in idx.items():
        for d in ((1,0),(0,1)):
            q=(p[0]+d[0],p[1]+d[1])
            if q in idx: M[i,idx[q]]=M[idx[q],i]=1
    return M
worst={'b':0,'bphi':0,'c':0,'d':0,'dc':0}; cnt=0; exact=0
for trial in range(4000):
    n=random.randint(2,6); L=[(i,j) for i in range(n) for j in range(n) if random.random()<0.8]
    if len(L)<2: continue
    lam=10**random.uniform(0.6,3.5)
    e0=2.0; Cv=1.0
    vv=rng.uniform(-1,1,len(L)); e=rng.uniform(-2,2)
    k=random.randint(1,min(5,len(L)))
    V=random.sample(range(len(L)),k); W=[i for i in range(len(L)) if i not in V]
    # make V resonant in half of the cases
    if random.random()<0.6:
        for i in V: vv[i]=e*0.4999+rng.normal()*10**(-random.uniform(0,6)); 
        e=e*0.4999
    D=lap(L); A=lam*np.diag(vv-e)+D
    if W:
        AW=A[np.ix_(W,W)]
        if abs(np.linalg.det(AW))<1e-300: continue
        Gp=np.linalg.inv(AW); g=max(1,np.linalg.norm(Gp,2))
        S=A[np.ix_(V,V)]-D[np.ix_(V,W)]@Gp@D[np.ix_(W,V)]
        detW=np.linalg.slogdet(AW)
    else:
        g=1; S=A[np.ix_(V,V)]; detW=(1,0)
    s0=lam*(Cv+e0)+4+16*g
    phi=np.linalg.det(S)
    worst['b']=max(worst['b'],np.linalg.norm(S,2)/s0); worst['bphi']=max(worst['bphi'],abs(phi)/s0**len(V))
    try: G=np.linalg.inv(A)
    except np.linalg.LinAlgError: continue
    nG=np.linalg.norm(G,2)
    if abs(phi)>1e-200 and nG<1e12:
        worst['c']=max(worst['c'], nG**(-len(V))/abs(phi))
        if nG>=50*g*g:
            worst['d']=max(worst['d'], abs(phi)/(50*g*g*len(V)*s0**(len(V)-1)/nG)); worst['dc']+=1
    cnt+=1
    if trial%40==0:
        # exact check of (a)
        q=lambda x: fmpq(int(round(x*10**6)),10**6)
        n_=len(L); Aq=fmpq_mat(n_,n_,[q(A[i,j]) for i in range(n_) for j in range(n_)])
        if W:
            AWq=fmpq_mat(len(W),len(W),[Aq[i,j] for i in W for j in W])
            if AWq.det()==0: continue
            Gq=AWq.inv()
            B=fmpq_mat(len(V),len(W),[Aq[i,j] for i in V for j in W]); Bt=fmpq_mat(len(W),len(V),[Aq[i,j] for i in W for j in V])
            Sq=fmpq_mat(len(V),len(V),[Aq[i,j] for i in V for j in V])-B*Gq*Bt
            assert Aq.det()==AWq.det()*Sq.det(); exact+=1
print("Lemma 3Z: cases",cnt,"exact identities (a):",exact,"max ratios (must be <=1):",worst)

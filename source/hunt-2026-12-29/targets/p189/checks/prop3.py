# Checks for Proposition 3 of the note P189 v1:
#  (3.3), (3.4), (3.5), the Lagrange identity before (3.6), operator form of alpha_j, beta_j,
#  second-order perturbation formula (3.2), the "functions of the past" statement of Step 3.
import numpy as np, itertools
rng=np.random.default_rng(12345)
def box(n,B,rng):
    V=rng.uniform(-B,B,n)
    H=np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    E,P=np.linalg.eigh(H)
    return V,H,E,P
mx={k:0.0 for k in ['3.3','3.4','lag','opA','opB','3.2a','3.2b','past','sumalpha']}
for trial in range(300):
    n=int(rng.integers(6,30)); B=float(rng.choice([1.,2.,4.]))
    V,H,E,P=box(n,B,rng)
    q=int(rng.integers(1,min(6,n)+1)); S=np.sort(rng.choice(n,q,replace=False))
    k=rng.integers(1,4,q)*rng.choice([-1,1],q)
    ph=np.zeros((n+2,n)); ph[1:n+1,:]=P       # ph[x,i], x=0..n+1
    VV=np.zeros(n+2); VV[1:n+1]=V
    dot=np.zeros((n+2,n))
    for x in range(1,n+1): dot[x]=E*ph[x]-ph[x-1]
    def al(j,x): return np.sum(k*E[S]**j*ph[x,S]**2)
    def be(j,x): return np.sum(k*E[S]**j*ph[x,S]*dot[x,S])
    def ga(j,x): return np.sum(k*E[S]**j*dot[x,S]**2)
    A=(P[:,S]*k)@P[:,S].T
    scale=max(1,np.abs(k).sum())*(np.abs(E).max()+1)**(q+1)
    for j in range(q+1):
        HA=np.linalg.matrix_power(H,j)@A
        for x in range(1,n+1):
            mx['opA']=max(mx['opA'],abs(al(j,x)-HA[x-1,x-1])/scale)
            nxt=HA[x-1,x] if x<n else 0.0
            mx['opB']=max(mx['opB'],abs(be(j,x)-(nxt+VV[x]*HA[x-1,x-1]))/scale) if x<n else mx['opB']
        for x in range(1,n):
            mx['3.3']=max(mx['3.3'],abs(al(j,x+1)-(ga(j,x)-2*VV[x]*be(j,x)+VV[x]**2*al(j,x)))/scale)
            mx['3.4']=max(mx['3.4'],abs(al(j+1,x+1)-(be(j,x+1)+be(j,x)-VV[x]*al(j,x)))/scale)
    # Lagrange identity with i_1=min S
    if q>=2:
        c=np.array([1.0])
        for i in S[1:]: c=np.convolve(c,np.array([1.0,-E[i]]))/(E[S[0]]-E[i])
        c=c[::-1]                       # c[j] coefficient of E^j
        for x in range(1,n+1):
            lhs=sum(c[j]*al(j,x) for j in range(q)); rhs=k[0]*ph[x,S[0]]**2
            mx['lag']=max(mx['lag'],abs(lhs-rhs)/(np.abs(c).sum()*scale))
        assert np.abs(c).sum()<=np.prod((1+np.abs(E[S[1:]]))/np.abs(E[S[0]]-E[S[1:]]))*(1+1e-9)
    # sum over x of alpha
    mx['sumalpha']=max(mx['sumalpha'],abs(sum(al(0,x) for x in range(1,n+1))-k.sum()))
    # (3.2)
    x=int(rng.integers(1,n+1)); h=1e-5
    def ev(s):
        G=H.copy(); G[x-1,x-1]=s; return np.linalg.eigvalsh(G)
    gap=np.min(np.diff(E))
    if gap>1e-2:
        d1=(ev(V[x-1]+h)-ev(V[x-1]-h))/(2*h); mx['3.2a']=max(mx['3.2a'],np.abs(d1-ph[x]**2).max())
        d2=(ev(V[x-1]+1e-4)-2*E+ev(V[x-1]-1e-4))/1e-8
        ex=np.array([2*sum(ph[x,i]**2*ph[x,jj]**2/(E[i]-E[jj]) for jj in range(n) if jj!=i) for i in range(n)])
        mx['3.2b']=max(mx['3.2b'],np.abs(d2-ex).max()/(1+np.abs(ex).max()/gap))
    # past: rebuild beta, gamma from (E, phi(x0-1), phi(x0)) and V_{x0..x-1} only
    x0=int(rng.integers(1,n)); psi={x0-1:ph[x0-1,S].copy(),x0:ph[x0,S].copy()}
    for x in range(x0,min(n,x0+6)):
        dpsi=E[S]*psi[x]-psi[x-1]
        for j in range(q):
            b1=np.sum(k*E[S]**j*psi[x]*dpsi); g1=np.sum(k*E[S]**j*dpsi**2)
            mx['past']=max(mx['past'],abs(b1-be(j,x))/scale,abs(g1-ga(j,x))/scale)
        psi[x+1]=(E[S]-VV[x])*psi[x]-psi[x-1]
for a,b in mx.items(): print(a,'%.2e'%b)

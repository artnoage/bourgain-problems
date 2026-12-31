# Part A: Lemma 6 for families WITH relations and repetitions in finite cyclic groups and Z_2^k (algebraic identity, bounds).
# Part B: Proposition 2, j=2, Walsh functions, complete and random bipartite graphs, all 2^{|X|+|Y|} Fourier coefficients.
import numpy as np, itertools, math
rng=np.random.default_rng(2)
def groups():
    # list of (elements as tuples, mods)
    for mods in ((9,),(2,2,2,2),(4,3)):
        yield mods,list(itertools.product(*[range(m) for m in mods]))
def ch(a,g,mods): return np.exp(2j*np.pi*sum(x*y/m for x,y,m in zip(a,g,mods)))
worst=0; n0=0
for mods,G in groups():
    for trial in range(25):
        nv=5; V=[G[rng.integers(len(G))] for _ in range(nv)]
        if trial%3==0: V[1]=V[0]
        rho=rng.uniform(.2,1)
        K=6; pts=np.exp(2j*np.pi*rng.random((K,nv))); wt=rng.random(K); wt/=wt.sum()   # sigma: 6 atoms
        ns=np.array(list(itertools.product((-1,0,1),repeat=nv)))
        l=np.abs(ns).sum(1)
        mom=np.array([(wt*np.prod(pts**n,axis=1)).sum() for n in ns])
        char=[tuple(int(sum(n[i]*V[i][q] for i in range(nv))%mods[q]) for q in range(len(mods))) for n in ns]
        W=sum((rho/2)**li for li,c in zip(l,char) if not any(c))
        d2=max(abs(m) for m,li in zip(mom,l) if li>0)
        VG=np.array([[ch(v,g,mods) for v in V] for g in G])                # |G| x nv
        es=[(0,2),(0,3),(1,2),(1,4)]; ep=np.exp(2j*np.pi*rng.random(4)); j=2
        third=np.exp(2j*np.pi*np.arange(3)/3)
        tot=0; cnt=0
        for tt in itertools.product(range(3),repeat=nv):
            t=third[list(tt)]
            w=pts*np.conj(t)                                                # atoms of sigma^t
            N=sum(wt[a]*np.prod(1+rho*np.real(VG*np.conj(w[a])),axis=1) for a in range(K))
            pt=sum(e*t[a]*t[b]*VG[:,a]*VG[:,b] for e,(a,b) in zip(ep,es))
            tot+=(pt*N).mean(); cnt+=1
            if cnt%60==1:
                assert N.min()>-1e-12
                for c in G:
                    co=(N*np.conj([ch(c,g,mods) for g in G])).mean()
                    form=sum((rho/2)**li*np.conj(m*np.conj(np.prod(t**n))) for n,li,m,q in zip(ns,l,mom,char) if q==c)
                    assert abs(co-form)<1e-10
                    if any(c): assert abs(co)<=W*d2+1e-12
                    else: assert abs(co-1)<=W*d2+1e-12
        rhs=(rho/2)**j*sum(e*(wt*pts[:,a]*pts[:,b]).sum() for e,(a,b) in zip(ep,es))
        worst=max(worst,abs(tot/cnt-rhs)); n0+=1
print("Lemma 6: %d random cases with relations; max error of the averaged identity %.2e; all coefficient bounds hold"%(n0,worst))

def psi(s): return s/np.maximum(1,np.abs(s))
def prop2(nx,ny,deg,rho=1.0,ns=2000000,tries=200):
    # bipartite graph: each x joined to deg points of Y
    adj=np.zeros((nx,ny))
    for x in range(nx): adj[x,rng.permutation(ny)[:deg]]=1
    best=None
    for _ in range(tries):
        e=np.exp(2j*np.pi*rng.random((nx,ny)))*adj
        c=np.abs(e@e.conj().T)/deg; np.fill_diagonal(c,0)
        if best is None or c.max()<best[0]: best=(c.max(),e)
    d1,e=best
    # choose t maximising Re int p^t N^t among random t (existence is by the mean)
    subX=np.array(list(itertools.product((0,1),repeat=nx))); subY=np.array(list(itertools.product((0,1),repeat=ny)))
    def coef(t_x,t_y,ns):
        C=np.zeros((2**nx,2**ny)); done=0
        while done<ns:
            m=20000; y=np.exp(2j*np.pi*rng.random((m,ny)))
            S=(y@e.T)/math.sqrt(deg)
            a=(rho/2)*np.real(t_x*psi(S)); b=rho*np.real(t_y*np.conj(y))
            PA=np.ones((m,1))
            for i in range(nx): PA=np.concatenate([PA[:,:,None],PA[:,:,None]*a[:,i][:,None,None]],2).reshape(m,-1)
            PB=np.ones((m,1))
            for i in range(ny): PB=np.concatenate([PB[:,:,None],PB[:,:,None]*b[:,i][:,None,None]],2).reshape(m,-1)
            C+=PA.T@PB; done+=m
        return C/done
    # p^t = sum e_xv t_x t_v g_x g_v
    kap=.7715
    bestt=None
    for _ in range(50):
        t_x=np.exp(2j*np.pi*rng.random(nx)); t_y=np.exp(2j*np.pi*rng.random(ny))
        M=e*t_x[:,None]*t_y[None,:]
        # approx value: int p^t N^t = sum M_xv rho^2/2 E[Re(t_v ybar_v) Re(t_x psi(S_x))] ~ sum M_xv rho^2/4 Re(M_xv) kap/sqrt(deg)
        val=np.real(np.sum(M*np.real(M)))
        if bestt is None or val>bestt[0]: bestt=(val,t_x,t_y,M)
    _,t_x,t_y,M=bestt
    C=coef(t_x,t_y,ns)
    lens=(subX.sum(1)[:,None]+subY.sum(1)[None,:])
    D=C.copy(); D[0,0]=0
    ix=[int(''.join(map(str,[1 if i==x else 0 for i in range(nx)])),2) for x in range(nx)]
    iy=[int(''.join(map(str,[1 if i==v else 0 for i in range(ny)])),2) for v in range(ny)]
    val=sum(M[x,v]*C[ix[x],iy[v]] for x in range(nx) for v in range(ny))
    sg=1-2*subX; sh=1-2*subY
    sup=np.abs((sg@M)@sh.T).max()
    supp=np.unravel_index(np.abs(D).argmax(),D.shape)
    mean_t=(rho/2)**2*0.5*kap*math.sqrt(deg)*nx/1.0
    print("nx=%2d ny=%2d deg=%2d: delta1=%.3f | int N=%.4f max_{chi!=0}|hat N|=%.4f at |A|=%d,|B|=%d | |int p N|=%.3f (mean over t ~ %.3f) | sup|p|=%.2f (%.2f sqrt(d)|X|) | ratio=%.4f"%(
        nx,ny,deg,d1,C[0,0],np.abs(D).max(),subX[supp[0]].sum(),subY[supp[1]].sum(),abs(val),mean_t,sup,sup/(math.sqrt(deg)*nx),abs(val)/sup))
Cj=4/3*2*math.sqrt(4*math.log(4)+2*math.log(16)); print("c(2,1)=(1/2)^2/(6 C_2)=%.5f, C_2=%.3f"%(.25/(6*Cj),Cj))
for nx,ny,deg in ((3,4,4),(4,6,6),(5,8,8),(6,10,10),(8,12,12),(8,12,6),(9,10,5)):
    prop2(nx,ny,deg)

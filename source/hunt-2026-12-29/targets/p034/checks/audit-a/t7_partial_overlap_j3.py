# (1) second derivation of Lemma 5 when the petals of different x overlap only partially (random pairings of the same set Y):
#     E prod psi(S_x)^{+-} for b=0 must be O(delta1 + d'^{-1/2}) although every point is shared.
# (2) Prop. 2 for j=3, Walsh functions, with nonempty kernels c_x and mixed petals: all Fourier coefficients of N^t.
import numpy as np, itertools, math
rng=np.random.default_rng(77)
def psi(s): return s/np.maximum(1,np.abs(s))
def S_of(P,e,y):
    S=np.zeros(len(y),complex)
    for p,ep in zip(P,e): S+=ep*np.prod(y[:,list(p)],axis=1)
    return S/math.sqrt(len(P))
print("(1) random pairings, j=3")
for d in (2,3,4,8,16,32,64):
    ny=2*d; out=[]
    for tr in range(4):
        Ps=[]
        for x in range(4):
            perm=rng.permutation(ny); Ps.append([tuple(sorted(perm[2*i:2*i+2])) for i in range(d)])
        if tr==0:   # the cyclic (most resonant) system {2i,2i+1} , {2i+1,2i+2}
            Ps[0]=[(2*i,2*i+1) for i in range(d)]; Ps[1]=[tuple(sorted(((2*i+1),(2*i+2)%ny))) for i in range(d)]
            Ps[2]=Ps[0]; Ps[3]=Ps[1]
        eps=[np.exp(2j*np.pi*rng.random(d)) if tr else np.ones(d) for _ in range(4)]
        if tr==0: eps[2]=np.array([(-1)**i for i in range(d)]); eps[3]=eps[2]
        c=np.zeros((4,4),complex)
        for i in range(4):
            for l in range(4):
                dl=dict(zip(Ps[l],eps[l])); c[i,l]=sum(a*np.conj(dl[p]) for p,a in zip(Ps[i],eps[i]) if p in dl)/d
        d1=max(abs(c[i,l]) for i in range(4) for l in range(4) if i!=l)
        v2=[];v3=[];v4=[];v4b=[]
        for rep in range(6):
            y=np.exp(2j*np.pi*rng.random((60000,ny))); Z=[psi(S_of(Ps[i],eps[i],y)) for i in range(4)]
            v2.append((Z[0]*Z[1].conj()).mean()); v3.append((Z[0]*Z[1]*Z[2].conj()).mean())
            v4.append((Z[0]*Z[2]*(Z[1]*Z[3]).conj()).mean()); v4b.append((Z[0]*Z[1]*(Z[2]*Z[3]).conj()).mean())
        out.append((d1,abs(np.mean(v2)),abs(np.mean(v3)),abs(np.mean(v4)),abs(np.mean(v4b))))
    print("d'=%2d  "%d+" | ".join("d1=%.2f: %.4f %.4f %.4f %.4f"%o for o in out)+"   d'^-1/2=%.3f"%(d**-.5))

print("(2) j=3 with kernels")
def run(nx,ny,d,pet,ker,rho=1.0,ns=1000000):
    # every x: kernel c_x of size ker, d petals of size pet (ker+pet=2) inside Y minus c_x
    best=None
    for _ in range(100):
        Ps=[];cx=[]
        for x in range(nx):
            perm=rng.permutation(ny); cx.append(tuple(perm[:ker])); rest=perm[ker:]
            Ps.append([tuple(sorted(rest[pet*i:pet*i+pet])) for i in range(d)])
        eps=[np.exp(2j*np.pi*rng.random(d)) for _ in range(nx)]
        d1=0
        for i in range(nx):
            for l in range(nx):
                if i!=l:
                    dl=dict(zip(Ps[l],eps[l])); d1=max(d1,abs(sum(a*np.conj(dl[p]) for p,a in zip(Ps[i],eps[i]) if p in dl))/d)
        if best is None or d1<best[0]: best=(d1,Ps,cx,eps)
    d1,Ps,cx,eps=best
    edges=[(x,frozenset(cx[x])|frozenset(p),e) for x in range(nx) for p,e in zip(Ps[x],eps[x])]
    assert all(len(s)==2 for _,s,_ in edges)
    bt=None
    for _ in range(200):
        tx=np.exp(2j*np.pi*rng.random(nx)); ty=np.exp(2j*np.pi*rng.random(ny))
        q=sum(np.real(e*tx[x]*np.prod(ty[list(s)]))**2 for x,s,e in edges)
        if bt is None or q>bt[0]: bt=(q,tx,ty)
    _,tx,ty=bt
    subX=np.array(list(itertools.product((0,1),repeat=nx))); subY=np.array(list(itertools.product((0,1),repeat=ny)))
    C=np.zeros((2**nx,2**ny)); done=0
    while done<ns:
        m=20000; y=np.exp(2j*np.pi*rng.random((m,ny)))
        A=np.stack([(rho/2)*np.real(tx[x]*(np.prod(y[:,list(cx[x])],axis=1) if ker else 1)*psi(S_of(Ps[x],eps[x],y))) for x in range(nx)],1)
        B=rho*np.real(ty*np.conj(y))
        PA=np.ones((m,1)); PB=np.ones((m,1))
        for i in range(nx): PA=np.concatenate([PA[:,:,None],PA[:,:,None]*A[:,i][:,None,None]],2).reshape(m,-1)
        for i in range(ny): PB=np.concatenate([PB[:,:,None],PB[:,:,None]*B[:,i][:,None,None]],2).reshape(m,-1)
        C+=PA.T@PB; done+=m
    C/=done
    D=C.copy(); D[0,0]=0
    dX={tuple(r):i for i,r in enumerate(subX.tolist())}; dY={tuple(r):i for i,r in enumerate(subY.tolist())}
    val=0
    for x,s,e in edges:
        val+=e*tx[x]*np.prod(ty[list(s)])*C[dX[tuple(int(i==x) for i in range(nx))],dY[tuple(int(i in s) for i in range(ny))]]
    sg=1-2*subX; sh=1-2*subY
    T=np.zeros((nx,2**ny),complex)
    for x,s,e in edges: T[x]+=e*tx[x]*np.prod(ty[list(s)])*np.prod(sh[:,list(s)],axis=1)
    sup=np.abs(sg@T).max()
    k=np.unravel_index(np.abs(D).argmax(),D.shape)
    print("nx=%d ny=%2d d'=%d petal=%d kernel=%d delta1=%.2f int N=%.4f max|hat N|=%.4f at |A|=%d |B|=%d ; |int pN|=%.3f sup|p|=%.2f (%.2f sqrt(d')|X|) ratio=%.4f ; lower bound (rho/2)^3 sqrt(d')|X|/4=%.3f"%(
        nx,ny,d,pet,ker,d1,C[0,0],np.abs(D).max(),subX[k[0]].sum(),subY[k[1]].sum(),abs(val),sup,sup/(math.sqrt(d)*nx),abs(val)/sup,(rho/2)**3*math.sqrt(d)*nx/4))
print("c(3,1)=%.5f"%((.5)**3/(6*4/3*2**1.5*math.sqrt(6*math.log(4)+2*math.log(16)))))
for a in ((3,6,3,2,0),(4,8,4,2,0),(5,10,5,2,0),(6,12,6,2,0),(4,6,5,1,1),(5,9,8,1,1),(6,12,11,1,1)): run(*a)

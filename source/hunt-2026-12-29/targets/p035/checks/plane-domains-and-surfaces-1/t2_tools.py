"""Tests of Lemma 1, Lemma 2, the operator E of 3.4, (4.1)-(4.3) on a slit plane, and theta_m of Section 6 (NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES (audited version)).
No proof, only a test of the formulas and of the claimed identities and inequalities."""
import numpy as np
rng=np.random.default_rng(7)
pos=lambda t: np.maximum(t,0)

# ---------- Lemma 1 : operator matrix E (rows: points x of M, columns: points of N), for a distance matrix
def greedy(D,r,order=None):
    n=len(D); sel=[]
    for i in (range(n) if order is None else order):
        if all(D[i,j]>=r for j in sel): sel.append(i)
    return sel
def lemma1(DNN,DMN):
    """DNN distances inside N, DMN distances M x N; returns matrix E, and checks"""
    m,n=DMN.shape; rho=DMN.min(1); E=np.zeros((m,n)); on=rho<1e-13
    E[on,DMN[on].argmin(1)]=1
    off=~on
    if off.any():
        J=range(int(np.floor(np.log2(rho[off].min())))-3,int(np.ceil(np.log2(rho[off].max())))+3); s=np.zeros(m); cnt=np.zeros(m,int)
        th=lambda t: np.where((t>=1)&(t<=2),1,np.where((t>.5)&(t<1),2*t-1,np.where((t>2)&(t<4),(4-t)/2,0)))
        for j in J:
            Nj=greedy(DNN,2.0**j); t=th(2.0**-j*rho)
            if not (t[off]>0).any(): continue
            u=t[:,None]*np.minimum(1,pos(6-2.0**-j*DMN[:,Nj])); u[on]=0
            E[:,Nj]+=u; s+=u.sum(1); cnt+=(u>0).sum(1)
            I,K=np.nonzero(u>0); assert (DMN[I,np.array(Nj)[K]]<12*rho[I]+1e-12).all()
        assert (s[off]>=1-1e-12).all(); E[off]/=s[off,None]
        return E,cnt.max()
    return E,1
def lip(F,D):
    I,J=np.triu_indices(len(F),1); k=D[I,J]>1e-9; return (np.abs(F[I]-F[J])[k]/D[I,J][k]).max()
def dist(P,Q): return np.hypot(P[:,None,0]-Q[None,:,0],P[:,None,1]-Q[None,:,1])
def cloud(n,scales=(1,.3,.1,.03,.01)):
    c=rng.uniform(-1,1,(5,2)); k=rng.integers(5,size=n); sc=np.array(scales)[rng.integers(len(scales),size=n)]
    return c[k]+sc[:,None]*rng.normal(size=(n,2))
def randlip(D,k=6):
    """random 1-Lipschitz functions on the first index set of a distance matrix"""
    c=rng.integers(D.shape[0],size=k); return np.min(D[:,c]+rng.uniform(-1,1,k),axis=1)*rng.choice([-1,1])

def test1():
    worst=0; cn=0
    for t in range(12):
        N=cloud(60); M=np.r_[N,cloud(250,(2,.5,.1,.01))]; E,c=lemma1(dist(N,N),dist(M,N)); cn=max(cn,c); DM=dist(M,M); DN=dist(N,N)
        assert np.allclose(E[:60],np.eye(60))
        assert np.allclose(E.sum(1),1) and (E>=0).all()
        for _ in range(20):
            f=randlip(DN); L=lip(f,DN); worst=max(worst,lip(E@f,DM)/L)
    print('Lemma 1: s>=1, terms<12 rho, E|_N=id, convex combinations ok; max number of terms',cn,'; Lip(Ef)/Lip(f) <=',round(worst,3))

# ---------- Lemma 2
def test2():
    Amax=Bmax=0; cnt=0; s0=9; c3=0; err=0
    for t in range(6):
        N=cloud(220,(1,.3,.1,.03)); G=cloud(12); rho=dist(N,G).min(1); rho[rng.integers(220,size=5)]*=1.0
        N=np.r_[N,G]; rho=np.r_[rho,np.zeros(len(G))]; DN=dist(N,N); p=np.nonzero(rho>0)[0]
        sel=[]
        for i in rng.permutation(p):
            if all(DN[i,j]>=(rho[i]+rho[j])/20 for j in sel): sel.append(i)
        sel=np.array(sel); ra=rho[sel]; R=DN[:,sel]/ra
        psi=np.minimum(1,pos(2-8*R)); chi=np.minimum(1,pos(2-4*R)); S=psi.sum(1); s0=min(s0,S[p].min()); cnt=max(cnt,(R<.5).sum(1).max())
        phi=np.where(rho[:,None]>0,psi/np.where(rho>0,S,1)[:,None],0)
        for k in range(len(sel)):
            f=phi[p,k]; a=f>0; D=DN[np.ix_(p[a],p)]; q=D>1e-12; c3=max(c3,(np.abs(f[a][:,None]-f[None,:])[q]/D[q]).max()*ra[k])
        # h in H_rho
        for _ in range(3):
            h=randlip(DN); h=np.clip(h,-rho,rho); nh=max(lip(h,DN),(np.abs(h)[p]/rho[p]).max()); out=np.zeros(len(N)); na=0
            for k,i in enumerate(sel):
                Na=np.nonzero(R[:,k]<.5)[0]; al=rng.uniform(0,2*np.pi); za=N[i]+ra[k]*np.array([np.cos(al),np.sin(al)])
                X=np.r_[N[Na],za[None]]; g=np.r_[phi[Na,k]*h[Na],0]
                T=np.r_[X,N[i]+ra[k]*rng.uniform(-2,2,(40,2))]; E,_=lemma1(dist(X,X),dist(T,X)); u=E@g
                na=max(na,lip(u,dist(T,T))); out[Na]+=chi[Na,k]*u[:len(Na)]
            err=max(err,np.abs(out-h).max()); Amax=max(Amax,na/nh)
            # B on random u_a with |u_a(x)|<=|x| , Lip<=1
            w=np.zeros(len(N))
            for k,i in enumerate(sel):
                al=rng.uniform(0,2*np.pi); za=N[i]+ra[k]*np.array([np.cos(al),np.sin(al)]); r=np.hypot(*(N-za).T); w+=chi[:,k]*np.minimum(r,np.abs(r-ra[k]*rng.uniform(0,1)))*0+chi[:,k]*r*rng.choice([-1,1])
            Bmax=max(Bmax,lip(w,DN),(np.abs(w)[p]/rho[p]).max()); assert np.abs(w[rho==0]).max()==0
    print(f'Lemma 2: min sum psi={s0:.3f} (>=1), max number with |x-x_a|<rho_a/2: {cnt} (<=1089), constant in (3): {c3:.1f}, |BAh-h|<={err:.1e}, ||A||~{Amax:.2f}, ||B||~{Bmax:.2f}')

# ---------- 3.4 : E on a net of a thin flat cylinder x torus-like surface
def cyl(P,Q,eps):
    d2=np.abs(P[:,None,1]-Q[None,:,1])%eps; return np.hypot(P[:,None,0]-Q[None,:,0],np.minimum(d2,eps-d2))
def test3():
    for eps in (.3,1.5,4.,9.):
        S=np.stack([rng.uniform(-12,12,1500),rng.uniform(0,eps,1500)],1); D=cyl(S,S,eps); net=greedy(D,1.0); DN=D[:,net]
        # maximality in the sample
        assert DN.min(1).max()<1
        S2=np.stack([rng.uniform(-10,10,900),rng.uniform(0,eps,900)],1); S2=np.r_[S[net],S2]; D2=cyl(S2,S2,eps); DN=cyl(S2,S[net],eps); n=len(net)
        ps=np.minimum(1,pos(2-DN)); ph=ps/ps.sum(1,keepdims=True); assert ps.sum(1).min()>0
        b=pos(1-2*DN); E=ph+b-b@ph[:n]; assert np.allclose(E[:n],np.eye(n)); P=((DN<3).sum(1)).max(); w=0; ok=np.abs(S2[:,0])<9
        for _ in range(30):
            g=randlip(D[np.ix_(net,net)]); w=max(w,lip((E@g)[ok],D2[np.ix_(ok,ok)])/lip(g,D[np.ix_(net,net)]))
        print(f'3.4: cylinder eps={eps}: P={P} (<=169), E|_N=id, sup-norm of E {np.abs(E).sum(1)[ok].max():.2f} (<=3), Lip(Eg)/Lip(g)<={w:.2f}')

# ---------- Section 4 on the plane without the slit I=[-1,1]x{0}
def side(P): return np.where(P[:,1]>0,1,np.where(P[:,1]<0,-1,0))
def dslit(P,sp,Q,sq):
    """inner distance; sp, sq in {1,-1} give the side for points on the slit (0: no side, end points or points outside)"""
    d=dist(P,Q); L=np.array([[-1.,0.],[1.,0.]]); dP=dist(P,L); dQ=dist(Q,L); around=(dP[:,None,:]+dQ[None,:,:]).min(2)
    y1,y2=P[:,None,1],Q[None,:,1]; x1,x2=P[:,None,0],Q[None,:,0]
    s1=np.where(P[:,1]!=0,np.sign(P[:,1]),sp)[:,None]; s2=np.where(Q[:,1]!=0,np.sign(Q[:,1]),sq)[None,:]
    den=np.where(y1!=y2,y1-y2,1); xc=np.where(y1!=y2,x1+(x2-x1)*y1/den,x1)      # crossing point with the axis
    cross=(s1*s2<0)&(np.abs(xc)<1)&((y1!=y2)|(np.abs(x1-x2)>=0))
    both=(y1==0)&(y2==0)&(s1*s2<0); cross|=both
    return np.where(cross,around,d)
def test4():
    ng=81; t=-np.cos(np.linspace(0,np.pi,ng)); B=np.r_[np.stack([t,0*t],1),np.stack([t[1:-1],0*t[1:-1]],1)]; sB=np.r_[np.ones(ng),-np.ones(ng-2)]; sB[0]=sB[ng-1]=0
    DB=dslit(B,sB,B,sB); assert np.allclose(DB,DB.T); k=len(B)
    X=np.r_[rng.uniform([-1.5,-.8],[1.5,.8],(1500,2)),np.stack([rng.uniform(-1.1,1.1,1500),rng.choice([-1,1],1500)*10**rng.uniform(-3,-.3,1500)],1)]
    delta=np.hypot(X[:,0]-np.clip(X[:,0],-1,1),X[:,1]); near=np.stack([np.clip(X[:,0],-1,1),0*X[:,0]],1)
    # (4.1): distance to the inner boundary (nearest boundary point with the side of x)
    sn=np.where(np.abs(near[:,0])<1,side(X),0); d1=np.array([dslit(X[i:i+1],side(X)[i:i+1],near[i:i+1],sn[i:i+1])[0,0] for i in range(len(X))]); assert np.allclose(d1,delta)
    DXB=dslit(X,side(X),B,sB); assert (DXB.min(1)>=delta-1e-12).all()
    # Whitney points
    D=dist(X,X); sel=[]
    for i in rng.permutation(len(X)):
        if all(D[i,j]>=(delta[i]+delta[j])/20 for j in sel): sel.append(i)
    sel=np.array(sel); T=X[rng.permutation(len(X))[:700]]; dT=np.hypot(T[:,0]-np.clip(T[:,0],-1,1),T[:,1]); R=dist(T,X[sel])/delta[sel]
    psi=np.minimum(1,pos(2-8*R)); s=psi.sum(1); ok=s>=1; phi=psi/np.where(s>0,s,1)[:,None]
    xi=near[sel]; sx=sn[sel]; DT=dslit(T,side(T),T,side(T)); DTB=dslit(T,side(T),B,sB); w=0; wh=0; wi=0; we=0
    DxB=dslit(xi,sx,B,sB)
    for _ in range(40):
        c=rng.integers(k,size=5); v=rng.uniform(-1,1,5); gB=np.min(DB[:,c]+v,axis=1); gx=np.min(DxB[:,c]+v,axis=1)       # a 1-Lipschitz function on the inner boundary
        Eg=phi@gx; w=max(w,lip(Eg[ok],DT[np.ix_(ok,ok)])); q=DTB[ok]>1e-9; w=max(w,(np.abs(Eg[ok][:,None]-gB[None,:])[q]/DTB[ok][q]).max())
        # (4.3): f 1-Lipschitz for the inner metric, h=f-E(f|boundary) is Lipschitz for the Euclidean metric and |h|<=C delta
        C=rng.integers(len(T),size=4); vv=rng.uniform(-.3,.3,4); f=np.min(DT[:,C]+vv,axis=1); DC=dslit(xi,sx,T[C],side(T[C])); h=f-phi@np.min(DC+vv,axis=1)
        wh=max(wh,lip(h[ok],dist(T[ok],T[ok]))); wi=max(wi,lip(h[ok],DT[np.ix_(ok,ok)])); we=max(we,lip(f[ok],dist(T[ok],T[ok])))
    print(f'Section 4, slit plane: (4.1) ok; {ok.sum()} test points; Lip(Eg)/Lip(g)<={w:.2f}; h=f-E(f|bd): Lip for d_Omega {wi:.2f}, Euclidean {wh:.2f} (f itself: Euclidean {we:.1f})')

# ---------- Section 6: theta_m
def test5():
    w=0
    for t in range(40):
        K=rng.uniform(-3,3,(rng.integers(1,8),2)); de=lambda X: dist(X,K).min(1)       # Omega = plane minus finitely many points
        c=de(np.zeros((1,2)))[0]; m=int(np.ceil(1+c))+rng.integers(0,30); X=np.r_[rng.uniform(-2.2*m,2.2*m,(4000,2)),K[rng.integers(len(K),size=4000)]+rng.normal(size=(4000,2))*3/m]
        q=rng.uniform(-3,3,(4,2)); v=rng.uniform(-1,1,4)
        def F(X):
            d=de(X); h=np.clip(np.min(dist(X,q)+v,axis=1),-d,d); return h*np.minimum(1,pos(m*d-1))*np.minimum(1,pos(2-np.hypot(*X.T)/m))
        e=1e-6; g=np.hypot((F(X+[e,0])-F(X-[e,0]))/(2*e),(F(X+[0,e])-F(X-[0,e]))/(2*e)); w=max(w,g.max())
    print(f'Section 6: |grad(theta_m h)| <= {w:.2f} (<=6) for ||h||<=1')
test1(); test2(); test3(); test4(); test5()

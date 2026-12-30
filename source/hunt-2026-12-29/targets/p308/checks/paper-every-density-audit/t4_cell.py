import numpy as np
from prof import shape, nb, Prof
rng=np.random.default_rng(11)
L,K=9,3; E=0.4; q=5; nu=0.35
# two-valued profile with both values in (E-4,E+4)
while True:
    th=rng.uniform(0.3,2.8); a=E-4*np.cos(th); R=a-4*np.sin(th)*np.tan(q*th/2)
    if abs(R-E)<3.5 and abs(a-E)>0.5: break
p=Prof([np.cos(th*(j-q/2)) for j in range(q)],E); kap=0.13
Q=shape(L,K,(K,)*4); 
psi=lambda x:p.psi(x,nu,kap)/p.psi((0,0),nu,kap)
v0=lambda x:p.v(x,nu,kap)
eps=np.exp(-nu*L); sigma=eps**2; s0=eps**1.5; r0=v0((0,0))
print('L',L,'eps',eps,'v0(root)',r0,'values',a,R)
def shp(ks): return shape(L,K,ks)
def run(ks,s,seed,ext_strength=1.0):
    g=np.random.default_rng(seed)
    U=shp(ks); S=set(U); bd=[x for x in U if any(y not in S for y in nb(x))]; bs=set(bd)
    Us=[x for x in U if x!=(0,0)]; Uo=[x for x in U if x not in bs]; Uos=[x for x in Uo if x!=(0,0)]
    # exterior: box of radius L+3 plus random extra edges and extra random ports outside Q
    B=[(i,j) for i in range(-L-3,L+4) for j in range(-L-3,L+4)]; Qs=set(Q)
    idx={x:i for i,x in enumerate(B)}; n=len(B); A=np.zeros((n,n))
    for x in B:
        for y in nb(x):
            if y in idx: A[idx[x],idx[y]]=1
    out=[x for x in B if x not in Qs]
    for _ in range(40):
        x,y=out[g.integers(len(out))],out[g.integers(len(out))]
        if x!=y and not (x in S or y in S): A[idx[x],idx[y]]=A[idx[y],idx[x]]=1
    v=np.zeros(n)
    rx=lambda x: 0.02*np.exp(-2*nu*(L-max(abs(x[0]),abs(x[1]))))
    Nb=[(1,0),(-1,0),(0,1),(0,-1)]
    eta={x:g.uniform(-1,1)*rx(x) for x in B}
    psiN={x:psi(x) for x in Nb}
    for x in B:
        if x in Qs:
            v[idx[x]]=v0(x)+eta[x]+(s/((1+s)*psiN[x]) if x in Nb else 0)
        else: v[idx[x]]=g.normal()*2
    rs=E+(1+s)*(r0-E); v[idx[(0,0)]]=rs
    ports=[out[i] for i in g.choice(len(out),6,replace=False)]; st=np.exp(g.normal(size=6))*ext_strength
    D=(A+np.diag(v)-E*np.eye(n)).astype(complex)
    for x,t in zip(ports,st): D[idx[x],idx[x]]-=1j*t
    D[idx[(0,0)],idx[(0,0)]]-=1j*sigma
    iU=[idx[x] for x in U]; iE=[idx[x] for x in B if x not in S]; ib=[idx[x] for x in bd]
    G=np.linalg.inv(D); ej=np.zeros(n); ej[idx[ports[0]]]=np.sqrt(st[0]); Psi=G@ej; e0=np.zeros(n); e0[idx[(0,0)]]=1; u=np.sqrt(sigma)*G@e0
    T=D[np.ix_(iE,iE)]; M=A[np.ix_(ib,iE)]; T1=T-1j*M.T@M; Ti=np.linalg.inv(T); T1i=np.linalg.inv(T1)
    Th=M@Ti@M.T; KK=M@T1i@M.T; ups=ej[iE]; r=M@T1i@ups
    I=np.eye(len(ib)); chk={}
    chk['(1-iTh)K=Th']=np.abs((I-1j*Th)@KK-Th).max()/(1+np.abs(Th).max()); chk['MTY=(1-iTh)r']=np.abs(M@Ti@ups-(I-1j*Th)@r).max()
    chk['|K|<=1']=np.linalg.norm(KK,2); chk['|(1-iTh)^-1|']=np.linalg.norm(np.linalg.inv(I-1j*Th),2)
    # Schur complement
    m=len(U); pos={x:i for i,x in enumerate(U)}; b=[pos[x] for x in bd]; z0=pos[(0,0)]
    DU=D[np.ix_(iU,iU)].copy(); Dt=DU.copy(); Dt[np.ix_(b,b)]-=Th
    rhs=np.zeros(m,complex); rhs[b]=-(I-1j*Th)@r
    chk['cell eq Psi']=np.abs(Dt@Psi[iU]-rhs).max()/(1+np.abs(Psi).max()); e=np.zeros(m); e[z0]=np.sqrt(sigma); chk['cell eq u']=np.abs(Dt@u[iU]-e).max()/(1+np.abs(u).max()+np.abs(Th).max()*np.abs(u[ib]).max())
    t=np.sqrt(sigma)*Psi[idx[(0,0)]]; Sja=2j*ej@u
    chk['t=S/2i']=abs(t-Sja/2j)
    X=-1/(sigma*G[idx[(0,0)],idx[(0,0)]])-1j
    bdp=[pos[x] for x in U if x in bs or any(y in bs for y in nb(x))]
    C=5+max(abs(v[i]-E) for i in ib)
    chk['Lemma6a ratio']=abs(t)/(C*np.linalg.norm(r)*np.linalg.norm(u[iU][bdp])); chk['Lemma6b ratio']=np.linalg.norm(r)/(C*np.linalg.norm(Psi[iU][bdp]))
    # Section 5.3
    us=[pos[x] for x in Us]; uos=[Us.index(x) for x in Uos]; ub=[Us.index(x) for x in bd]
    Hv=Dt[np.ix_(us,us)]; Gv=np.linalg.inv(Hv); pv=np.array([1.0 if x in Nb else 0 for x in Us])
    H0=Hv[np.ix_(uos,uos)].real; H0i=np.linalg.inv(H0); Bm=A[np.ix_(ib,[idx[x] for x in Uos])]
    psv=-H0i@pv[uos]; bv=Bm@psv; Gb=Gv[np.ix_(ub,ub)]
    chk['5.7a']=np.abs(Gv[np.ix_(uos,ub)]+H0i@Bm.T@Gb).max(); chk['5.7b']=np.abs(Gv[np.ix_(uos,uos)]-(H0i+H0i@Bm.T@Gb@Bm@H0i)).max()
    chk['5.9a']=np.abs(-(Gv@pv)[uos]-(psv+H0i@Bm.T@Gb@bv)).max(); chk['5.9b']=np.abs(-(Gv@pv)[ub]+Gb@bv).max(); chk['5.9c']=abs(pv@Gv@pv-(pv[uos]@H0i@pv[uos]+bv@Gb@bv))
    rr=np.zeros(len(Us),complex); rr[ub]=r; Thf=np.zeros((len(Us),)*2,complex); Thf[np.ix_(ub,ub)]=Th
    zv=-Gv@(rr-1j*Thf@rr); Xf=(E+pv@Gv@pv-rs)/sigma; g=-1/(X+1j)
    chk['X']=abs(X-Xf)/(1+abs(X)); chk['t formula']=abs(t+g*(pv@zv)/eps)/(1e-300+abs(t))
    Av=(Hv+Thf); chk['zv alt']=np.abs(zv-(-1j*rr-Gv@(rr-1j*Av@rr))).max(); chk['p z=b z']=abs(pv@zv-bv@zv[ub])
    psa=np.array([psi(x) for x in Uos])
    info=dict(psi_dev=np.linalg.norm(psv-psa)/eps,bv=np.linalg.norm(bv)/eps,root=abs(E+pv[uos]@H0i@pv[uos]-rs)/eps**2,H0inv=np.linalg.norm(H0i,2),absX=abs(X),Gb=np.linalg.norm(Gb,2),t=abs(t),r=np.linalg.norm(r),Th=np.linalg.norm(Th,2))
    # derivative of xi0 in s
    xi0=E+pv@Gv@pv
    return chk,info,xi0,rs,t
for seed in range(3):
    c,i,_,_,_=run((K,K+1,K,K+1),0.3*s0,seed)
    print({k:float('%.2e'%v) for k,v in c.items()}); print('   ',{k:float('%.3g'%v) for k,v in i.items()})
h=1e-3*s0
for seed in range(3):
    d=(run((K,K+1,K,K),h,seed)[2]-run((K,K+1,K,K),-h,seed)[2])/(2*h)
    print('d xi0/ds',d,' vs r0-E',r0-E, ' eps^(1/2)=',eps**0.5)

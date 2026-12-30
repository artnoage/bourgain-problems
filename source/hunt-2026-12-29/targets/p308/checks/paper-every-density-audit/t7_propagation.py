# Closed corner: amplitude |t|/|r| before and after the cut; and |t|/|r| for "extreme" exteriors with open corners.  Evidence only.
import numpy as np
from prof import shape, nb, Prof
rng=np.random.default_rng(21)
L,K=12,4; E=0.4; q=5; nu=0.3
while True:
    th=rng.uniform(0.3,2.8); a=E-4*np.cos(th); R=a-4*np.sin(th)*np.tan(q*th/2)
    if abs(R-E)<3.5 and abs(a-E)>0.5: break
p=Prof([np.cos(th*(j-q/2)) for j in range(q)],E)
# choose kappa with a moderate inverse
best=None
Q=shape(L,K,(K,)*4); Q2=shape(L,K,(K+1,K,K,K))
eps=np.exp(-nu*L); sigma=eps**2
def parts(U):
    S=set(U); bd=[x for x in U if any(y not in S for y in nb(x))]; bs=set(bd)
    return S,bd,[x for x in U if x not in bs and x!=(0,0)]
def adjm(X,Y): 
    iy={y:i for i,y in enumerate(Y)}; M=np.zeros((len(X),len(Y)))
    for i,x in enumerate(X):
        for y in nb(x):
            if y in iy: M[i,iy[y]]=1
    return M
S,bd,Uos=parts(Q); S2,bd2,Uos2=parts(Q2)
def invn(kap,Uo): 
    H=adjm(Uo,Uo)+np.diag([p.v(x,nu,kap)-E for x in Uo]); return np.linalg.norm(np.linalg.inv(H),2)
ks=np.linspace(-0.5,0.5,61); vals=[max(invn(k,Uos),invn(k,Uos2)) for k in ks]; kap=ks[int(np.argmin(vals))]
print('L',L,'K',K,'eps',eps,'kappa',kap,'norm of inverse',min(vals))
rx=lambda x: 0.05*np.exp(-2*nu*(L-max(abs(x[0]),abs(x[1]))))
v0={x:p.v(x,nu,kap) for x in Q}; r0=v0[(0,0)]
def sample(): return {x:v0[x]+rng.uniform(-1,1)*rx(x) if x!=(0,0) else r0 for x in Q}
def amp(U,bd,Th,rho,v):
    m=len(U); pos={x:i for i,x in enumerate(U)}; D=(adjm(U,U)+np.diag([v[x]-E for x in U])).astype(complex); z=pos[(0,0)]; D[z,z]-=1j*sigma
    b=[pos[x] for x in bd]; D[np.ix_(b,b)]-=Th; rh=np.zeros(m,complex); rh[b]=-rho
    return np.sqrt(sigma)*np.linalg.solve(D,rh)[z]
fr=[(L-i,L-K+i) for i in range(K+1)]; nbd=len(bd); ib={x:i for i,x in enumerate(bd)}; ib2={x:i for i,x in enumerate(bd2)}
def cut(Th,rho,v):
    f=[ib[x] for x in fr]; W=np.diag([v[x]-E for x in fr])-Th[np.ix_(f,f)]
    C=adjm(bd2,fr).astype(complex); n=len(bd2); T2=np.zeros((n,n),complex); r2=np.zeros(n,complex)
    common=[x for x in bd2 if x in ib]
    for x in common:
        C[ib2[x]]-=Th[ib[x],f]; r2[ib2[x]]=rho[ib[x]]
        for y in common: T2[ib2[x],ib2[y]]=Th[ib[x],ib[y]]
    Wi=np.linalg.inv(W); return T2+C@Wi@C.T, r2-C@Wi@rho[f]
def report(name,Th,r,do_cut=True):
    I=np.eye(nbd); rho=(I-1j*Th)@r; A1=[];A2=[]
    for _ in range(60):
        v=sample(); t=amp(Q,bd,Th,rho,v); A1.append(abs(t)/np.linalg.norm(r))
        if do_cut:
            T2,rho2=cut(Th,rho,v); r2=np.linalg.solve(np.eye(len(bd2))-1j*T2,rho2); t2=amp(Q2,bd2,T2,rho2,v)
            A2.append(abs(t)/np.linalg.norm(r2))
    f=lambda A:'min %.1e median %.1e max %.1e'%(min(A),np.median(A),max(A)) if A else '-'
    print(name,'| before cut:',f(A1),'| after cut:',f(A2))
# closed corner example
z1,z2=(L,L-K-1),(L-K-1,L); cols=[]
for i in range(K): e=np.zeros(nbd); e[ib[fr[i]]]=e[ib[fr[i+1]]]=1; cols.append(e)
for z in (z1,z2): e=np.zeros(nbd); e[ib[z]]=1; cols.append(e)
Qo,_=np.linalg.qr(np.array(cols).T); alt=np.zeros(nbd,complex)
for i,x in enumerate(fr): alt[ib[x]]=(-1)**i
for R in (1e2,1e4,1e5): report('closed corner, R=%.0e, r=alternating'%R,(R*Qo@Qo.T).astype(complex),alt)
# other extreme exteriors
for t in range(6):
    d=rng.integers(1,nbd); Qr,_=np.linalg.qr(rng.normal(size=(nbd,d))); Th=(10.0**rng.uniform(2,6)*Qr@np.diag(rng.choice([-1,1],d))@Qr.T).astype(complex)
    B=rng.normal(size=(nbd,nbd))*10.0**rng.uniform(-3,0); Th=Th+B+B.T+1j*B@B.T
    r=rng.normal(size=nbd)+1j*rng.normal(size=nbd); report('random extreme exterior',Th,r,False)
for t in range(3):
    Th=(10.0**rng.uniform(2,6)*np.diag((rng.random(nbd)<0.5).astype(float))).astype(complex); r=np.zeros(nbd,complex); r[rng.integers(nbd)]=1
    report('Dirichlet at random boundary sites, r=one site',Th,r,False)

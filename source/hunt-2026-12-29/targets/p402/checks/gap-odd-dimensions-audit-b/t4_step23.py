from mob import *
from scipy.linalg import expm
def ball(d,r=1.0):
    v=rng.normal(size=d); return r*rng.uniform()**(1/d)*v/np.linalg.norm(v)
st={}
def up(k,v): st[k]=max(st.get(k,-1e9),float(v))
def lo(k,v): st[k]=min(st.get(k,1e9),float(v))
def pert(A,eps):
    n=A.shape[0]; X=rng.normal(size=(n,n)); S=X-X.T; S*=eps/np.linalg.norm(S,2); return expm(S)@A
for d in (5,7):
  p=(d-1)//2; c1=0.3
  for it in range(20000):
    # (4.10)
    A=orth(rng.normal(size=(d+2,p+2))); B=orth(rng.normal(size=(d+2,p+3 if it%2 else p+2)))
    if it%3==0: B=orth(np.column_stack([pert(A,10**rng.uniform(-3,0)), rng.normal(size=(d+2,B.shape[1]-A.shape[1]))])) if B.shape[1]>A.shape[1] else pert(A,10**rng.uniform(-3,0))
    PB=np.eye(d+2)-B@B.T; U,s,Vt=np.linalg.svd(PB@A); s0=s[0]; f=A@Vt[0]; S1=A@perp(Vt[0].reshape(-1,1))
    w=A@rng.normal(size=p+2)
    if it%2: w=S1@rng.normal(size=p+1)+10**rng.uniform(-4,0)*rng.normal(size=d+2)
    up(f'd={d} (4.10): dist(w,S)*s0/(2(dA+dB))',distv(w,S1)*s0/(2*(distv(w,A)+distv(w,B))))
    # normal type, exact: Sigma_0=F(y,N^perp)+Rv(x), L0=F(y,N)+Rv(x)
    y=ball(d)
    while True:
        x=ball(d)
        if np.linalg.norm(x-y)>c1: break
    N=randO(d)[:,:p]; Np=perp(N)
    if it%4==1: x=y+np.linalg.norm(x-y)*(N@np.eye(p)[:,0])       # x-y in N
    if it%4==2: x=y+np.linalg.norm(x-y)*(Np@np.eye(p+1)[:,0])     # x-y in N^perp
    Sig=orth(np.column_stack([F(y,Np),vv(x)])); L0=orth(np.column_stack([F(y,N),vv(x)]))
    if Sig.shape[1]!=p+3: print('dimension of Sigma drops')
    PS=np.eye(d+2)-Sig@Sig.T
    sv=np.linalg.svd(PS@L0,compute_uv=False)
    lo(f'd={d} normal type: |P_(Sigma0^perp) P_L0| (c6 of the text)',sv[0])
    DN=np.array([D(y,N[:,j]) for j in range(p)]).T
    lo(f'd={d} normal type: min_u dist(D_y u,Sigma0)',np.linalg.svd(PS@DN,compute_uv=False)[-1])
    # second derivation (C): Sigma0 and L0 meet exactly in span(v(y),v(x)), uniformly transversal: the p-th singular value
    lo(f'd={d} normal type: p-th singular value of P_(Sigma0^perp) on L0',sv[p-1]); up(f'd={d} normal type: (p+1)-st singular value (should be 0)',sv[p])
  # one full step of the backward induction, with a contracting generator
  for it in range(6000):
    r=10**rng.uniform(-3,-1.5); 
    g=Mob(ball(d),ball(d),r*rng.uniform(0.5,2),randO(d,rng.choice([-1,1])))
    while True:
        y=ball(d)
        if np.linalg.norm(y-g.p)>c1: break
    while True:
        x1=ball(d)
        if np.linalg.norm(x1-g.q)>c1: break
    y1=g.inv()(y); x=g(x1)
    if np.linalg.norm(x-y)<c1/2 or np.linalg.norm(x1-y1)<c1/2: continue
    N=randO(d)[:,:p]; N1=orth(Rv(y1-g.q)@g.O.T@N)     # N_{i+1} from N_i by (4.4)
    # check of the relation N_{i+1}=O_e^{-1} R_{p_e-y_i} N_i
    up(f'd={d} (4.4) two forms of N_(i+1)',dist_sub(N1,orth(g.O.T@Rv(g.p-y)@N)))
    eta=10**rng.uniform(-5,-2); U=pert(N1,eta)
    L1=Fplus(y1,U,x1); E=g.lift(); L0=orth(E@L1)
    up(f'd={d} transport: |d(dir(L0,y_i),N_i)-d(U,N_(i+1))|/eta',abs(dist_sub(dirL(L0,y)[0],N)-dist_sub(U,N1))/eta)
    nu=10**rng.uniform(-9,-5); K1=pert(L1,nu); eK=orth(E@K1)
    up(f'd={d} d(~e L,~e K1)*r^2/d(L,K1)',dist_sub(L0,eK)*r*r/nu)
    Sig=orth(np.column_stack([F(y,perp(N)),vv(x)])); PS=np.eye(d+2)-Sig@Sig.T
    if dist_sub(L0,eK)<0.02: lo(f'd={d} induction step: |P_(Sigma0^perp)P_(~e K1)|',np.linalg.norm(PS@eK,2))
for k in st: print(f"{k:75s} {st[k]:.4g}")

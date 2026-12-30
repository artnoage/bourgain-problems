from mob import *
from scipy.linalg import expm
from scipy.optimize import least_squares
def ball(d,r=1.0):
    v=rng.normal(size=d); return r*rng.uniform()**(1/d)*v/np.linalg.norm(v)
def far(d,c,*pts):
    while True:
        x=ball(d)
        if all(np.linalg.norm(x-q)>=c for q in pts): return x
st={}
def up(k,v): st[k]=max(st.get(k,-1e9),float(v))
def pert(A,eps):
    n=A.shape[0]; X=rng.normal(size=(n,n)); S=X-X.T; S*=eps/np.linalg.norm(S,2); return expm(S)@A
def prod(W):
    g=W[0]
    for h in W[1:]: g=mul(g,h)
    return g
def Bmat(d):
    G=np.zeros((d+2,d+2)); G[:d,:d]=-2*np.eye(d); G[d,d+1]=1; G[d+1,d]=1; return G
for d in (5,7):
  p=(d-1)//2; o=np.zeros(d+2); o[d]=1; G=Bmat(d)
  for it in range(1500):
    # ---- I. gamma~ F(q_gamma,U) = R o + D_{p_gamma} O_gamma U   (plane at infinity)
    g=Mob(ball(d),ball(d),10**rng.uniform(-2,0),randO(d,rng.choice([-1,1]))); U=randO(d)[:,:p]
    A=orth(g.lift()@F(g.q,U)); B=orth(np.column_stack([o,np.array([D(g.p,(g.O@U)[:,j]) for j in range(p)]).T]))
    up(f'd={d} I: g~F(q_g,U)=Ro+D_p O_g U',dist_sub(A,B))
    # words: points of the p-sphere L_i are mapped by l_i into the affine plane l_i(x_i)+N^
    r=10**rng.uniform(-2,-1); W=[]
    while len(W)<4:
        h=Mob(ball(d),ball(d),r*rng.uniform(.5,2),randO(d,rng.choice([-1,1])))
        if not W or np.linalg.norm(h.p-W[-1].q)>0.5: W.append(h)
    Nh=randO(d)[:,:p]; m=prod(W); x=far(d,0.3,m.q)
    for i in range(1,5):
        l=prod(W[:i]); xi=x
        for h in reversed(W[i:]): xi=h(xi)
        y=l.q; N=l.O.T@Nh; z=J(xi-y)+N@rng.normal(size=p); xx=y+J(z)     # another point of the sphere of L_i
        dlt=l(xx)-l(xi); up(f'd={d} I: l_i(sphere of L_i) is parallel to N^ (relative)',np.linalg.norm(dlt-Nh@(Nh.T@dlt))/np.linalg.norm(dlt))
  # ---- III. all x with  F(y,N)+Rv(x) near K  and  F(y,N^perp)+Rv(x) near Sigma0 lie near one point
  for it in range(600):
    y=ball(d); x=far(d,0.3,y); N=randO(d)[:,:p]; Np=perp(N)
    K=Fplus(y,N,x); S0=Fplus(y,Np,x); eta=10**rng.uniform(-6,-2)
    Kp=pert(K,eta*rng.uniform()); Sp=pert(S0,eta*rng.uniform())
    # maximise |x~-x| subject to both distances <= eta: random directions + bisection
    z=J(x-y)
    for _ in range(12):
        u=rng.normal(size=d); u/=np.linalg.norm(u)
        if _%3==1: u=N@(N.T@u); u/=np.linalg.norm(u)
        if _%3==2: u=Np@(Np.T@u); u/=np.linalg.norm(u)
        lo_,hi=0.0,1.0
        for _2 in range(40):
            t=(lo_+hi)/2; xt=y+J(z+t*u)
            ok=dist_sub(Fplus(y,N,xt),Kp)<=eta and dist_sub(Fplus(y,Np,xt),Sp)<=eta
            if ok: lo_=t
            else: hi=t
        up(f'd={d} III: |x~-x|/eta for admissible points',np.linalg.norm(y+J(z+lo_*u)-x)/eta)
  # ---- [C, Prop 3]: (2.5) and the formula for B(v(z),w_{i+1,j})
  for it in range(1000):
    sg=10**rng.uniform(-1.5,-0.5); g=Mob(ball(d),ball(d),10**rng.uniform(-3,-1),randO(d)); c=Mob(ball(d),ball(d),sg,randO(d))
    Fi=rng.uniform(.5,2); gc=mul(g,c)
    w0=vv(g.q)/g.lam; w1=vv(gc.q)/gc.lam      # w_{i,j} up to the common factor rho^2 sigma^i
    E=c.lift(); cinv=np.linalg.inv(E)
    up(f'd={d} [C](2.5)',np.linalg.norm(w1-cinv@w0)/np.linalg.norm(w1))
    u=far(d,0.2,c.p); zz=c.inv()(u); dc=c.lam/np.dot(u-c.p,u-c.p)
    up(f'd={d} [C] B(v(z),w_(i+1,j))=|(c^-1)`(u)||u-q_g|^2/lam_g',abs(vv(zz)@G@w1-dc*np.dot(u-g.q,u-g.q)/g.lam)/(dc*np.dot(u-g.q,u-g.q)/g.lam+1e-9))
    h=Mob(far(d,0.2,g.q),ball(d),10**rng.uniform(-3,-1),randO(d)); gh=mul(g,h)
    up(f'd={d} [C](2.2) |p_h-q_g|^2=lam_g lam_h/lam_gh',abs(np.dot(h.p-g.q,h.p-g.q)*gh.lam/(g.lam*h.lam)-1))
for k in st: print(f"{k:75s} max {st[k]:.4g}")

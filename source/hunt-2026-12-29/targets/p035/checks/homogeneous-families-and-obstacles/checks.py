# Cheap sanity checks for the audit AUDIT-HOMOGENEOUS-FAMILIES-AND-OBSTACLES. Numerical evidence is no proof.
import numpy as np, itertools, math
rng=np.random.default_rng(20261231)
def head(s): print("\n== "+s)

head("A1  Theorem 11.5(a), circle case: G=C_n in SO(2), Sigma = circle of length 2pi/n, lambda=n")
for n in (1,2,3,5,12):
    N=400000
    r,s=rng.exponential(size=N),rng.exponential(size=N)
    a=rng.uniform(0,2*np.pi/n,N); b=rng.uniform(0,2*np.pi/n,N)
    k=np.arange(n)
    D=np.min(np.abs(r[:,None]*np.exp(1j*(a[:,None]+2*np.pi*k/n))-(s*np.exp(1j*b))[:,None]),axis=1)
    im=np.abs(r*np.exp(1j*n*a)-s*np.exp(1j*n*b))
    al=np.abs(a-b); al=np.minimum(al,2*np.pi/n-al)
    f41=np.sqrt((r-s)**2+4*r*s*np.sin(al/2)**2)
    q=im/D
    print(f"n={n:2d}: max|D-(4.1)|={np.max(np.abs(D-f41)):.1e}; image/D in [{q.min():.6f},{q.max():.6f}], bounds [1,{n}]")

head("A2  Theorem 11.5(a): SO(3) by conjugation on traceless symmetric 3x3 matrices = R^5 (orbits of dim 3=d-2); Sigma=[0,pi/3]")
def ts(): 
    M=rng.normal(size=(3,3)); M=(M+M.T)/2; return M-np.trace(M)/3*np.eye(3)
from scipy.spatial.transform import Rotation as Rot
from scipy.optimize import minimize
worst=0; angs=[]
for t in range(60):
    A,B=ts(),ts()
    la,lb=np.sort(np.linalg.eigvalsh(A)),np.sort(np.linalg.eigvalsh(B))
    pred=np.linalg.norm(la-lb)
    best=np.inf
    for j in range(6):
        x0=rng.normal(size=3)
        fun=lambda v:(np.linalg.norm(Rot.from_rotvec(v).as_matrix()@A@Rot.from_rotvec(v).as_matrix().T-B)**2)
        o=minimize(fun,x0,method="BFGS",options={"gtol":1e-10}); best=min(best,math.sqrt(max(o.fun,0)))
    worst=max(worst,abs(best-pred))
    angs.append(math.acos(np.clip(la@lb/np.linalg.norm(la)/np.linalg.norm(lb),-1,1)))
print(f"60 pairs: max |min_g|gAg^T-B| - |lambda(A)-lambda(B)|| = {worst:.1e}; largest angle seen {max(angs):.4f} <= pi/3={math.pi/3:.4f}")

head("B  Theorem 11.5(b): Lip(f) <= sup|phi| + (pi/2) L for f(r xi)=r phi(xi) on R^3")
for t in range(4):
    C=rng.normal(size=(6,3)); w=rng.normal(size=6); p=rng.integers(1,4,size=6)
    phi=lambda X:(np.cos(p*(X@C.T)+w)).sum(-1)
    def rs(N): 
        X=rng.normal(size=(N,3)); return X/np.linalg.norm(X,axis=1)[:,None]
    N=400000
    X=rs(N); Y=X+rng.normal(size=(N,3))*rng.choice([1e-3,1e-2,.1,1.],size=(N,1)); Y/=np.linalg.norm(Y,axis=1)[:,None]
    ang=np.arccos(np.clip((X*Y).sum(1),-1,1)); ok=ang>1e-5
    L=np.max(np.abs(phi(X)-phi(Y))[ok]/ang[ok]); S=np.max(np.abs(phi(X)))
    r=rng.exponential(size=N); s=r*np.exp(rng.normal(size=N)*rng.choice([1e-3,.1,1.],size=N))
    q=np.abs(r*phi(X)-s*phi(Y))/np.linalg.norm(r[:,None]*X-s[:,None]*Y,axis=1)
    print(f"sample {t}: measured Lip(f)={q.max():.3f}, sup|phi|+(pi/2)L={S+math.pi/2*L:.3f}")

head("C  Corollary 11.3: random complex pencils of binary quadratics = span of two squares")
bad=0
for t in range(2000):
    q1=rng.normal(size=3)+1j*rng.normal(size=3); q2=rng.normal(size=3)+1j*rng.normal(size=3)  # a x^2+b xy+c y^2
    # disc(q1+t q2) = 0
    a=q2[1]**2-4*q2[0]*q2[2]; b=2*q1[1]*q2[1]-4*(q1[0]*q2[2]+q2[0]*q1[2]); c=q1[1]**2-4*q1[0]*q1[2]
    rts=np.roots([a,b,c]); sq=[]
    for z in rts:
        q=q1+z*q2; l=np.sqrt(q[0]+0j); m=q[1]/(2*l); sq.append((q,np.array([l,m]),abs(m*m-q[2])/np.linalg.norm(q)))
    err=max(x[2] for x in sq); ind=abs(np.linalg.det(np.array([sq[0][1],sq[1][1]])))
    if err>1e-6 or ind<1e-9: bad+=1
print("pencils without common divisor checked: 2000, failures:",bad)

head("D  Theorem 11.4: |phi| <= (|d_1 phi| + |d_2 phi|)/2 for mean 0 on T^2 (sup norms)")
worst=0
g=np.arange(96)/96; X,Y=np.meshgrid(g,g,indexing="ij")
for t in range(300):
    K=rng.integers(1,6); f=np.zeros_like(X,dtype=complex); f1=f.copy(); f2=f.copy()
    for n in itertools.product(range(-K,K+1),repeat=2):
        if n==(0,0): continue
        c=(rng.normal()+1j*rng.normal())/(1+n[0]**2+n[1]**2)**rng.uniform(.3,1.5); e=c*np.exp(2j*np.pi*(n[0]*X+n[1]*Y))
        f+=e; f1+=2j*np.pi*n[0]*e; f2+=2j*np.pi*n[1]*e
    worst=max(worst,np.abs(f).max()/((np.abs(f1).max()+np.abs(f2).max())/2))
print(f"300 random polynomials: largest ratio {worst:.3f} (bound 1)")

head("E  Proposition A, Step 2, and the winding-number version: |D(rw)| <= (1+sqrt2)|E(rw)|")
def odot(a,b): 
    M=.5*(np.einsum('...i,...j->...ij',a,b)+np.einsum('...i,...j->...ij',b,a)); return np.sqrt((M**2).sum((-1,-2)))
def ratio(P,x0,beta,a=None,res=700):
    # closed polygon P (possibly self-intersecting, generic); r = beta (x-x0)^perp or constant a
    Q=np.roll(P,-1,0); I=J=0.; gl,wl=np.polynomial.legendre.leggauss(40)
    for p,q in zip(P,Q):
        T=q-p; L=np.linalg.norm(T); nu=np.array([T[1],-T[0]])/L
        x=p+(gl[:,None]+1)/2*T; r=np.stack([-(x-x0)[:,1],(x-x0)[:,0]],1)*beta if a is None else np.tile(a,(len(x),1))
        I+=(wl*np.linalg.norm(r,axis=1)).sum()*L/2; J+=(wl*odot(r,np.tile(nu,(len(x),1)))).sum()*L/2
    if a is not None: return I/J
    lo,hi=P.min(0),P.max(0); gx=lo[0]+(np.arange(res)+.5)/res*(hi[0]-lo[0]); gy=lo[1]+(np.arange(res)+.5)/res*(hi[1]-lo[1])
    XX,YY=np.meshgrid(gx,gy,indexing="ij"); W=np.zeros_like(XX)
    for p,q in zip(P,Q):  # winding number by signed crossings
        up=(p[1]<=YY)&(q[1]>YY); dn=(p[1]>YY)&(q[1]<=YY)
        cr=(q[0]-p[0])*(YY-p[1])-(XX-p[0])*(q[1]-p[1]); W+=(up&(cr>0)).astype(int)-(dn&(cr<0)).astype(int)
    area=np.abs(W).mean()*np.prod(hi-lo)
    return (math.sqrt(2)*abs(beta)*area+I)/J, 2*abs(beta)*area/I
m1=m2=0; mm=0
for t in range(150):
    k=rng.integers(3,9); th=np.sort(rng.uniform(0,2*np.pi,k)); P=np.stack([np.cos(th),np.sin(th)],1)*rng.uniform(.2,1.,(k,1))
    x0=rng.normal(size=2)*rng.choice([0,.3,2.]); a,b=ratio(P,x0,1.); m1=max(m1,a); mm=max(mm,b)
    m1=max(m1,ratio(P,None,0,a=rng.normal(size=2)))
    P=rng.normal(size=(k,2)); a,b=ratio(P,x0,1.); m2=max(m2,a); mm=max(mm,b)
n=400; th=2*np.pi*np.arange(n)/n; print("disc about its centre:",ratio(np.stack([np.cos(th),np.sin(th)],1),np.zeros(2),1.)[0],"  1+sqrt2 =",1+math.sqrt(2))
print(f"simple polygons: max ratio {m1:.4f}; self-intersecting polygons (winding number): max ratio {m2:.4f}; max of 2|beta|int|w|/int|r|d|Dw|: {mm:.4f} (<=1)")

head("F  'What this says' (2): relations on grids, mass <= sqrt2 |M| + o(1)")
def U(x,y):
    R=x*x+y*y; b=np.where(R<1,np.exp(-1/np.clip(1-R,1e-12,None)),0.); return b*np.sin(3*x+y),b*np.cos(x-2*y)
def field(h):
    n=int(round(1.2/h)); c=(np.arange(-n,n)+.5)*h; X,Y=np.meshgrid(c,c,indexing="ij"); e=1e-4
    u=np.stack(U(X,Y),-1); d1=(np.stack(U(X+e,Y),-1)-np.stack(U(X-e,Y),-1))/2/e; d2=(np.stack(U(X,Y+e),-1)-np.stack(U(X,Y-e),-1))/2/e
    E11,E22,E12=d1[...,0],d2[...,1],(d1[...,1]+d2[...,0])/2; w=(d1[...,1]-d2[...,0])/2
    M=np.sqrt(E11**2+E22**2+2*E12**2).sum()*h*h
    t=(np.linspace(-.5,.5,21)[:,None])*h; mass=0
    # jump across vertical sides (normal e1) and horizontal sides (normal e2); W=(0,-w;w,0)
    for ax in (0,1):
        sl0=[slice(None)]*2; sl1=[slice(None)]*2; sl0[ax]=slice(0,-1); sl1[ax]=slice(1,None); s0,s1=tuple(sl0),tuple(sl1)
        for tt in t[:,0]:
            if ax==0: v0=np.stack([-w[s0]*tt, w[s0]*h/2],-1); v1=np.stack([-w[s1]*tt,-w[s1]*h/2],-1); nu=np.array([1.,0.])
            else: v0=np.stack([-w[s0]*h/2, w[s0]*tt],-1); v1=np.stack([w[s1]*h/2, w[s1]*tt],-1); nu=np.array([0.,1.])
            J=(u[s1]+v1)-(u[s0]+v0); mass+=odot(J,np.broadcast_to(nu,J.shape)).sum()*h/21
    return M,mass
for h in (.1,.05,.02,.01,.005):
    M,m=field(h); print(f"h={h}: |M|={M:.5f}, mass on the grid={m:.5f}, quotient {m/M:.4f} (sqrt2={math.sqrt(2):.4f})")

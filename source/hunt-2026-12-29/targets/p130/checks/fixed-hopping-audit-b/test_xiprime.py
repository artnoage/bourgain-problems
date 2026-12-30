"""(6.6) along a true trajectory: test of the sign of F_B and of the direction of the flow.
xi'_j approximates J_j at phi_{F_B}^{-1}(u). After ONE normal form step the remainder T_1 (degree >= 6) still moves the actions,
so the oscillation must be O(A^2) for K_1 = 0 and O(A^3) for every K_1 >= 1 (a wrong sign would leave O(A^2)).
At A = 1e-4 the error of the Strang splitting (about A^2 dt^2) dominates for K_1 >= 1."""
import numpy as np, itertools
rng=np.random.default_rng(3)
N=2; n=2*N+1; W=5.0
T0=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
b=rng.uniform(1,2,n)
def divs(l):
    m=9
    for i,j in itertools.combinations(range(n),2): m=min(m,abs(l[i]-l[j]))
    P=list(itertools.combinations_with_replacement(range(n),2))
    for p,q in itertools.combinations(P,2):
        if not set(p)&set(q): m=min(m,abs(l[p[0]]+l[p[1]]-l[q[0]]-l[q[1]]))
    return m
best=max((rng.uniform(0,W,n) for _ in range(3000)),key=lambda V:divs(np.linalg.eigvalsh(np.diag(V)+T0)))
V0=best; lam,U=np.linalg.eigh(np.diag(V0)+T0)
print("smallest divisor",divs(lam))
# F_B as function: F(u) and bracket operator via automatic polynomial arithmetic in numeric arrays: use dict polynomials
def add(p,k,c):
    p[k]=p.get(k,0)+c
def bracket(G,H):
    out={}
    for (a,ap),g in G.items():
        for (c,cp),h in H.items():
            for j in range(n):
                w=a[j]*cp[j]-ap[j]*c[j]
                if w:
                    k=(tuple(a[i]+c[i]-(i==j) for i in range(n)),tuple(ap[i]+cp[i]-(i==j) for i in range(n)))
                    out[k]=out.get(k,0)-1j*w*g*h
    return {k:v for k,v in out.items() if abs(v)>1e-14}
def E(*ix):
    v=[0]*n
    for i in ix: v[i]+=1
    return tuple(v)
def ev(P,u):
    s=0
    for (a,ap),c in P.items():
        t=c
        for j in range(n):
            if a[j]: t=t*u[j]**a[j]
            if ap[j]: t=t*np.conj(u[j])**ap[j]
        s=s+t
    return s
from numpy.linalg import eigh
for A in (1e-2,1e-3,1e-4):
    a=A*np.array([1/4,1,1,1,1/4])
    h=rng.uniform(-.5,.5,n)*a
    P={}
    for i in range(n):
        for j in range(n): add(P,(E(i),E(j)),np.sum(h*U[:,i]*U[:,j]))
    for i,j,m,k in itertools.product(range(n),repeat=4):
        add(P,(E(i,j),E(m,k)),0.5*np.sum(b*U[:,i]*U[:,j]*U[:,m]*U[:,k]))
    F={}
    for (x,y),c in P.items():
        if x!=y: F[(x,y)]=1j*c/np.dot(np.array(x)-np.array(y),lam)
    J0={}; J1={}; J2={}
    for j in range(n):
        J0[j]={(E(j),E(j)):1.0}
        J1[j]=bracket(J0[j],F); J2[j]=bracket(J1[j],F)
    # trajectory
    q=np.sqrt(a*rng.uniform(.3,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
    Ev,Ps=eigh(np.diag(V0+h)+T0)
    dt=0.05; prop=Ps@np.diag(np.exp(-0.5j*dt*Ev))@Ps.T
    X=[]
    for s in range(20000):
        q=prop@q; q=q*np.exp(-1j*b*abs(q)**2*dt); q=prop@q
        if s%20==0: X.append(U.T@q)
    u=np.array(X).T
    r=[]
    for K in range(3):
        v=[]
        for j in range(n):
            f=ev(J0[j],u)
            if K>=1: f=f-ev(J1[j],u)
            if K>=2: f=f+0.5*ev(J2[j],u)
            v.append((f.real.max()-f.real.min()))
            assert abs(f.imag).max()<1e-12
        r.append(max(v))
    print(f"A={A:.0e}: oscillation of xi'_j along the orbit: K1=0: {r[0]:.2e} (/A^2={r[0]/A**2:.2f}),  K1=1: {r[1]:.2e} (/A^3={r[1]/A**3:.2f}),  K1=2: {r[2]:.2e} (/A^3={r[2]/A**3:.2f})")

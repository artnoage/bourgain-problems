# Toy model (illustration only): x in R^2, H = |y|^2/2 + 3p^2 - (eps^2+mu U(x)) * 2(1-cos q), U=-cos 2x1 - cos 2x2.
# minimise the discretised action over curves with prescribed lattice displacements X_{j+1}-X_j = pi*(a_j,b_j) and see whether
# the momentum y=x' follows the circle |y|=R0 from direction (1,0) to direction (0,1).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
eps=0.3; mu=0.004; R0=0.45
kap=2*np.sqrt(12)*eps   # exact pendulum: q'^2/12 + 2eps^2(1-cos q)
# lattice vectors with slowly rotating direction, of length about 12..17
vecs=[]
import math
cand=[(a,b) for a in range(0,19) for b in range(0,19) if 13<=math.hypot(a,b)<=18]
nang=46
for ang in np.linspace(0,np.pi/2,nang):
    best=min(cand,key=lambda v:(abs(math.atan2(v[1],v[0])-ang),abs(math.hypot(*v)-15)))
    vecs.append(best)
print(vecs)
X=[np.zeros(2)]
for v in vecs: X.append(X[-1]+np.pi*np.array(v))
X=np.array(X); npass=len(vecs)
Ts=np.array([np.pi*math.hypot(*v)/R0 for v in vecs]); tj=np.concatenate([[0],np.cumsum(Ts)])
Ttot=tj[-1]
h=0.1; n=int(round(Ttot/h)); h=Ttot/n; t=np.arange(n+1)*h
x0=np.array([np.interp(t,tj,X[:,i]) for i in range(2)]).T
q=np.zeros(n+1)
for T in tj: q+=4*np.arctan(np.exp(kap/2*(t-T)))
q-=np.pi*0   # q=pi at t=0 approx
u=np.column_stack([x0,q])
fix0=np.array([0.,0.,np.pi]); fix1=np.array([X[-1,0],X[-1,1],np.pi+2*np.pi*npass])
u[0]=fix0; u[-1]=fix1
M=np.array([1.,1.,1/6.])  # L=|x'|^2/2+q'^2/12+W
def W(u):
    c=eps**2-mu*(np.cos(2*u[:,0])+np.cos(2*u[:,1])); return c*2*(1-np.cos(u[:,2]))
def grad_hess(u):
    # midpoint-free: potential at nodes
    x1,x2,q=u[:,0],u[:,1],u[:,2]
    c=eps**2-mu*(np.cos(2*x1)+np.cos(2*x2)); s=2*(1-np.cos(q)); sp_=2*np.sin(q); spp=2*np.cos(q)
    c1=2*mu*np.sin(2*x1); c2=2*mu*np.sin(2*x2); c11=4*mu*np.cos(2*x1); c22=4*mu*np.cos(2*x2)
    g=np.column_stack([c1*s,c2*s,c*sp_])
    H=np.zeros((len(q),3,3)); H[:,0,0]=c11*s; H[:,1,1]=c22*s; H[:,2,2]=c*spp; H[:,0,2]=H[:,2,0]=c1*sp_; H[:,1,2]=H[:,2,1]=c2*sp_
    return g,H
def residual(u):
    g,H=grad_hess(u)
    r=M*(2*u[1:-1]-u[:-2]-u[2:])/h+h*g[1:-1]
    return r,H
for it in range(60):
    r,H=residual(u)
    N=n-1
    # sparse Newton with regularisation
    diag=np.zeros((N,3,3)); diag[:]=np.diag(2*M/h); diag+=h*H[1:-1]
    rows=[];cols=[];vals=[]
    base=3*np.arange(N)
    for a in range(3):
        for b in range(3):
            rows.append(base+a);cols.append(base+b);vals.append(diag[:,a,b])
        rows.append(base[:-1]+a);cols.append(base[1:]+a);vals.append(np.full(N-1,-M[a]/h))
        rows.append(base[1:]+a);cols.append(base[:-1]+a);vals.append(np.full(N-1,-M[a]/h))
    A=sp.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(3*N,3*N))
    reg=0.0
    d=spl.spsolve(A+reg*sp.identity(3*N,format='csc'),r.ravel()).reshape(N,3)
    step=min(1.0,0.5/np.max(abs(d)))
    u[1:-1]-=step*d
    if it%5==0 or np.max(abs(d))<1e-10: print("it",it,"max res",np.max(abs(r)),"max step",np.max(abs(d)))
    if np.max(abs(d))<1e-10: break
# positivity of the second variation
lam=spl.eigsh(A,k=1,sigma=0,which='LM',return_eigenvectors=False)
print("smallest eigenvalue (in modulus) of second variation:",lam)
y=(u[1:]-u[:-1])[:,:2]/h
qq=u[:,2]
print("passages",npass,"total time",Ttot)
for j in range(0,npass,5):
    k=int((tj[j]+tj[j+1])/2/h); print("between passages",j,j+1," y=",y[k]," |y|=",np.hypot(*y[k]))
k=int((tj[-2]+tj[-1])/2/h); print("last  y=",y[k]," |y|=",np.hypot(*y[k]))
# deviations of x at sections from lattice points
idx=[np.argmin(abs(qq-(np.pi+2*np.pi*j))) for j in range(npass+1)]
xi=np.array([u[i,:2] for i in idx])-X
print("max |2 xi_j| at sections:",np.max(abs(2*xi)))

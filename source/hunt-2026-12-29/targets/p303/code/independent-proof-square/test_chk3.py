# 3.3: if f(K'')=0, w!=0, the coin Phi(p) has a balanced eigenvector v with D(kappa)Cv=v, kappa!=0
import numpy as np
from numpy.linalg import svd,inv,norm,solve
rng=np.random.default_rng(11); Z1=np.diag([1,-1,0,0.]);Z2=np.diag([0,0,1,-1.]);I1=np.diag([1,1,0,0.]);I2=np.diag([0,0,1,1.])
def null(A): u,s,vh=svd(A); r=(s>1e-10).sum(); return vh[r:].conj().T
n=0
while n<4:
    ph=np.exp(1j*rng.uniform(0,2*np.pi,4)); a,b=rng.uniform(.3,1.5,2); u=np.array([a,a,b,b])*ph; u/=norm(u)
    up=rng.normal(size=4)+1j*rng.normal(size=4); up-=u*np.vdot(u,up); up/=norm(up); Eb=np.stack([u,up],1); F=null(Eb.conj().T)
    det=lambda y: np.linalg.det(Eb.conj().T@(y[0]*Z1+y[1]*Z2)@Eb).real
    q11,q22=det((1,0)),det((0,1)); q12=(det((1,1))-q11-q22)/2
    if not(q11<0 and q11*q22-q12**2>0): continue
    n+=1; cp=lambda A: F.conj().T@A@F
    # basis of Herm(F): real coordinates; Pi^perp wrt det polarisation b
    P=[np.array([[1,0],[0,0]]),np.array([[0,0],[0,1]]),np.array([[0,1],[1,0]]),np.array([[0,1j],[-1j,0]])]
    co=lambda X: np.array([X[0,0].real,X[1,1].real,X[0,1].real,X[0,1].imag])
    B=np.array([[0,.5,0,0],[.5,0,0,0],[0,0,-1,0],[0,0,0,-1]]); b=lambda X,Y: co(X)@B@co(Y)
    z1,z2=cp(Z1),cp(Z2); A=np.array([co(z1)@B,co(z2)@B]); K=null(A).real   # 2-dim Pi^perp
    # rank one elements of Pi^perp: det=0
    qa=K[:,0]@B@K[:,0]; qb=K[:,0]@B@K[:,1]; qc=K[:,1]@B@K[:,1]; rt=np.roots([qa,2*qb,qc]); Ns=[]
    for r in rt.real:
        c=K@np.array([r,1.]); X=c[0]*P[0]+c[1]*P[1]+c[2]*P[2]+c[3]*P[3]; X=X*np.sign(np.trace(X).real); Ns.append(X)
    M=np.stack([co(z1),co(z2),co(Ns[0]),co(Ns[1])],1); al=solve(M,co(cp(I1)))[2:]; be=solve(M,co(cp(I2)))[2:]
    w1=rng.normal(); w2=-w1*al[0]/be[0]; y=rng.normal(size=2); Kpp=cp(y[0]*Z1+y[1]*Z2+w1*I1+w2*I2)
    C=Eb@Eb.conj().T+F@((Kpp-1j*np.eye(2))@inv(Kpp+1j*np.eye(2)))@F.conj().T
    t=solve(M,co(Kpp)); k=2*np.arctan2(1,t[:2]); D=np.diag(np.exp(1j*np.array([k[0],-k[0],k[1],-k[1]])))
    v=null(D@C-np.eye(4)); v=v[:,0]; 
    print('alpha,beta>0:',bool((al>0).all() and (be>0).all()),' coefficient of N_1: %.1e'%t[2],' dim ker(1-D(k)C)=',null(D@C-np.eye(4)).shape[1],' balance: %.1e %.1e'%(abs(v[0])**2-abs(v[1])**2,abs(v[2])**2-abs(v[3])**2),' kappa',k)
# the theorem for random coins: R by direct iteration of the walk with absorption at 0
from scipy.stats import unitary_group
def Rmat(C,n):
    L=n+2; psi=np.zeros((4,4,2*L+1,2*L+1),complex)   # initial state, channel, x, y
    for j in range(4): psi[j,j,L,L]=1
    R=np.zeros((4,4),complex); out=[]
    for m in range(1,n+1):
        psi=np.einsum('ab,jbxy->jaxy',C,psi); new=np.zeros_like(psi)
        new[:,0,1:,:]=psi[:,0,:-1,:]; new[:,1,:-1,:]=psi[:,1,1:,:]; new[:,2,:,1:]=psi[:,2,:,:-1]; new[:,3,:,:-1]=psi[:,3,:,1:]
        a=new[:,:,L,L].T.copy(); R+=a.conj().T@a; new[:,:,L,L]=0; psi=new
        if m in (n//2,n): out.append(np.linalg.eigvalsh(R))
    return out
for s in range(3): 
    o=Rmat(unitary_group.rvs(4,random_state=s),160); print('eig R (n<=80, n<=160):',np.round(o[0],4),np.round(o[1],4))

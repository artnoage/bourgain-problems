# 2.2.3: velocities within s of the hyperplane v_3 = beta, NON-quadratic phase in d=3. psi(xi') = min_r (phi(xi',r)-beta r).
# Checks: |xi_3-r(xi')|/s, |(tau-beta xi_3)-psi(xi')|/s^2, |grad' phi(c)-grad psi(c')|/s bounded; eigenvalues of D^2 psi in [lam,Lam];
# for comparison the "naive" projection error (shear by the velocity, then plain projection phi(xi',0)-type) grows.
import numpy as np
rng=np.random.default_rng(7); d=3
M=rng.normal(size=(d,d)); M=(M+M.T)/2; M=.3*M/np.linalg.norm(M,2); k1=np.array([1.,.7,-.4]);k2=np.array([-.5,1.1,.9])
def phi(x):  return .5*(x**2).sum(-1)+.10*np.sin(x@k1)+.06*np.cos(x@k2+.3)+.5*np.einsum('...i,ij,...j',x,M,x)
def grad(x): return x+.10*np.cos(x@k1)[...,None]*k1-.06*np.sin(x@k2+.3)[...,None]*k2+x@M
def hess(x): return np.eye(d)+M-.10*np.sin(x@k1)[...,None,None]*np.outer(k1,k1)-.06*np.cos(x@k2+.3)[...,None,None]*np.outer(k2,k2)
x=rng.uniform(-3,3,(200000,3)); ev=np.linalg.eigvalsh(hess(x)); lam,Lam=ev.min(),ev.max()
beta=.2
def rmin(xp):
    r=np.zeros(len(xp))
    for _ in range(60):
        z=np.concatenate([xp,r[:,None]],1); r=r-(grad(z)[:,2]-beta)/hess(z)[:,2,2]
    return r
def psi(xp): z=np.concatenate([xp,rmin(xp)[:,None]],1); return phi(z)-beta*z[:,2]
print("sampled lambda=%.3f Lambda=%.3f"%(lam,Lam))
for s in (.1,.01,.001,.0001):
    n=20000; cp=rng.uniform(-2,2,(n,2)); r=rmin(cp); H=hess(np.concatenate([cp,r[:,None]],1))[:,2,2]
    c=np.concatenate([cp,(r+rng.uniform(-1,1,n)*s/H)[:,None]],1)            # velocity within about s of the hyperplane
    xi=c+rng.uniform(-1,1,(n,3))*s; tau=phi(xi)+rng.uniform(-1,1,n)*s*s
    e0=np.abs(grad(c)[:,2]-beta).max()/s
    e1=np.abs(xi[:,2]-rmin(xi[:,:2])).max()/s; e2=np.abs(tau-beta*xi[:,2]-psi(xi[:,:2])).max()/s**2
    e3=np.linalg.norm(grad(c)[:,:2]-grad(np.concatenate([cp,r[:,None]],1))[:,:2],axis=1).max()/s
    print("s=%.4f  |d_3 phi(c)-beta|/s<=%.2f  |xi_3-r|/s<=%.2f  thickness/s^2<=%.2f  velocity error/s<=%.2f"%(s,e0,e1,e2,e3))
xp=rng.uniform(-2,2,(20000,2)); z=np.concatenate([xp,rmin(xp)[:,None]],1); H=hess(z)
S=H[:,:2,:2]-H[:,:2,2:]@H[:,2:,:2]/H[:,2:,2:]; w=np.linalg.eigvalsh(S); print("eigenvalues of D^2 psi between %.3f and %.3f"%(w.min(),w.max()))
h=1e-4; num=np.zeros((2000,2,2)); I=np.eye(2)*h
for i in range(2):
    for j in range(2): num[:,i,j]=(psi(xp[:2000]+I[i]+I[j])-psi(xp[:2000]+I[i]-I[j])-psi(xp[:2000]-I[i]+I[j])+psi(xp[:2000]-I[i]-I[j]))/(4*h*h)
print("Schur complement against finite differences: max error %.1e"%np.abs(num-S[:2000]).max())

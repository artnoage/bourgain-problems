"""coins with a symmetry: all critical points of w by Newton's method; no fibre over the circle contains a real and a non-real critical point, at most 4 on a fibre (Lemma 6.1, (6.4)).  auditor's code"""
import numpy as np, sys
from collections import Counter
from t8 import jet,coef
from walk import haar,norm1
def crits(C,rng,rounds=12,n=600):
    m=coef(C); sol=[]
    for _ in range(rounds):
        u=rng.uniform(-np.pi,np.pi,(n,3))+1j*rng.normal(size=(n,3))*rng.choice([.05,.5,1.5],(n,1))
        for _ in range(60):
            with np.errstate(all='ignore'):
                f,g,H=jet(m,u); F=np.stack([f,g[:,0],g[:,1]],1); J=np.stack([g,H[:,0,:],H[:,1,:]],1)
                bad=~np.isfinite(J).all((1,2))|~np.isfinite(F).all(1)
                J[bad]=np.eye(3); F[bad]=0; dt=np.linalg.det(J); J[abs(dt)<1e-280]=np.eye(3)
                d=np.linalg.solve(J,F[...,None])[...,0]; sc=np.minimum(1,.7/np.maximum(np.linalg.norm(d,axis=1),1e-300)); u=u-d*sc[:,None]
        with np.errstate(all='ignore'):
            f,g,H=jet(m,u); s=np.abs(m[None]*np.exp(1j*(u@np.array(EXT).T))).sum(1); r=(abs(f)+abs(g[:,0])+abs(g[:,1]))/s
        ok=np.isfinite(r)&(r<1e-12)&(np.abs(u.imag).max(1)<12)
        for v in u[ok]:
            p=np.exp(1j*v); p=p if (p[2].imag>0 or (abs(p[2].imag)<1e-9 and p[2].real>0)) else -p
            if all(np.abs(p-q).max()>1e-6*(1+np.abs(p).max()) and np.abs(p+q).max()>1e-6*(1+np.abs(p).max()) for q in sol): sol.append(p)
        if len(sol)>=16: break
    return sol
from t8 import EX as EXT
def sym(kind,rng):
    P=np.eye(4)[[1,0,3,2]]; R1=np.eye(4)[[1,0,2,3]]; S=np.eye(4)[[2,3,1,0]]
    def comm(M):
        w,U=np.linalg.eig(M); w=np.round(w,9); Q=np.zeros((4,4),complex)
        for l in set(w):
            B=np.linalg.qr(U[:,w==l])[0]; k=B.shape[1]; Z=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)); q,r=np.linalg.qr(Z); q=q*(np.diag(r)/abs(np.diag(r))); Q+=B@q@B.conj().T
        return Q
    if kind=='P': return comm(P)
    if kind=='R1': return comm(R1)
    if kind=='rot': return comm(S)
    if kind=='real': q,r=np.linalg.qr(rng.normal(size=(4,4))); return (q*np.sign(np.diag(r))).astype(complex)
if __name__=='__main__':
    rng=np.random.default_rng(11)
    for kind in ('P','R1','rot','real'):
        N=Counter(); types=Counter(); mix=0; mx=0
        for it in range(int(sys.argv[1])):
            C=norm1(sym(kind,rng)); s=crits(C,rng); N[len(s)]+=1
            w=np.array([p[2]**2 for p in s]); real=np.array([np.abs(np.log(np.abs(p))).max()<1e-7 for p in s]); on=abs(np.log(abs(w)))<1e-7
            used=np.zeros(len(s),bool)
            for i in range(len(s)):
                if used[i] or not on[i]: continue
                g=(abs(w-w[i])<1e-7)&on; used|=g; types[(int(g.sum()),int(real[g].sum()))]+=1; mx=max(mx,g.sum()); mix+=0<real[g].sum()<g.sum()
        print(kind,'number of critical points found',dict(N),'fibres over the circle (critical points, real ones):',dict(types),'mixed fibres',mix,'max',mx); sys.stdout.flush()

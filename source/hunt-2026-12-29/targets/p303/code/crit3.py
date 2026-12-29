"""d=3 (triangular lattice): real critical values of det(1-zD(k)C)=0.
Critical points <-> phase vectors u with |(Cu)_j|=1 for all j; critical value lambda^3 = prod (Cu)_j/u_j."""
import numpy as np
def haar(d,rng):
    X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(2)
    Q,R=np.linalg.qr(X); return Q*(np.diag(R)/abs(np.diag(R)))
def crit(C,n=18):
    g=np.arange(n)*2*np.pi/n+0.0137
    th=np.stack(np.meshgrid(g,g,indexing='ij'),-1).reshape(-1,2)
    for it in range(60):
        u=np.concatenate([np.ones((len(th),1)),np.exp(1j*th)],1)
        v=u@C.T
        F=np.abs(v[:,:2])**2-1
        J=np.empty((len(th),2,2))
        for a in (1,2):
            dv=1j*u[:,[a]]*C[:2,a][None,:]
            J[:,:,a-1]=2*np.real(np.conj(v[:,:2])*dv)
        det=J[:,0,0]*J[:,1,1]-J[:,0,1]*J[:,1,0]
        det=np.where(abs(det)<1e-12,1e-12,det)
        s0=(J[:,1,1]*F[:,0]-J[:,0,1]*F[:,1])/det
        s1=(-J[:,1,0]*F[:,0]+J[:,0,0]*F[:,1])/det
        st=np.stack([s0,s1],-1); nrm=np.linalg.norm(st,axis=1,keepdims=True)
        st=st*np.minimum(1,0.5/np.maximum(nrm,1e-300))
        th=th-st
    u=np.concatenate([np.ones((len(th),1)),np.exp(1j*th)],1); v=u@C.T
    ok=np.max(abs(abs(v)-1),axis=1)<1e-10
    out=[]
    for uu,vv in zip(u[ok],v[ok]):
        if all(np.max(abs(uu-o[0]))>1e-6 for o in out): out.append((uu,vv))
    res=[]
    for uu,vv in out:
        lam3=np.prod(vv/uu)
        res.append((np.angle(lam3),uu,vv/abs(vv)))
    res.sort(key=lambda r:r[0]); return res
def normal_form(C,u,v):
    """A = Dv^* C Du with A 1 = 1"""
    return np.conj(v)[:,None]*C*u[None,:]
B0=np.array([[1,1,1],[1,-1,0],[1,1,-2]],float); B0/=np.linalg.norm(B0,axis=1,keepdims=True)
def Bmat(A):
    V=B0[1:]@A@B0[1:].T
    return 1j*np.linalg.solve(np.eye(2)-V,np.eye(2)+V)
def fromB(B):
    V=(B-1j*np.eye(2))@np.linalg.inv(B+1j*np.eye(2))
    return np.ones((3,3))/3+B0[1:].T@V@B0[1:]
if __name__=="__main__":
    rng=np.random.default_rng(1)
    from collections import Counter
    cnt=Counter()
    for i in range(300):
        C=haar(3,rng); r=crit(C); types=[]
        for a,u,v in r:
            A=normal_form(C,u,v); B=Bmat(A); e=np.linalg.eigvalsh(B.real); 
            assert abs(B-B.conj().T).max()<1e-6
            types.append('m' if e[0]>0 else ('M' if e[1]<0 else 's'))
        cnt[(len(r),''.join(sorted(types)))]+=1
    print(cnt)

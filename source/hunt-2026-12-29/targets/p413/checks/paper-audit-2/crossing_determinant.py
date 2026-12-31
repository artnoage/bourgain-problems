# Test of the construction of Section 6 of the paper (v=cos 2 pi x, k=0, kappa=0, interaction u*delta_0):
#   A(xi) = h_I(y0+xi) x 1 - 1 x h_{I*}(y0-xi) + F - E - i lam W   (coordinates (n1,k-n2))
#   nice eigenpairs a on intervals J_a around i_a, Pi_a = P_a(y0+xi) x P_a(y0-xi), eps_a = E_a(y0+xi)-E_a(y0-xi)
#   At = A + lam*Pi - i lam 1_B,  R = 1 + sum lam/(eps_a-E) Pi_a,  A R = (1+X) At,  D_* = det(1+X)
import numpy as np, sys
import scipy.linalg as la
om=(np.sqrt(5)-1)/2; phi=0.137; y0=(0.5-phi)/2
def v(z): return np.cos(2*np.pi*z)
def hJ(x,J,lam):
    m=len(J); return np.diag(lam*v(x+J*om)).astype(complex)+np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1)
class Setup:
    def __init__(s,N,lam,u,E,D0,alpha=0.5):
        s.N,s.lam,s.u,s.E=N,lam,u,E
        s.I=np.arange(-N,N+1); m=2*N+1; s.m=m
        s.layer=max(1,int(np.ceil(0.1*N)))
        wl=(np.abs(s.I)>N-s.layer).astype(float)
        s.W=(wl[:,None]+wl[None,:]).ravel()
        n1,n2=np.meshgrid(s.I,s.I,indexing='ij')          # n2 is n2^* = k-n2, k=0
        s.F=np.where(n1+n2==0,u,0.).ravel()                # strip n1-n2_original = 0  <-> n1+n2^*=0
        D=lambda i: min(abs(2*i),N-s.layer+1-abs(i))
        s.a=[]; g=np.inf
        for i in s.I:
            if D(i)<D0: continue
            r=int(np.floor(alpha*D(i))); J=np.arange(i-r,i+r+1)
            w,U=np.linalg.eigh(hJ(y0,J,lam).real)
            c=np.argmax(np.abs(U),axis=0)
            for q in range(len(J)):
                if J[c[q]]==i: s.a.append((i,J,w[q],D(i)))
        # choose at most one eigenpair per centre
        cen=[t[0] for t in s.a]; assert len(cen)==len(set(cen)),cen
        s.cen=cen
        s.B=np.array([ (max(abs(x-y),0)<=D0 and (min(D((x+y)//2),D((x+y+1)//2))<D0+1) ) for x in s.I for y in s.I])
        s.B&= (s.W==0)
    def mats(s,xi):
        m=s.m; hp=hJ(y0+xi,s.I,s.lam); hm=hJ(y0-xi,s.I,s.lam); one=np.eye(m)
        A=np.kron(hp,one)-np.kron(one,hm)+np.diag(s.F-s.E-1j*s.lam*s.W)
        Pis=[];eps=[]
        for (i,J,e,Di) in s.a:
            P=[]; ev=[]
            for sg in (1,-1):
                w,U=np.linalg.eig(hJ(y0+sg*xi,J,s.lam)); q=np.argmin(np.abs(w-e)); x=U[:,q]
                p=np.outer(x,x)/np.sum(x*x); full=np.zeros((m,m),complex); ix=J+s.N; full[np.ix_(ix,ix)]=p
                P.append(full); ev.append(w[q])
            Pis.append((P[0],P[1])); eps.append(ev[0]-ev[1])
        eps=np.array(eps)
        Pi=sum(np.kron(p,q) for p,q in Pis)
        At=A+s.lam*Pi-1j*s.lam*np.diag(s.B.astype(float))
        R=np.eye(m*m,dtype=complex)+sum((s.lam/(ee-s.E))*np.kron(p,q) for ee,(p,q) in zip(eps,Pis))
        return A,At,R,eps
    def Dstar(s,xi):
        A,At,R,eps=s.mats(xi)
        l=lambda M:(lambda t:(t[0],t[1]))(np.linalg.slogdet(M))
        a,b,c=l(A),l(R),l(At)
        return a[1]+b[1]-c[1],A,At,R,eps
if __name__=="__main__":
    N,lam,u,E,D0=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
    s=Setup(N,lam,u,E,D0)
    print(f"N={N} lam={lam} u={u} E={E}: {len(s.a)} nice pairs of 2N+1={2*N+1}, |B|={int(s.B.sum())}, centres {s.cen}")
    rng=np.random.default_rng(0)
    for r in (1e-2,1e-3,1e-4):
        out=[]
        for k in range(12):
            z=r*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
            ld,A,At,R,eps=s.Dstar(z)
            inv=1/np.linalg.svd(At,compute_uv=False)[-1]
            X=A@R@np.linalg.inv(At)-np.eye(A.shape[0])
            # check of the identity AR=(1+X)At:  X should equal [i lam 1_B + small] At^{-1}
            Y=1j*s.lam*np.diag(s.B.astype(float))@np.linalg.inv(At)
            out.append((inv,ld,np.linalg.norm(X-Y,2)))
        o=np.array(out)
        print(f"  complex |xi|<={r:g}: max ||At^-1||={o[:,0].max():.2f}  log|D_*| in [{o[:,1].min():.2f},{o[:,1].max():.2f}]  max||X - i lam 1_B At^-1||={o[:,2].max():.2e}")
    for r in (1e-2,1e-3,1e-4):
        out=[]
        for k in range(25):
            x=rng.uniform(-r,r); ld,A,At,R,eps=s.Dstar(x)
            nA=1/np.linalg.svd(A,compute_uv=False)[-1]; mi=np.min(np.abs(eps-E))
            out.append((ld,nA,1/mi))
        o=np.array(out)
        print(f"  real |xi|<={r:g}: log|D_*| in [{o[:,0].min():.2f},{o[:,0].max():.2f}], ||A^-1|| median {np.median(o[:,1]):.3g} max {o[:,1].max():.3g}; max of ||A^-1||*min|eps_a-E| = {np.max(o[:,1]/o[:,2]):.2f}",flush=True)

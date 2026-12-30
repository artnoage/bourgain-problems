# Attempt to break Theorem V: groups G1*G2 in Isom(H^4), G1 (G2) preserving a circle K1 (K2) in S^3, K1 and K2 linked,
# all letters with the SAME displacement D of the origin.  |g'(z)|=1/cosh D for every letter g of G1 and all z in K2 (and vice versa),
# so at T_k=2 pi k/log cosh D there is no cancellation at all on K1 and K2.
# gain(T) = -log(spectral radius of L_{delta+iT}) / (Lyapunov exponent) ~ delta - Re(nearest possible resonance).  Floating point, no proof.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, itertools
def rot(plane,th):
    M=np.eye(5); i,j=(0,1) if plane==0 else (2,3)
    c,s=np.cos(th),np.sin(th); M[i,i]=c; M[i,j]=-s; M[j,i]=s; M[j,j]=c; return M
def trans(plane,D):
    M=np.eye(5); i=0 if plane==0 else 2
    M[i,i]=np.cosh(D); M[i,4]=np.sinh(D); M[4,i]=np.sinh(D); M[4,4]=np.cosh(D); return M
def group(D,N,rng,jitter=0.25):
    """letters: list of 5x5 matrices; inv[i] index of the inverse; p[i] centre of the image ball"""
    G=[];P=[]
    for plane in (0,1):
        m=2*N
        th=2*np.pi*(np.arange(m)+jitter*rng.uniform(-1,1,m))/m
        perm=rng.permutation(m)
        for k in range(N):
            a,b=th[perm[2*k]],th[perm[2*k+1]]           # p-direction a, q-direction b
            g=rot(plane,a)@trans(plane,D)@rot(plane,b+np.pi).T
            G+= [g,np.linalg.inv(g)]
            for t in (a,b):
                v=np.zeros(4); i=0 if plane==0 else 2; v[i],v[i+1]=np.cos(t),np.sin(t); P.append(v)
    n=len(G); inv=[i^1 for i in range(n)]
    return np.array(G),inv,np.array(P)
def cells(G,inv,P,n):
    """words of length n, points z_w = a1..a_{n-1}(p_{a_n})"""
    L=len(G); W=[(a,) for a in range(L)]; Z=P.copy()
    W=np.arange(L)[:,None]
    for _ in range(n-1):
        nw=[];nz=[]
        for a in range(L):
            ok=W[:,0]!=inv[a]
            v=np.hstack([Z[ok],np.ones((ok.sum(),1))])@G[a].T
            nz.append(v[:,:4]/v[:,4:5]); nw.append(np.hstack([np.full((ok.sum(),1),a),W[ok]]))
        W=np.vstack(nw); Z=np.vstack(nz)
    return W,Z
def build(G,inv,W,Z):
    L=len(G); n=W.shape[1]
    key=np.zeros(len(W),dtype=np.int64)
    for j in range(n): key=key*L+W[:,j]
    order=np.argsort(key); skey=key[order]
    rows=[];cols=[];lg=[]
    for a in range(L):
        ok=np.nonzero(W[:,0]!=inv[a])[0]
        lam=np.hstack([Z[ok],np.ones((len(ok),1))])@G[a][4]
        k=np.full(len(ok),a,dtype=np.int64)
        for j in range(n-1): k=k*L+W[ok,j]
        cols.append(order[np.searchsorted(skey,k)]); rows.append(ok); lg.append(-np.log(lam))
    return np.concatenate(rows),np.concatenate(cols),np.concatenate(lg)
class Op:
    def __init__(s,r,c,lg,N): s.r,s.c,s.lg,s.N=r,c,lg,N
    def mat(s,z): return sp.csr_matrix((np.exp(z*s.lg),(s.r,s.c)),shape=(s.N,s.N))
    def rad(s,z,tol=1e-6):
        M=s.mat(z)
        try: return np.abs(sla.eigs(M,k=1,which='LM',tol=tol,return_eigenvectors=False,maxiter=3000))[0]
        except Exception:
            v=np.random.default_rng(0).normal(size=s.N)+0j; v/=np.linalg.norm(v); acc=0
            for _ in range(60): v=M@v; 
            n1=np.linalg.norm(v); v/=n1
            for _ in range(60): v=M@v
            return np.linalg.norm(v)**(1/60)
    def delta(s):
        lo,hi=0.01,3.
        for _ in range(45):
            m=(lo+hi)/2
            if s.rad(m)>1: lo=m
            else: hi=m
        return (lo+hi)/2
def setup(D,N,n,seed=1):
    rng=np.random.default_rng(seed); G,inv,P=group(D,N,rng); W,Z=cells(G,inv,P,n); r,c,lg=build(G,inv,W,Z)
    return Op(r,c,lg,len(W))
if __name__=="__main__":
    D=float(sys.argv[1]); N=int(sys.argv[2]); n=int(sys.argv[3])
    op=setup(D,N,n); d=op.delta(); h=1e-4
    lyap=-(np.log(op.rad(d+h))-np.log(op.rad(d-h)))/(2*h)
    print(f"D={D} N={N} letters={4*N} cells={op.N} delta={d:.4f} lyapunov={lyap:.3f} logcoshD={np.log(np.cosh(D)):.4f} cellscale~{np.exp(-n*lyap):.2e}")
    # naive model check: exponent of G1 alone

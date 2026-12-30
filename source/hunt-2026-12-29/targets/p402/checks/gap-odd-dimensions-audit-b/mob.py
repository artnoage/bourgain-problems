import numpy as np
rng = np.random.default_rng(402)
def randO(d, det=None):
    A = rng.normal(size=(d,d)); Q,R = np.linalg.qr(A); Q = Q*np.sign(np.diag(R))
    if det is not None and np.sign(np.linalg.det(Q)) != det: Q[:,0] = -Q[:,0]
    return Q
def J(v): return v/np.dot(v,v)
def Rv(v): return np.eye(len(v)) - 2*np.outer(v,v)/np.dot(v,v)
def vv(x): return np.concatenate([x,[np.dot(x,x),1.0]])
def D(x,h): return np.concatenate([h,[2*np.dot(x,h),0.0]])
def Bform(a,b): return a[-2]*b[-1]+a[-1]*b[-2]-2*np.dot(a[:-2],b[:-2])
def orth(A):  # orthonormal basis (columns) of the column space
    U,s,_ = np.linalg.svd(np.asarray(A,float), full_matrices=False); r = np.sum(s>1e-12*s[0]); return U[:,:r]
def dist_sub(A,B): # A,B orthonormal bases
    PA=A@A.T; PB=B@B.T; return np.linalg.norm(PA-PB,2)
def perp(A):
    U,s,_=np.linalg.svd(A,full_matrices=True); return U[:,A.shape[1]:]
def distv(w,A): return np.linalg.norm(w-A@(A.T@w))
class Mob:
    # gamma(x)=p+lam O J(x-q)
    def __init__(s,p,q,lam,O): s.p,s.q,s.lam,s.O=p,q,lam,O
    def __call__(s,x): return s.p+s.lam*s.O@J(x-s.q)
    def der(s,x): 
        u=x-s.q; return s.lam/np.dot(u,u)*s.O@Rv(u)
    def inv(s): return Mob(s.q,s.p,s.lam,s.O.T)
    def lift(s):
        # x-> x-q -> J -> lam O -> +p ; matrices on (x,s,t)
        d=len(s.p)
        def T(b):
            M=np.eye(d+2); M[:d,d+1]=b; M[d,:d]=2*b; M[d,d+1]=np.dot(b,b); return M
        S=np.zeros((d+2,d+2)); S[:d,:d]=s.O; S[d,d]=s.lam; S[d+1,d+1]=1/s.lam
        Jm=np.zeros((d+2,d+2)); Jm[:d,:d]=np.eye(d); Jm[d,d+1]=1; Jm[d+1,d]=1
        return T(s.p)@S@Jm@T(-s.q)
def mul(a,b):  # a after b, formulas (1.5)
    e=b.p-a.q
    return Mob(a(b.p), b.inv()(a.q), a.lam*b.lam/np.dot(e,e), a.O@Rv(e)@b.O)
def F(x,U): # U orthonormal basis columns d x k
    cols=[vv(x)]+[D(x,U[:,j]) for j in range(U.shape[1])]
    return orth(np.array(cols).T)
def Fplus(y,U,x):
    cols=[vv(y)]+[D(y,U[:,j]) for j in range(U.shape[1])]+[vv(x)]
    return orth(np.array(cols).T)
def dirL(L,x): # direction of L at x: kernel of B(v(x),.) in L, returned as basis of U
    d=len(x); vx=vv(x)
    G=np.zeros((d+2,d+2)); G[:d,:d]=-2*np.eye(d); G[d,d+1]=1; G[d+1,d]=1
    f=L.T@(G@vx); f/=np.linalg.norm(f)
    K=L@perp(f.reshape(-1,1))        # (p+1)-dim kernel, contains v(x)
    # write omega=t v(x)+D_x h : h=omega[:d]-t x, t=omega[-1]
    H=np.array([K[:d,j]-K[d+1,j]*x for j in range(K.shape[1])]).T
    U,s,_=np.linalg.svd(H,full_matrices=False)
    return U[:,:L.shape[1]-2], s

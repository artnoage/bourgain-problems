# Trees with linear conditions on the increments: both sides of (H) and all objects of Sections 2-4 (exact definitions).
import numpy as np, scipy.sparse as sp, itertools, sys
import cvxpy as cp
from scipy.optimize import linprog

class Tree:
    """children lists; node 0.. ; roots list"""
    def __init__(self, ch, roots):
        self.ch=ch; self.roots=roots; self.N=len(ch)
        self.par=[-1]*self.N
        for q,c in enumerate(ch):
            for a in c: self.par[a]=q
        # topological order from the roots
        o=list(roots); i=0
        while i<len(o):
            o+=ch[o[i]]; i+=1
        assert len(o)==self.N
        self.order=o
        self.leaves=[q for q in range(self.N) if not ch[q]]
        self.inner=[q for q in range(self.N) if ch[q]]
        self.L={}
        for q in reversed(o):
            self.L[q]=[q] if not ch[q] else sum((self.L[a] for a in ch[q]),[])

def random_tree(rng, depth, mmin=1, mmax=3, nroots=1, pstop=0.0):
    ch=[]; roots=[]
    def new():
        ch.append([]); return len(ch)-1
    level=[]
    for _ in range(nroots):
        r=new(); roots.append(r); level.append(r)
    for d in range(depth):
        nxt=[]
        for q in level:
            if d>0 and rng.random()<pstop: continue
            m=rng.integers(mmin,mmax+1)
            for _ in range(m):
                a=new(); ch[q].append(a); nxt.append(a)
        level=nxt
    return Tree(ch,roots)

def random_W(rng,T,kind='generic'):
    W={}
    for q in T.inner:
        m=len(T.ch[q])
        k=kind
        if k=='mixed': k=rng.choice(['generic','zero','full','mart','pos','partial'])
        if k=='generic':
            d=rng.integers(0,m+1); W[q]=rng.normal(size=(m,d))
        elif k=='zero': W[q]=np.zeros((m,0))
        elif k=='full': W[q]=np.eye(m)
        elif k=='mart':
            p=rng.dirichlet(np.ones(m)*0.5)+1e-3; p/=p.sum()
            # kernel of p
            u,s,vt=np.linalg.svd(p.reshape(1,-1)); W[q]=vt[1:].T
        elif k=='pos':   # contains a strictly positive vector: not of martingale type
            d=rng.integers(1,m+1); W[q]=np.column_stack([rng.uniform(.2,1,m)]+[rng.normal(size=m) for _ in range(d-1)])
        elif k=='partial':
            p=rng.dirichlet(np.ones(m))+1e-3; u,s,vt=np.linalg.svd(p.reshape(1,-1)); K=vt[1:].T
            d=rng.integers(0,m); W[q]=K@rng.normal(size=(m-1,d)) if m>1 else np.zeros((m,0))
    return W

def add_extra_leaves(T,W):
    """reduction 1.2: Q* for every inner node; W -> (w,0)."""
    ch=[list(c) for c in T.ch]; W2={}
    star={}
    for q in T.inner:
        ch.append([]); a=len(ch)-1; ch[q].append(a); star[q]=a
        W2[q]=np.vstack([W[q],np.zeros((1,W[q].shape[1]))])
    return Tree(ch,list(T.roots)),W2,star

def basis(T,W):
    """matrix B (N x dim X), columns = parameters (root values, coefficients in W_Q)"""
    cols=[]; 
    n=len(T.roots)+sum(W[q].shape[1] for q in T.inner)
    B=np.zeros((T.N,n)); k=0
    for r in T.roots: B[r,k]=1; k+=1
    idx={}
    for q in T.inner:
        idx[q]=k; k+=W[q].shape[1]
    for q in T.order:
        if T.ch[q]:
            for j,a in enumerate(T.ch[q]):
                B[a]=B[q]; d=W[q].shape[1]
                B[a,idx[q]:idx[q]+d]+=W[q][j]
    # orthonormal columns
    u,s,vt=np.linalg.svd(B,full_matrices=False)
    r=np.sum(s>1e-10*s[0]); return u[:,:r]

def lhs(B,y):
    """sup sum <f_i,y_i>, |f(Q)|<=1 ; y: N x n. returns value,f"""
    n=y.shape[1]; Z=cp.Variable((B.shape[1],n))
    F=B@Z
    pr=cp.Problem(cp.Maximize(cp.sum(cp.multiply(B.T@y,Z))),[cp.norm(F,2,axis=1)<=1])
    pr.solve(solver=cp.CLARABEL,tol_gap_abs=1e-10,tol_gap_rel=1e-10,tol_feas=1e-10)
    return pr.value,B@Z.value

def qnorm(B,z):
    """norm in X_* of the functional z (vector on nodes): LP; returns value and optimal x"""
    c=-(B.T@z); sc=np.max(np.abs(c))
    if sc<1e-12: return 0.0,np.zeros(B.shape[0])
    c=c/sc; c[np.abs(c)<1e-13]=0
    A=np.vstack([B,-B]); b=np.ones(2*B.shape[0])
    for me in ['highs','highs-ds','highs-ipm']:
        r=linprog(c,A_ub=A,b_ub=b,bounds=(None,None),method=me)
        if r.status==0: break
    assert r.status==0,(r.status,r.message)
    return -r.fun*sc,B@r.x

def signs(n):
    return np.array(list(itertools.product([-1,1],repeat=n)),float)

def rhs_signs(B,y):
    S=signs(y.shape[1]); S=S[S[:,0]>0]
    return np.mean([qnorm(B,y@s)[0] for s in S])

def rhs_gauss2(B,y,K=400):
    th=(np.arange(K)+.5)*np.pi/K
    return np.sqrt(np.pi/2)*np.mean([qnorm(B,y@np.array([np.cos(t),np.sin(t)]))[0] for t in th])

def best_rep(B,f):
    """min max_xi ||x_xi|| s.t. E xi_i x_xi=f_i (Corollary 1(c)); returns value and dual y (N x n) normalised E||sum xi y||<=1"""
    n=f.shape[1]; S=signs(n); S=S[S[:,0]>0]; m=len(S)
    X=[cp.Variable(B.shape[1]) for _ in range(m)]
    t=cp.Variable()
    XX=cp.vstack([B@x for x in X])           # m x N
    con=[XX<=t,XX>=-t]
    G=B.T@f                                   # coordinates of f (B orthonormal)
    CC=cp.vstack(X)
    eq=(S.T@CC)/m==G.T
    pr=cp.Problem(cp.Minimize(t),con+[eq]); pr.solve(solver=cp.CLARABEL)
    D=eq.dual_value                           # n x dimX
    y=(B@D.T)
    return pr.value,-y

if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    # sanity: Remark 4 example
    for n in [1,2,3,4,5]:
        E=signs(n); m=len(E)
        T=Tree([list(range(1,m+1))]+[[] for _ in range(m)],[0]); W={0:E}
        B=basis(T,W)
        # unit vectors of l_inf^{n+1}: functionals t, a_1..a_n : t = x(root); a_i = mean over eps of eps_i (x(eps)-x(root))
        Y=np.zeros((T.N,n+1)); Y[0,0]=1
        for i in range(n): Y[1:,i+1]=E[:,i]/m
        nr=[qnorm(B,Y[:,i])[0] for i in range(n+1)]
        L,_=lhs(B,Y); R=rhs_signs(B,Y)
        print('Remark4 n',n,'dim X',B.shape[1],'norms',np.round(nr,6),'(H) lhs %.6f'%L,'rhs(signs) %.6f'%R,'ratio %.6f'%(L/R),'sqrt(n+1) %.6f'%np.sqrt(n+1))

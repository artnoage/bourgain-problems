# (A) maximise |c|_2/(N^{1/2}(1+3b_*||L^{-1}||)max|a|) over V,b (must be <=1);  (B) degree of Res_lambda(q, q_v+theta q_lambda) for exact pencils
import numpy as np, sympy as sp, itertools, sys
from scipy.optimize import minimize
rng=np.random.default_rng(9)
def ratio(V,b):
    N=len(V); J=np.diag(V)+np.diag(b,1)+np.diag(b,-1); w,U=np.linalg.eigh(J); A=U**2  # A[x,i]
    pts=[(a,c) for a in range(1,N+1) for c in range(1,a)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts); L=np.zeros((n,n))
    for (a,c),i in idx.items():
        L[i,i]=V[a-1]-V[c-1]
        if (a+1,c) in idx: j=idx[(a+1,c)]; L[i,j]=L[j,i]=b[a-1]
        if (a,c+1) in idx: j=idx[(a,c+1)]; L[i,j]=L[j,i]=-b[c-1]
    inv=1/np.abs(np.linalg.eigvalsh(L)).min()
    # sup over c of |c|_2/max|Ac| = sup over |y|_inf<=1 of |A^{-1}y|_2, attained at a vertex y in {-1,1}^N
    Ai=np.linalg.inv(A); best=max(np.linalg.norm(Ai@np.array(y)) for y in itertools.product((-1.,1.),repeat=N) if y[0]==1.)
    bs=max(1.0,np.abs(b).max())
    return best/(np.sqrt(N)*(1+3*bs*inv))
for N in (2,3,4,5,6):
    top=0
    for t in range(60 if N<6 else 20):
        def f(z):
            V=z[:N]*3; b=np.tanh(z[N:])+1e-9
            try: return -ratio(V,b)
            except np.linalg.LinAlgError: return 0
        z0=rng.normal(size=2*N-1)*rng.choice([.05,.3,1,2]); r=minimize(f,z0,method='Nelder-Mead',options=dict(maxiter=3000,maxfev=3000,xatol=1e-6,fatol=1e-9))
        top=max(top,-r.fun)
    print('N=%d: sup of LHS/RHS of (1.3) found by optimisation: %.4f (must be <=1)'%(N,top),flush=True)
v,l=sp.symbols('v l')
import random; random.seed(3)
for n in (2,3,4,5):
    for t in range(3):
        A=sp.Matrix(n,n,lambda i,j:0); B=sp.Matrix(n,n,lambda i,j:0)
        for i in range(n):
            for j in range(i,n):
                A[i,j]=A[j,i]=random.randint(-4,4); B[i,j]=B[j,i]=random.randint(-3,3)
        q=sp.expand((l*sp.eye(n)-A-v*B).det(method='berkowitz')); th=sp.Rational(random.randint(1,9),7)
        R=sp.Poly(sp.resultant(q,sp.expand(sp.diff(q,v)+th*sp.diff(q,l)),l),v)
        real=len(sp.real_roots(R)) if not R.is_zero else None
        print('n=%d total degree of q=%d  degree of R=%d (<= n(n-1)=%d)  real zeros of R: %s'%(n,sp.Poly(q,v,l).total_degree(),R.degree(),n*(n-1),real),flush=True)

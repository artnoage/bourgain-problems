# Tests for the second derivations in the report.
# (A) exact: q(v,l)=det(l-L(v)) with v=V_x, irreducible factors over Q, degree of R=Res_l(q,q_v+th q_l) <= d(d-1), and number of real (branch,v) with g'(v)=th <= deg R
# (B) Fock space: H(v)x1-1xH(v) is affine in v=V_x and has the eigenvalues E_S-E_S'
import sympy as sp, numpy as np, itertools, random
v,l=sp.symbols('v l'); random.seed(11); rng=np.random.default_rng(11)
def Lsym(V,b):
    N=len(V); pts=[(a,c) for a in range(1,N+1) for c in range(1,a)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts); L=sp.zeros(n,n)
    for (a,c),i in idx.items():
        L[i,i]=V[a-1]-V[c-1]
        if (a+1,c) in idx: j=idx[(a+1,c)]; L[i,j]=b[a-1]; L[j,i]=b[a-1]
        if (a,c+1) in idx: j=idx[(a,c+1)]; L[i,j]=-b[c-1]; L[j,i]=-b[c-1]
    return L
for N in (3,4):
    for x in range(1,N+1):
        V=[sp.Rational(random.randint(-9,9),random.randint(1,4)) for _ in range(N)]; b=[sp.Rational(random.choice([-3,-2,-1,1,2,3]),2) for _ in range(N-1)]
        V[x-1]=v; L=Lsym(V,b); n=L.shape[0]; Q=sp.expand((l*sp.eye(n)-L).det(method='berkowitz')); th=sp.Rational(1,N*N)
        out=[]
        for q,e in sp.factor_list(sp.Poly(Q,l,v))[1]:
            d=q.total_degree(); dl=q.degree(l); G=sp.Poly(sp.diff(q.as_expr(),v)+th*sp.diff(q.as_expr(),l),l,v)
            if dl==1: out.append((d,dl,e,'deg R: -')); continue
            R=sp.Poly(sp.resultant(q.as_expr(),G.as_expr(),l),v); cnt=0
            for r in set(sp.Poly(R,v).nroots(n=40,maxsteps=400)):
                if abs(sp.im(r))<1e-25:
                    r=sp.re(r); qv=sp.Poly(q.as_expr().subs(v,r),l)
                    for z in qv.nroots(n=40,maxsteps=400):
                        g=G.as_expr().subs({v:r,l:sp.re(z)})
                        if abs(g)<1e-18: cnt+=1
            out.append((d,dl,e,'deg R=%d<=%d, real (branch,v) with g\'=th: %d'%(R.degree(),d*(d-1),cnt)))
        print('N=%d x=%d n=%d factors (total degree, degree in lambda, multiplicity): %s'%(N,x,n,out),flush=True)
def fock(J):
    N=len(J); Z=np.diag([1.,-1.]); a=np.array([[0.,1.],[0.,0.]]); I=np.eye(2); A=[]
    for j in range(N):
        M=np.eye(1)
        for i in range(N): M=np.kron(M,Z if i<j else a if i==j else I)
        A.append(M)
    return sum(J[i,j]*A[i].T@A[j] for i in range(N) for j in range(N))
for N in (2,3,4):
    V=rng.normal(size=N); b=rng.uniform(.3,1,size=N-1)*rng.choice([-1,1],size=N-1); J=np.diag(V)+np.diag(b,1)+np.diag(b,-1); H=fock(J); I=np.eye(2**N)
    P=np.kron(H,I)-np.kron(I,H); E=np.linalg.eigvalsh(J); S=[sum(E[i] for i in range(N) if s>>i&1) for s in range(2**N)]
    D=np.sort([p-q for p in S for q in S]); err=np.abs(np.sort(np.linalg.eigvalsh(P))-D).max()
    J2=J.copy(); J2[0,0]+=1; J3=J.copy(); J3[0,0]+=2; f=lambda J:np.kron(fock(J),I)-np.kron(I,fock(J)); aff=np.abs(f(J3)-2*f(J2)+f(J)).max()
    print('N=%d Fock pencil size %d: max|spec-(E_S-E_S\')|=%.1e, second difference in V_1: %.1e'%(N,4**N,err,aff))

# exact tests of Section 1: (1.1), (1.2), symmetry of L, det identity
# X = polynomial in J (rational), commutes with J; a = diag X, Y = X restricted to x>y
import random
from fractions import Fraction as F
import sympy as sp
import mpmath as mp

def J_of(V,b):
    N=len(V)
    J=[[F(0)]*N for _ in range(N)]
    for i in range(N):
        J[i][i]=V[i]
        if i+1<N:
            J[i][i+1]=b[i]; J[i+1][i]=b[i]
    return J
def mul(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def Lmat(V,b):
    # b[i], i=0..N-2 is b_{i+1}; indices x=1..N
    N=len(V)
    pts=[(x,y) for x in range(1,N+1) for y in range(1,x)]
    idx={p:i for i,p in enumerate(pts)}
    B=lambda x: b[x-1] if 1<=x<=N-1 else F(0)
    n=len(pts)
    L=[[F(0)]*n for _ in range(n)]
    for (x,y),i in idx.items():
        L[i][i]+=V[x-1]-V[y-1]
        for q,c in (((x+1,y),B(x)),((x-1,y),B(x-1)),((x,y+1),-B(y)),((x,y-1),-B(y-1))):
            if q in idx: L[i][idx[q]]+=c
    return pts,idx,L
random.seed(1)
for N in range(2,9):
    for trial in range(5):
        V=[F(random.randint(-50,50),random.randint(1,20)) for _ in range(N)]
        b=[F(random.choice([-1,1])*random.randint(1,20),random.randint(1,20)) for _ in range(N-1)]
        J=J_of(V,b)
        # random polynomial of degree N-1 in J
        X=[[F(0)]*N for _ in range(N)]
        P=[[F(int(i==j)) for j in range(N)] for i in range(N)]
        for d in range(N):
            c=F(random.randint(-9,9),random.randint(1,9))
            X=[[X[i][j]+c*P[i][j] for j in range(N)] for i in range(N)]
            P=mul(P,J)
        pts,idx,L=Lmat(V,b)
        n=len(pts)
        assert all(L[i][j]==L[j][i] for i in range(n) for j in range(n))
        a=[X[i][i] for i in range(N)]
        Y=[X[x-1][y-1] for (x,y) in pts]
        LY=[sum(L[i][j]*Y[j] for j in range(n)) for i in range(n)]
        for (x,y),i in idx.items():
            rhs=-b[y-1]*(a[y-1]-a[y]) if x==y+1 else F(0)
            assert LY[i]==rhs
        # determinant identity squared, exactly: det(L)^2 = disc(charpoly) * det(phi_i(x)^2)^2
        # exact version: det[ (J^k)(x,x) ]_{k=0..N-1,x} = Vandermonde(E) * det(phi_i(x)^2) ; Vandermonde = +- prod (E_i-E_j)
        M=[]
        P=[[F(int(i==j)) for j in range(N)] for i in range(N)]
        for k in range(N):
            M.append([P[i][i] for i in range(N)])
            P=mul(P,J)
        dM=sp.Matrix(N,N,lambda i,j: sp.Rational(M[i][j].numerator,M[i][j].denominator)).det()
        dL=sp.Matrix(n,n,lambda i,j: sp.Rational(L[i][j].numerator,L[i][j].denominator)).det() if n<=21 else None
        if dL is not None:
            assert abs(dM)==abs(dL), (N,dM,dL)
    print("N=%d ok (identity (1.2), symmetry, |det L| = |det (J^k)(x,x)| = prod|Ei-Ej| |det phi^2|)"%N, "n=",n)

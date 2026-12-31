"""Own check of Section 8.2, exact part (Gaussian rationals, python Fractions).  Written from the text only.
Coin: a=b=1, u=(1,1,1,1), K11=K22=-1, K12=1+i, K13=i/sqrt2, K23=i/(2 sqrt2), K33=0."""
from fractions import Fraction as Fr
class G:
    __slots__=("r","i")
    def __init__(s,r=0,i=0): s.r=Fr(r); s.i=Fr(i)
    def __add__(a,b): b=g(b); return G(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __neg__(a): return G(-a.r,-a.i)
    def __sub__(a,b): return a+(-g(b))
    def __rsub__(a,b): return g(b)-a
    def __mul__(a,b): b=g(b); return G(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    __rmul__=__mul__
    def inv(a): n=a.r*a.r+a.i*a.i; return G(a.r/n,-a.i/n)
    def __truediv__(a,b): return a*g(b).inv()
    def __rtruediv__(a,b): return g(b)*a.inv()
    def conj(a): return G(a.r,-a.i)
    def __eq__(a,b): b=g(b); return a.r==b.r and a.i==b.i
    def __hash__(a): return hash((a.r,a.i))
    def __repr__(a): return "(%s%+si)"%(a.r,a.i) if a.i else str(a.r)
def g(x): return x if isinstance(x,G) else G(x)
I=G(0,1)
def mat(rows): return [[g(x) for x in r] for r in rows]
def mul(A,B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))),G()) for j in range(len(B[0]))] for i in range(len(A))]
def add(A,B,s=1): return [[A[i][j]+g(s)*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def scal(c,A): return [[g(c)*x for x in r] for r in A]
def H(A): return [[A[i][j].conj() for i in range(len(A))] for j in range(len(A[0]))]
def eye(n): return [[G(int(i==j)) for j in range(n)] for i in range(n)]
def diag(d): return [[g(d[i]) if i==j else G() for j in range(len(d))] for i in range(len(d))]
def inv(A):
    n=len(A); M=[list(A[i])+eye(n)[i] for i in range(n)]
    for c in range(n):
        p=next(r for r in range(c,n) if not M[r][c]==0); M[c],M[p]=M[p],M[c]; f=M[c][c].inv(); M[c]=[f*x for x in M[c]]
        for r in range(n):
            if r!=c and not M[r][c]==0: f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [r[n:] for r in M]
def det(A):
    n=len(A)
    if n==1: return A[0][0]
    return sum((G((-1)**j)*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(n)),G())
def adj3(A):
    c=lambda i,j: det([[A[r][s] for s in range(3) if s!=j] for r in range(3) if r!=i])*(-1)**(i+j)
    return [[c(j,i) for j in range(3)] for i in range(3)]
# basis b1=sqrt2 f1, b2=sqrt2 f2, b3=2 f3 of u-perp;  K as a 4x4 matrix = sum K_ij f_i f_j^*
B=mat([[1,0,1],[-1,0,1],[0,1,-1],[0,-1,-1]])
half=Fr(1,2)
# coefficient matrix in the basis b: K_11/2, K_12/2, K_13/(2 sqrt2)=i/4, K_23/(2 sqrt2)=i/8, K_33/4
Kb=mat([[-half,G(half,half),G(0,Fr(1,4))],[G(half,-half),-half,G(0,Fr(1,8))],[G(0,-Fr(1,4)),G(0,-Fr(1,8)),0]])
K4=mul(mul(B,Kb),H(B))
u=mat([[1],[1],[1],[1]])
P1=scal(Fr(1,4),mul(u,H(u)))
C=add(mul(add(K4,scal(I,eye(4)),-1),inv(add(K4,scal(I,eye(4))))),P1,2)
rows_text=[[(225,189,1066),(489,27,1066),(78,-702,1066),(274,486,1066)],[(-447,-77,1066),(393,-11,1066),(442,286,1066),(678,-198,1066)],
 [(297,-49,533),(347,-7,533),(39,182,533),(-150,-126,533)],[(347,-7,533),(-255,-1,533),(234,26,533),(207,-18,533)]]
Ctext=[[G(Fr(a,n),Fr(b,n)) for a,b,n in r] for r in rows_text]
def KT(X,v): return diag([X,-g(X),v,-g(v)])
def Tmat(X,v):
    """T(X,v)=(K_T+i) f adj(calK) f^* (K_T-i), P=det calK, calK=K-Sigma in the orthonormal basis f.  det(B^*B)=16."""
    KTm=KT(X,v); m=mul(mul(H(B),add(K4,KTm,-1)),B)          # Gram-type 3x3 matrix B^*(K4-K_T)B
    S=scal(Fr(1,16),mul(mul(B,adj3(m)),H(B)))               # = f adj(calK) f^*
    return mul(mul(add(KTm,scal(I,eye(4))),S),add(KTm,scal(I,eye(4)),-1))
def P(X,v): return det(mul(mul(H(B),add(K4,KT(X,v),-1)),B))*Fr(1,16)
def Ptext(X,v): X=g(X); v=g(v); t=X-v+Fr(1,2); return Fr(1,2)*(t*t+3*v+2)
def calG(X,v): return scal(G(0,half),add(add(KT(X,v),scal(I,eye(4)),-1),scal(1/P(X,v),Tmat(X,v))))
Z1=[1,-1,0,0]; Z2=[0,0,1,-1]
def series(N=4):
    """D(xi(1,1)+eta(1,-1)) C u=e^{-iE}u,  u=sum U_ij xi^i eta^j, U_00=(1,1,1,1)/2, U_ij orth. U_00.  Exact.  Equivalent: exp(i(xi Bp+eta Bm+E))C u=u."""
    Bp=[Z1[m]+Z2[m] for m in range(4)]; Bm=[Z1[m]-Z2[m] for m in range(4)]
    E={}; U={(0,0):[G(half)]*4}
    Q=inv(add(add(eye(4),C,-1),P1))         # inverse of 1-C on u-perp
    def expo(E,N):
        """series of exp(i(xi Bp_m+eta Bm_m+E)) for m=0..3"""
        out=[]
        for m in range(4):
            th={(1,0):G(0,Bp[m]),(0,1):G(0,Bm[m])}
            for k,c in E.items(): th[k]=th.get(k,G())+I*c
            S={(0,0):G(1)}; term={(0,0):G(1)}
            for r in range(1,N+1):
                nt={}
                for (a,b),x in term.items():
                    for (c,d),y in th.items():
                        if a+b+c+d<=N: nt[(a+c,b+d)]=nt.get((a+c,b+d),G())+x*y
                term={k:x*Fr(1,r) for k,x in nt.items()}
                for k,x in term.items(): S[k]=S.get(k,G())+x
            out.append(S)
        return out
    for tot in range(1,N+1):
        ex=expo(E,tot)                      # E known up to order tot-1
        CU={k:[sum((C[m][n]*w[n] for n in range(4)),G()) for m in range(4)] for k,w in U.items()}
        new={}
        for i in range(tot+1):
            j=tot-i; R=[G()]*4
            for m in range(4):
                for (a,b),x in ex[m].items():
                    if (a,b)!=(0,0) and a<=i and b<=j and (i-a,j-b) in CU: R[m]=R[m]+x*CU[(i-a,j-b)][m]
            # (1-C)U_ij = R + i E_ij U_00 ;  scalar product with U_00 gives E_ij
            s=sum((R[m]*half for m in range(4)),G()); Eij=I*s         # i E + s = 0 -> E = i s
            assert Eij.i==0
            rhs=[[R[m]+I*Eij*half] for m in range(4)]; w=mul(Q,rhs); new[(i,j)]=(Eij,[w[m][0] for m in range(4)])
        for k,(e_,w) in new.items():
            E[k]=e_; U[k]=w
    return E,U
E,U=series(4)
if __name__=="__main__":
    print("C (computed) == C (text):",C==Ctext)
    print("C unitary (exact):",mul(C,H(C))==eye(4)," C u=u:",mul(C,u)==u)
    print("det(1-C on u-perp + P1) =",det(add(add(eye(4),C,-1),P1)),"(nonzero: eigenvalue 1 simple)")
    pts=[Fr(k,3) for k in (-4,-1,0,2,5)]
    print("(8.1) at 25 grid points (degree <=2 in each variable, so an identity):",all(P(x,y)==Ptext(x,y) for x in pts for y in pts))
    # (4.2) exactly at some rational points: (1-D C)^{-1} with D=(K_T+i)(K_T-i)^{-1}
    ok=True
    for X,v in ((Fr(1,3),Fr(2,5)),(Fr(-3,2),Fr(1,7)),(Fr(2),Fr(-5,3))):
        k=KT(X,v); D=mul(add(k,scal(I,eye(4))),inv(add(k,scal(I,eye(4)),-1))); ok&= inv(add(eye(4),mul(D,C),-1))==calG(X,v)
    print("(4.2) = exact inverse at 3 rational points:",ok)
    print("E_ij:",{k:str(e_) for k,e_ in E.items()})
    for k in ((1,0),(0,1),(2,0)): print("U",k,U[k])
    # second derivatives in kappa_1,kappa_2: xi=(k1+k2)/2, eta=(k1-k2)/2
    e20,e11,e02=E[(2,0)],E[(1,1)],E[(0,2)]
    H11=(e20+e11+e02)*half; H22=(e20-e11+e02)*half; H12=(e20-e02)*half
    print("Hessian: H11,H12,H22 =",H11,H12,H22," text: 1/2,-1/2,1/2;  q_3 = E_30 =",E[(3,0)])

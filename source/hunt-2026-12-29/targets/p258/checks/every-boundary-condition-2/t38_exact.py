# Exact (symbolic) check of the matrix identities in the proof of Proposition 3.8
import sympy as sp
E,l,w=sp.symbols('E lambda w')
A=lambda v: sp.Matrix([[E-v,-1],[1,0]])
N=sp.Matrix([[1,0],[-l,1]]); Np=sp.Matrix([[1,l],[0,1]])
S=sp.Matrix([[1,0],[-(E-l),1]])
z=sp.zeros(2)
print('A(l)N=A(0):',sp.simplify(A(l)*N-A(0))==z)
print('SNS^-1=N :',sp.simplify(S*N*S.inv()-N)==z)
print("S A(l)^-1 N A(l) S^-1 = N':",sp.simplify(S*A(l).inv()*N*A(l)*S.inv()-Np)==z)
# complete check of M(i)=M°(i)U(Y) on a word
import random
random.seed(1)
for trial in range(3):
    L=7; eta=[random.randint(0,1) for _ in range(L)]
    for Y in range(L):
        M0=sp.eye(2);M=sp.eye(2);P=None
        for j in range(L):
            if j==Y: P=M0
            M0=A(l*eta[j])*M0
            M=A(0 if j==Y else l*eta[j])*M
        U=P.inv()*N*P if eta[Y]==1 else sp.eye(2)
        assert sp.simplify(M-M0*U)==z
print('M(i)=M°(i)U(Y): ok on 3 random words of length 7, all Y')
# determinants: entries of M_w and the two-term identity of (E3)
x=sp.symbols('x1:7'); zz=sp.symbols('z')
def D(ws):
    n=len(ws)
    if n==0: return sp.Integer(1)
    H=sp.zeros(n)
    for i in range(n):
        H[i,i]=ws[i]
        if i+1<n: H[i,i+1]=H[i+1,i]=1
    return (zz*sp.eye(n)-H).det(method='berkowitz')
for n in (1,2,3,4):
    M=sp.eye(2)
    for v in x[:n]: M=sp.Matrix([[zz-v,-1],[1,0]])*M
    W=list(x[:n])
    T=sp.Matrix([[D(W),-D(W[1:])],[D(W[:-1]),-(D(W[1:-1]) if n>1 else 0)]])
    assert sp.expand(M-T)==z
print('entries of M_w = +-D_w, +-D_w\' : ok for n=1..4')
for (n,m) in ((2,2),(3,2)):
    W=list(x[:n+m]); H=sp.zeros(n+m)
    for i in range(n+m):
        H[i,i]=W[i]
        if i+1<n+m: H[i,i+1]=H[i+1,i]=1
    G=(zz*sp.eye(n+m)-H).inv(method='ADJ')
    a,b=n-1,n
    lhs=D(W[:n])*D(W[n:])/D(W); rhs=(1+G[a,b])*(1+G[b,a])-G[a,a]*G[b,b]
    assert sp.simplify(lhs-rhs)==0
print('D_w1 D_w2/D_w=(1+g12)(1+g21)-g11 g22: ok for (2,2),(3,2)')

# Second derivation in the report (5.3): A(l)^-1 {A(l)A(l), A(l)A(0), A(0)A(l)} A(l)^-1 = {1, N', N} for every E
import sympy as sp
E,l=sp.symbols('E l'); A=lambda v: sp.Matrix([[E-v,-1],[1,0]]); Nm=sp.Matrix([[1,0],[-l,1]]); Np=sp.Matrix([[1,l],[0,1]]); Ai=A(l).inv()
z=lambda M: sp.simplify(M)==sp.zeros(2)
print("A^-1 A(l)A(l) A^-1 = 1:",z(Ai*A(l)*A(l)*Ai-sp.eye(2))," A^-1 A(l)A(0) A^-1 = N':",z(Ai*A(l)*A(0)*Ai-Np)," A^-1 A(0)A(l) A^-1 = N:",z(Ai*A(0)*A(l)*Ai-Nm))

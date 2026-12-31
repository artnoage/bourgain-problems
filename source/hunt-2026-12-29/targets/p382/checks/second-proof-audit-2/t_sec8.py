# Section 8 tests: identity (8.2) with sign cocycle and a non-trivial unitary representation; residue; counting constant
import numpy as np, itertools
from ps import *
rng=np.random.default_rng(1)
A=lambda x: np.exp(0.3*x)+1j*np.sin(x); B=lambda x: np.cos(0.7*x)+0.2*x+1j*0.1*x**2
def words(nmax):
    W=[[(np.eye(2),())]]
    for m in range(nmax):
        W.append([(M@G[i],w+(i,)) for M,w in W[-1] for i in range(4) if not w or i!=bar(w[-1])])
    return W
W=words(9)
# (i) Z_n(delta) -> mu(A) conj(mu(B)) / mu(h0) (untwisted)
muA=(A(X)*mu).sum(); muB=(B(X)*mu).sum()
print("target", muA*np.conj(muB)/muh0)
for m in range(1,10):
    Ms=np.array([M for M,w in W[m]]); c=Ms[:,1,0]
    print(m,(np.abs(c)**(-2*delta)*A(Ms[:,0,0]/c)*np.conj(B(-Ms[:,1,1]/c))).sum())
# (ii) identity (8.2), theta=1, s complex, rho = random unitary 3-dim representation of the free group
def unitary():
    q,r=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); return q
u=[unitary(),unitary()]; R=[u[0],u[1],u[0].conj().T,u[1].conj().T]
def rho(w):
    P=np.eye(3,dtype=complex)
    for i in w: P=P@R[i]
    return P
vA=lambda x: np.array([np.exp(0.2*x),np.sin(x)+1j,x**2/10]); vB=lambda x: np.array([x/3,1j*np.cos(x),1.+0*x])
s=0.31+2.7j; nn=5
def eps(M,x): return np.sign(M[1,0]*x+M[1,1])
def Ln(k,x,j):          # (L_s^k A)(x), x in I_j, by the word formula (3.1)
    S=np.zeros(3,dtype=complex)
    for M,w in W[k]:
        if w and w[-1]==bar(j): continue
        S+= J(M,x)**s*eps(M,x)*(rho(w).conj().T@vA(mob(M,x))) if w else vA(x)
    return S
def Lrec(k,x,j):        # by iterating the operator itself
    if k==0: return vA(x).astype(complex)
    S=np.zeros(3,dtype=complex)
    for i in range(4):
        if i==bar(j): continue
        S+=J(G[i],x)**s*eps(G[i],x)*(R[i].conj().T@Lrec(k-1,mob(G[i],x),i))
    return S
print("L^3 by words / by iteration:", np.abs(Ln(3,1.7,0)-Lrec(3,1.7,0)).max())
def ip(a,b): return (a*np.conj(b)).sum()
lhs=0
for M,w in W[nn]:
    c=M[1,0]; lhs+=np.sign(c)*abs(c)**(-2*s)*ip(rho(w).conj().T@vA(M[0,0]/c),vB(-M[1,1]/c))
rhs=0
for m in range(1,nn+1):
    for M,v in W[m]:
        c=M[1,0]; b=vB(-M[1,1]/c)
        if m>1:
            Mm=inv(G[v[0]])@M; b=b-vB(-Mm[1,1]/Mm[1,0])
        rhs+=np.sign(c)*abs(c)**(-2*s)*ip(rho(v).conj().T@Ln(nn-m,M[0,0]/c,v[0]),b)
print("(8.2):",lhs,rhs,abs(lhs-rhs))

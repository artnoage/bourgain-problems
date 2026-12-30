"""Exact certificate: a unitary coin with entries in Q(i) for which Disc(w)/w^4 has degree 16 and 16 different zeros (discriminant non-zero modulo a prime p = 1 mod 4).
C = (1-iH)(1+iH)^{-1}, H Hermitian with small Gaussian integers.  All arithmetic mod p with I^2=-1 (ring homomorphism Z[i][1/N] -> F_p)."""
import itertools, sys
from fractions import Fraction as Fr
p=2**61-1
# need p = 1 mod 4
def isprime(n):
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%a==0: return n==a
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
p=10**12+1
while not (p%4==1 and isprime(p)): p+=1
for a in range(2,50):
    I=pow(a,(p-1)//4,p)
    if I*I%p==p-1: break
inv=lambda a:pow(a,p-2,p)
H=[[1,(1,1),(2,0),(0,1)],[None,-2,(0,-1),(1,2)],[None,None,3,(1,0)],[None,None,None,-1]]
def g(z): return z%p if isinstance(z,int) else (z[0]+z[1]*I)%p
def gc(z): return z%p if isinstance(z,int) else (z[0]-z[1]*I)%p
Hm=[[g(H[i][j]) if j>=i else gc(H[j][i]) for j in range(4)] for i in range(4)]
def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(4))%p for j in range(4)] for i in range(4)]
def matinv(A):
    n=4; M=[r[:]+[int(i==j) for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        q=next(r for r in range(c,n) if M[r][c]); M[c],M[q]=M[q],M[c]; iv=inv(M[c][c]); M[c]=[x*iv%p for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]: f=M[r][c]; M[r]=[(x-f*y)%p for x,y in zip(M[r],M[c])]
    return [r[n:] for r in M]
E=[[int(i==j) for j in range(4)] for i in range(4)]
A=[[(E[i][j]-I*Hm[i][j])%p for j in range(4)] for i in range(4)]; B=[[(E[i][j]+I*Hm[i][j])%p for j in range(4)] for i in range(4)]
C=matmul(A,matinv(B))
def det(M):
    n=len(M)
    if n==0: return 1
    if n==1: return M[0][0]%p
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n))%p
# q(X,Y,w)=XY p_C, d=(wX,1/X,wY,1/Y): coefficient array [a][b][l] of X^a Y^b w^l
q=[[[0]*3 for _ in range(3)] for _ in range(3)]
for k in range(5):
    for S in itertools.combinations(range(4),k):
        m=(-1)**k*det([[C[i][j] for j in S] for i in S]); a=1+(0 in S)-(1 in S); b=1+(2 in S)-(3 in S); l=(0 in S)+(2 in S)
        q[a][b][l]=(q[a][b][l]+m)%p
def padd(*L):
    n=max(map(len,L)); return [sum(x[i] for x in L if i<len(x))%p for i in range(n)]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def ps(c,a): return [c*x%p for x in a]
D=[[0] for _ in range(5)]
for a in range(3):
    for b in range(3): D[a+b]=padd(D[a+b],pmul(q[a][1],q[b][1]),ps(-4,pmul(q[a][2],q[b][0])))
e,d,c,b,a=D
II=padd(ps(12,pmul(a,e)),ps(-3,pmul(b,d)),pmul(c,c))
JJ=padd(ps(72,pmul(pmul(a,c),e)),ps(9,pmul(pmul(b,c),d)),ps(-27,pmul(a,pmul(d,d))),ps(-27,pmul(e,pmul(b,b))),ps(-2,pmul(c,pmul(c,c))))
P=padd(ps(4,pmul(II,pmul(II,II))),ps(-1,pmul(JJ,JJ)))
while P and P[-1]==0: P.pop()
v=next(i for i,x in enumerate(P) if x); print('order at 0:',v,' degree:',len(P)-1); P=P[v:]
def pmod(a,b):
    a=a[:]; ib=inv(b[-1])
    while len(a)>=len(b):
        f=a[-1]*ib%p
        for i in range(len(b)): a[len(a)-len(b)+i]=(a[len(a)-len(b)+i]-f*b[i])%p
        while a and a[-1]==0: a.pop()
    return a
u,vv=P,[i*x%p for i,x in enumerate(P)][1:]
while vv: u,vv=vv,pmod(u,vv)
print('p =',p,' degree of Disc/w^4:',len(P)-1,' degree of gcd with the derivative:',len(u)-1)
# check unitarity over Q(i) independently (floats) and list the levels
import numpy as np
Hf=np.array([[complex(*(H[i][j] if isinstance(H[i][j],tuple) else (H[i][j],0))) if j>=i else complex(*(H[j][i] if isinstance(H[j][i],tuple) else (H[j][i],0))).conjugate() for j in range(4)] for i in range(4)])
Cf=(np.eye(4)-1j*Hf)@np.linalg.inv(np.eye(4)+1j*Hf); print('unitary defect',abs(Cf@Cf.conj().T-np.eye(4)).max())
from coinfix import *
K=Coin2(Cf); ws=[x[2] for x in K.cp]; print('|w| of the 16 levels',np.round(sorted(abs(np.array(ws))),4)); print('minimal distance',min(abs(ws[i]-ws[j]) for i in range(16) for j in range(i)))

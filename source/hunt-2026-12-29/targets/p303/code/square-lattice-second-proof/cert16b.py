"""second, independent check of Fact 2.2 (another way to build Disc, two other primes, and floating point)"""
import sympy as sp, itertools, numpy as np
from sympy import GF, Poly, symbols
w=symbols('w')
def run(p):
    i=next(pow(a,(p-1)//4,p) for a in range(2,100) if pow(a,(p-1)//2,p)==p-1); assert i*i%p==p-1
    H=[[1,1+i,2,i],[1-i,-2,-i,1+2*i],[2,i,3,1],[-i,1-2*i,1,-1]]
    A=sp.Matrix(4,4,lambda a,b:((a==b)-i*H[a][b])%p); B=sp.Matrix(4,4,lambda a,b:((a==b)+i*H[a][b])%p)
    C=(A*B.inv_mod(p)).applyfunc(lambda t:t%p)
    # q = XY p_C , d=(wX,1/X,wY,1/Y)
    X,Y=symbols('X Y'); d=[w*X,1/X,w*Y,1/Y]; q=0
    for k in range(5):
        for S in itertools.combinations(range(4),k):
            m=(C.extract(list(S),list(S)).det() if k else 1)%p; q+=(-1)**k*m*sp.prod([d[s] for s in S])
    q=sp.Poly(sp.expand(q*X*Y),Y); a2,a1,a0=[q.coeff_monomial(Y**k) for k in (2,1,0)]
    qt=sp.Poly(sp.expand(a1**2-4*a2*a0),X); e4,e3,e2,e1,e0=[sp.Poly(qt.coeff_monomial(X**k),w,modulus=p) for k in (4,3,2,1,0)]
    I=12*e4*e0-3*e3*e1+e2*e2; J=72*e4*e2*e0+9*e3*e2*e1-27*e4*e1*e1-27*e0*e3*e3-2*e2*e2*e2
    D=4*I*I*I-J*J; co=[c%p for c in D.all_coeffs()[::-1]]; lo=next(k for k,c in enumerate(co) if c); 
    D4=sp.Poly(D.all_coeffs()[:len(co)-lo],w,modulus=p); g=sp.gcd(D4,D4.diff(w)); return lo,len(co)-1,D4.degree(),g.degree()
for p in (1000003,998244353): 
    if p%4==1: print('p',p,'order at 0, degree, degree of Disc/w^4, degree of gcd with the derivative:',run(p))
print('p 1000033',run(1000033) if 1000033%4==1 else '')
from coinfix import *
H=np.array([[1,1+1j,2,1j],[1-1j,-2,-1j,1+2j],[2,1j,3,1],[-1j,1-2j,1,-1]]); C=(np.eye(4)-1j*H)@np.linalg.inv(np.eye(4)+1j*H)
print('unitary',np.linalg.norm(C.conj().T@C-np.eye(4))); K=Coin2(C); lv=np.array([c[2] for c in K.cp]); print('levels',len(lv),'smallest distance %.4f'%min(abs(lv[i]-lv[j]) for i in range(16) for j in range(i)))

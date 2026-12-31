"""Exact table: contribution of the monomial m1^-p1 m2^-p2 l1^-q1 l2^-q2 of F_0 to P_1(L) = sum_{k>=3} Phi_k L^-k  (k<=5)."""
import sympy as sp, itertools
al,be,u=sp.symbols('al be u'); pi,I=sp.pi,sp.I
mom={}
def moment(p,q):
    # int_0^1 log^p(s) log^q(1-s) ds for p+q<=2 (higher ones must cancel)
    T={(0,0):1,(1,0):-1,(0,1):-1,(2,0):2,(0,2):2,(1,1):2-pi**2/6}
    return T[(p,q)]
def inv(x,p,N):   # (L+x)^-p = u^p (1+x u)^-p
    return u**p*sum(sp.binomial(-p,k)*(x*u)**k for k in range(N+1)) if p else sp.Integer(1)
def delta(p1,p2,q1,q2,N=6):
    tw=2*pi*I; tot=0; deg=p1+p2+q1+q2
    # words of P = S(ABab-1+b-Aab+A-ABb): shifts (l1,l2,m1,m2) in units of 2 pi i; S = (0,1/2,0,-1/2)
    for sg,w in [(1,(1,1,1,1)),(-1,(0,0,0,0)),(1,(0,0,0,1)),(-1,(1,0,1,1)),(1,(1,0,0,0)),(-1,(1,1,0,1))]:
        x1=al+tw*w[0]; x2=be+tw*(w[1]+sp.Rational(1,2)); y1=al+tw*w[2]; y2=be+tw*(w[3]-sp.Rational(1,2)); K=N-deg
        tot+=sg*inv(y1,p1,K)*inv(y2,p2,K)*inv(x1,q1,K)*inv(x2,q2,K)
    tot=sp.expand(tot); out=[]
    for k in range(0,N+1):
        c=sp.Poly(sp.expand(tot.coeff(u,k)),al,be); v=0
        for (p,q),co in c.terms():
            co=sp.simplify(co)
            if co!=0: v+=co*moment(p,q)
        out.append(sp.simplify(v/(2*pi)))
    return out
def solveP(d):   # P(L+2 pi i)-P(L)=sum d_k L^-k
    a={k:0 for k in range(1,6)}; tw=2*pi*I
    assert all(d[k]==0 for k in range(0,4))
    for k in range(3,6):    # coefficient of u^{k+1}
        s=sum(a[j]*sp.binomial(-j,k+1-j)*tw**(k+1-j) for j in range(1,k)); a[k]=sp.simplify((d[k+1]-s)/(-k*tw))
    return [a[3],a[4],a[5]]
if __name__=='__main__':
    for deg in (2,3,4):
        for e in itertools.product(range(deg+1),repeat=4):
            if sum(e)==deg and (e[0]+e[1])>0 and (e[2]+e[3])>0:
                r=solveP(delta(*e)); print(e,[sp.simplify(x) for x in r],flush=True)

"""Exact (sympy) and random-number checks of the algebra in SECOND-PROOF-DECAY.md."""
import sympy as sp, random, cmath, math
from fractions import Fraction as Fr

# ---------- exact arithmetic in Q(i) ----------
class G:
    __slots__=("r","i")
    def __init__(s,r,i=0): s.r=Fr(r); s.i=Fr(i)
    def __add__(a,b): b=g(b); return G(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __sub__(a,b): b=g(b); return G(a.r-b.r,a.i-b.i)
    def __rsub__(a,b): return g(b)-a
    def __mul__(a,b): b=g(b); return G(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    __rmul__=__mul__
    def __truediv__(a,b):
        b=g(b); n=b.r**2+b.i**2; return G((a.r*b.r+a.i*b.i)/n,(a.i*b.r-a.r*b.i)/n)
    def __rtruediv__(a,b): return g(b)/a
    def __neg__(a): return G(-a.r,-a.i)
    def conj(a): return G(a.r,-a.i)
    def n2(a): return a.r**2+a.i**2
    def __eq__(a,b): b=g(b); return a.r==b.r and a.i==b.i
def g(x): return x if isinstance(x,G) else G(x)
rnd=lambda: G(Fr(random.randint(-20,20),random.randint(1,9)),Fr(random.randint(-20,20),random.randint(1,9)))
def rmat():
    while True:
        a,b,c=rnd(),rnd(),rnd()
        if a.n2()!=0 and c.n2()!=0:
            d=(g(1)+b*c)/a
            return (a,b,c,d)
def mul(M,N):
    a,b,c,d=M; e,f,h,k=N
    return (a*e+b*h,a*f+b*k,c*e+d*h,c*f+d*k)
def ap(M,z): a,b,c,d=M; return (a*z+b)/(c*z+d)
random.seed(1)
bad=0
for _ in range(300):
    M=rmat(); a,b,c,d=M
    z,z2=rnd(),rnd()
    w=-d/c; inf=a/c; s=Fr(1)/c.n2()
    if (c*z+d).n2()==0 or (c*z2+d).n2()==0: continue
    # (1.1)
    ok=(ap(M,z)-inf)==(-(g(1)/(c*c*(z-w))))
    der=g(1)/((c*z+d)*(c*z+d)); ok&= der==g(1)/(c*c*(z-w)*(z-w))
    # (1.2) squared
    lhs=(ap(M,z)-ap(M,z2)).n2(); rhs=s**2*(z-z2).n2()/((z-w).n2()*(z2-w).n2()); ok&= lhs==rhs
    # (1.3)
    der2=g(1)/((c*z2+d)*(c*z2+d))
    ok&= (ap(M,z)-ap(M,z2))==der2*(z-z2)*(g(1)-(z-z2)/(z-w))
    # (1.4)
    N=rmat(); P=mul(M,N); e,f,h,k=N
    if P[2].n2()!=0:
        sP=Fr(1)/P[2].n2(); sN=Fr(1)/h.n2()
        ok&= sP==s*sN/((e/h)-w).n2()
    # (1.5) point gamma(o)
    H=Fr(1)/(c.n2()+d.n2()); zeta=(b*d.conj()+a*c.conj())*g(H)
    ok&= (inf-zeta)==d.conj()*g(H)/c
    ok&= H==s/(1+w.n2())
    bad+= (not ok)
print("identities (1.1)-(1.5): failures",bad)

# ---------- (4.1), Lemma 4.5 ----------
z,rho=sp.symbols('z rho',positive=True)
p=sp.sqrt(1+rho**2)
A=sp.Matrix([[p,1],[1,p]])/rho; B=sp.Matrix([[p,sp.I],[-sp.I,p]])/rho
print("det A,B:",sp.simplify(A.det()),sp.simplify(B.det()))
tr=sp.simplify((A*B*A.inv()*B.inv()).trace()); print("trace commutator:",sp.factor(tr), " minus claimed:",sp.simplify(tr-(2-4/rho**4)))
zz=sp.symbols('zz')
g1=p-rho**2/(zz+p); g2=sp.I*p+rho**2/(zz+sp.I*p)
print("gamma_1:",sp.simplify(g1-(p*zz+1)/(zz+p)),"gamma_2:",sp.simplify(g2-(sp.I*p*zz-1)/(zz+sp.I*p)))
v=[sp.exp(sp.I*(sp.pi/4+j*sp.pi/2)) for j in range(4)]
G1=lambda t:(sp.sqrt(2)*t+1)/(t+sp.sqrt(2)); G2=lambda t:(sp.I*sp.sqrt(2)*t-1)/(t+sp.I*sp.sqrt(2))
chk=lambda x,y: abs(complex(sp.N(x-y)))<1e-12
print("vertices:",chk(G1(v[1]),v[0]),chk(G1(v[2]),v[3]),chk(G2(v[2]),v[1]),chk(G2(v[3]),v[0]))
# Laplacian of P^alpha
x,y,al=sp.symbols('x y alpha',real=True)
P=(1-x**2-y**2)/((x-1)**2+y**2)
lap=sp.diff(P**al,x,2)+sp.diff(P**al,y,2)
print("Lap P^a - 4a(a-1)/(1-r^2)^2 P^a =",[sp.N((lap-4*al*(al-1)/(1-x**2-y**2)**2*P**al).subs({x:xx,y:yy,al:aa})) for xx,yy,aa in [(sp.Rational(1,3),sp.Rational(1,5),sp.Rational(1,3)),(-sp.Rational(1,2),sp.Rational(2,5),sp.Rational(3,4))]])

# ---------- exponents of Theorem 2 and supplement ----------
d=sp.symbols('d',positive=True)
t=-1/(1+d); e=-3*d/((1+d)*(4-d))
t1=-(2-d)/2*e+sp.Rational(1,2)*d*t; t2=(1+t)+e
tar=-d*(d-1)/((1+d)*(4-d))
print("exponent check:",sp.simplify(t1-tar),sp.simplify(t2-tar),sp.simplify((-1-t)-d*t))
f=d/((1+d)*(4-d)); print("f(1),f(2):",f.subs(d,1),f.subs(d,2)," f'=",sp.factor(sp.diff(f,d)))
tau,sig,T=-1,-(1+d)/2,(7+d)/2
print("supplement scales:",sp.simplify(T+2*tau+sig),sp.simplify(T+2*tau+2*sig+(d-1)/2),sp.simplify((d-1)/2*2/(7+d)-(d-1)/(d+7)))

# ---------- P(w) in 6.7: polynomial of real degree <= 8 ----------
wx,wy=sp.symbols('wx wy',real=True)
import itertools
random.seed(3)
def rc(): return sp.Rational(random.randint(-9,9),random.randint(1,5))+sp.I*sp.Rational(random.randint(-9,9),random.randint(1,5))
p1,p2,p3,E1,E2,E3=[rc() for _ in range(6)]
W=wx+sp.I*wy; cj=sp.conjugate
def a4(p): q=sp.expand((sp.re(p)-wx)**2+(sp.im(p)-wy)**2); return q**2
def term(Ei,pi,Ej,pj,pk): # |pk-w|^4 Im(Ei conj(Ej) conj(pi-w)^2 (pj-w)^2)
    ex=sp.expand(Ei*cj(Ej)*((sp.re(pi)-wx)-sp.I*(sp.im(pi)-wy))**2*((sp.re(pj)-wx)+sp.I*(sp.im(pj)-wy))**2)
    return sp.expand(a4(pk)*sp.im(ex))
Pol=sp.expand(term(E1,p1,E2,p2,p3)+term(E2,p2,E3,p3,p1)+term(E3,p3,E1,p1,p2))
print("deg P:",sp.Poly(Pol,wx,wy).total_degree())
# compare with definition at a random point
w0=sp.Rational(1,7)+sp.I*sp.Rational(3,11)
Z=[E/(p-w0)**2 for E,p in ((E1,p1),(E2,p2),(E3,p3))]
D=sp.im(sp.expand((Z[0]-Z[2])*cj(Z[1]-Z[2])))
val=sp.nsimplify(sp.prod([sp.Abs(p-w0)**4 for p in (p1,p2,p3)]))*D
print("P(w0) agrees:",sp.N(val-Pol.subs({wx:sp.Rational(1,7),wy:sp.Rational(3,11)}),30))

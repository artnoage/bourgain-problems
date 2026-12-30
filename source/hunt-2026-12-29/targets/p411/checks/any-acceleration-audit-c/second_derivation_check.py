"""exact check (rational numbers / Gaussian rationals via sympy) of the second derivation of Lemma 10.2:
 Q=q_Q U, X=x_X Y_X, NB-QY=X; g of degree < p-p1; c = remainder of g N/U mod q_Q; then
   (i) B(g,g~)=g~^T H c for g~ in V_p, H=(h_{i+j}) with inverse (q_{i+j+1});
   (ii) g x_X = remainder of c U B/Y_X mod q_Q.
 Units U, Y_X are taken as polynomials without zeros in the closed disc; inverses are taken modulo q_Q."""
import random, sympy as sp
t=sp.symbols('t'); random.seed(7)
R=lambda a,b: sp.Rational(random.randint(a*20,b*20),20)
def rem(f,q): return sp.rem(sp.Poly(sp.expand(f),t),sp.Poly(q,t))
ok=True
for trial in range(25):
    # q_Q: real zeros and pairs in the unit disc
    nr,nc=random.randint(1,3),random.randint(0,2); q=sp.Integer(1)
    for _ in range(nr): q*=(t-R(-0+(-1),1)*sp.Rational(9,10))
    for _ in range(nc):
        a,b=R(-1,1)*sp.Rational(6,10),R(0,1)*sp.Rational(6,10)+sp.Rational(1,20); q*=((t-a)**2+b**2)
    q=sp.expand(q); p=sp.degree(q,t)
    U=sp.expand((t-R(2,4))*(t+R(2,4))); Qf=sp.expand(q*U)
    # N, B arbitrary, choose Y so that X=NB-QY has prescribed small zero set: take N with gcd(N,Q)=1, X given, solve N B = X mod Q
    N=sp.expand(sum(R(-3,3)*t**k for k in range(3))+1)
    if sp.degree(sp.gcd(sp.Poly(N,t),sp.Poly(Qf,t)))>0: continue
    p1=random.randint(0,p-1); xX=sp.Integer(1)
    for _ in range(p1): xX*=(t-R(-1,1)*sp.Rational(9,10))
    YX=sp.expand((t-R(2,3))); X=sp.expand(xX*YX)
    Ninv=sp.invert(sp.Poly(N,t),sp.Poly(Qf,t))
    B=sp.rem(sp.Poly(X,t)*Ninv,sp.Poly(Qf,t)); Y,r0=sp.div(sp.Poly(N,t)*B-sp.Poly(X,t),sp.Poly(Qf,t))
    assert r0.is_zero
    qP=sp.Poly(q,t); Uinv=sp.invert(sp.Poly(U,t),qP); Yinv=sp.invert(sp.Poly(YX,t),qP)
    g=sp.Poly(sum(R(-2,2)*t**k for k in range(p-p1))+1,t) if p-p1>0 else None
    c=sp.rem(g*sp.Poly(N,t)*Uinv,qP)
    lhs=sp.Poly(g*sp.Poly(sp.expand(xX),t),t); rhs=sp.rem(c*sp.Poly(U,t)*B*Yinv,qP)
    e1=sp.simplify((lhs-rhs).as_expr())==0
    qc=[qP.coeff_monomial(t**k) for k in range(p+1)]+[0]*(2*p)
    Hinv=sp.Matrix(p,p,lambda i,j: qc[i+j+1]); H=Hinv.inv()
    # moments of g N/(U q) over the poles in the disc: h_k = coefficient functional: residue sum of t^k * f / q for polynomials = coefficient of t^{p-1} of (t^k f mod q)
    res=lambda f: sp.rem(sp.Poly(f,t),qP).coeff_monomial(t**(p-1))
    cv=sp.Matrix([c.coeff_monomial(t**k) for k in range(p)]); Hc=H*cv
    e2=all(sp.simplify(res(sp.Poly(t**k,t)*g*sp.Poly(N,t)*Uinv)-Hc[k])==0 for k in range(p))
    ok&=e1 and e2
    print(trial,'p',p,'p1',p1,e1,e2)
print('ALL:',ok)

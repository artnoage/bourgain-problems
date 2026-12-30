"""Exact (rational / symbolic) checks for Section 10. Auditor C."""
import random, itertools
from fractions import Fraction as F
import sympy as sp
t=sp.symbols('t')
random.seed(5)

# --- 1. (10.5), (10.6) and mirror images as polynomial identities in the site values
def P(vals,e):
    pm,p=sp.Integer(0),sp.Integer(1)
    for v in vals: pm,p=p,sp.expand((e-v)*p-pm)
    return p
e=sp.symbols('e'); V={j:sp.Symbol('v_%s'%(str(j).replace('-','m'))) for j in range(-6,7)}
def PI(a,b): 
    if b==a-2: return sp.Integer(0)
    return P([V[j] for j in range(a,b+1)],e)
ok=True
for N in range(1,5):
    for N2 in range(1,4):
        lhs=PI(-N,N2); rhs=(e-V[0])*PI(-N,-1)*PI(1,N2)-PI(-N,-2)*PI(1,N2)-PI(-N,-1)*PI(2,N2)
        ok&=sp.expand(lhs-rhs)==0
for N in range(2,6):
    for n in range(1,N):
        ok&=sp.expand(PI(-N,-2)*PI(-n,-1)-PI(-N,-1)*PI(-n,-2)-PI(-N,-n-2))==0
        ok&=sp.expand(PI(2,N)*PI(1,n)-PI(1,N)*PI(2,n)-PI(n+2,N))==0
print('identities (10.5),(10.6) + mirror image:',ok)

# --- 2. inverse of the Hankel matrix (b)
ok=True
for trial in range(20):
    p=random.randint(1,6)
    roots=[]
    while len(roots)<p:
        if p-len(roots)>=2 and random.random()<0.5:
            a,b=F(random.randint(-5,5),9),F(random.randint(1,5),9); roots+=[('c',a,b)]*1; roots.append(None)
        else: roots.append(('r',F(random.randint(-8,8),9)))
    q=sp.Integer(1)
    for r in roots:
        if r is None: continue
        q*= (t-sp.Rational(r[1].numerator,r[1].denominator)) if r[0]=='r' else (t**2-2*sp.Rational(r[1].numerator,r[1].denominator)*t+sp.Rational((r[1]**2+r[2]**2).numerator,(r[1]**2+r[2]**2).denominator))
    qp=sp.Poly(sp.expand(q),t); c=qp.all_coeffs()[::-1]; p=qp.degree(); c=c+[0]*(2*p+2)
    # h_k = coefficient of 1/t in t^k/q at infinity
    # 1/q = sum_{m>=p} b_m t^{-m}
    b=[0]*(2*p+2)
    for m in range(p,2*p+1):
        s=sp.Integer(1) if m==p else sp.Integer(0)
        for i in range(p):
            if m-(p-i)>=p: s-=c[i]*b[m-(p-i)]
        b[m]=s
    hk=lambda k:b[k+1]
    H=sp.Matrix(p,p,lambda i,j:hk(i+j)); G=sp.Matrix(p,p,lambda i,j:c[i+j+1])
    ok&=(H*G==sp.eye(p))
print('inverse Hankel matrix = (q_{i+j+1}):',ok)

# --- 3. Lemma 10.3 for prescribed multiple zeros: 2x2 half box, sites -2,-1 with potentials V2(t),V1(t), ehat=0
def signature(M):
    # exact inertia by eigenvalues of the rational symmetric matrix through sympy sign counting (Descartes on charpoly, all roots real)
    n=M.shape[0]; lam=sp.symbols('lam'); cp=sp.Poly(M.charpoly(lam).as_expr(),lam); co=[a for a in cp.all_coeffs()]
    def changes(cs):
        cs=[a for a in cs if a!=0]; return sum(1 for a,b in zip(cs,cs[1:]) if a*b<0)
    pos=changes(co); neg=changes([a*(-1)**(len(co)-1-i) for i,a in enumerate(co)]); return pos-neg,pos+neg
def res0(expr,m):  # residue at 0 of expr/t^m for a rational function regular at 0
    return sp.series(expr,t,0,m).removeO().coeff(t,m-1)
ok=True; rows=[]
for m in range(1,7):
    for trial in range(4):
        # choose V2=1+polynomial, V1=(1+s*t^m*u)/V2  -> Q=V1V2-1=s t^m u (ehat=0)
        a=[sp.Rational(random.randint(-3,3),4) for _ in range(3)]
        V2=1+a[0]*t+a[1]*t**2; u=1+a[2]*t; s=random.choice([-1,1])
        V1=(1+s*t**m*u)/V2
        Q=sp.simplify(V1*V2-1); N=-V2         # P_{[-2,-1]}, P_{[-2,-2]}=ehat-V2
        reg=sp.simplify(N/(s*u))              # m_L = reg/t^m
        PP=m+1
        H=sp.Matrix(PP,PP,lambda i,j: res0(t**(i+j)*reg,m) if i+j<m else 0)
        sig,rk=signature(H)
        # change of the number of negative eigenvalues of [[V2,1],[1,V1]] at t=0
        def neg(tt):
            A=sp.Matrix([[V2.subs(t,tt),1],[1,sp.nsimplify(V1.subs(t,tt))]]); d=A.det(); tr=A.trace()
            return 1 if d<0 else (2 if tr<0 else 0)
        h=sp.Rational(1,1000); ch=neg(h)-neg(-h)
        ok&=(sig==ch and rk==m); rows.append((m,s,sig,ch,rk))
print('multiple zeros (m, sign, signature, change of count, rank):',rows)
print('all agree:',ok)

# --- 4. non-real pair of zeros: signature 0
ok=True
for trial in range(6):
    b=sp.Rational(random.randint(1,6),9); a=sp.Rational(random.randint(-4,4),9)
    qq=(t-a)**2+b**2; mult=random.choice([1,2]); qp=sp.expand(qq**mult)
    c0=[sp.Rational(random.randint(-5,5),3) for _ in range(4)]
    num=1+sum(c0[i]*t**(i+1) for i in range(4))
    if sp.resultant(num,qq,t)==0: continue
    p=sp.degree(qp,t); r=sp.rem(num,qp,t)
    c=sp.Poly(qp,t).all_coeffs()[::-1]
    def mom(k): # (1/2 pi i) oint t^k r/qp = coefficient of t^{p-1} in remainder of t^k r mod qp
        return sp.Poly(sp.rem(sp.expand(t**k*r),qp,t),t).coeff_monomial(t**(p-1))
    H=sp.Matrix(p+1,p+1,lambda i,j:mom(i+j)); sig,rk=signature(H); ok&=(sig==0 and rk==p)
print('non-real zeros: signature 0, rank p:',ok)

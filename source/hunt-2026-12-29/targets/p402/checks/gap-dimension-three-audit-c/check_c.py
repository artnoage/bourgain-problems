# Independent checks of formulas used in Sections 6, 7, 8. mpmath, 60 digits.
# No part of a proof; protection against misprints only.
from mpmath import mp, mpf, matrix, sqrt, cos, sin, exp, log, pi, acosh, cosh
import mpmath as m, random
mp.dps = 60
random.seed(20261230)
def rv(n, a=1): return matrix([mpf(random.uniform(-a,a)) for _ in range(n)])
def dot(u,v): return sum(u[i]*v[i] for i in range(len(u)))
def nrm(v): return sqrt(dot(v,v))
def J(v): return v/dot(v,v)
def randO(n):
    A = matrix(n,n)
    for i in range(n):
        for j in range(n): A[i,j]=mpf(random.gauss(0,1))
    # Gram-Schmidt on columns
    Q=[]
    for j in range(n):
        v=A[:,j]
        for q in Q: v=v-dot(q,v)*q
        for q in Q: v=v-dot(q,v)*q
        Q.append(v/nrm(v))
    M=matrix(n,n)
    for j in range(n):
        for i in range(n): M[i,j]=Q[j][i]
    return M
def R(v):
    n=len(v); M=matrix(n,n); q=dot(v,v)
    for i in range(n):
        for j in range(n): M[i,j]=(1 if i==j else 0)-2*v[i]*v[j]/q
    return M
class Mob:
    def __init__(s,p,q,lam,O): s.p,s.q,s.l,s.O=p,q,lam,O
    def __call__(s,x): return s.p+s.l*(s.O*J(x-s.q))
    def jac(s,x): return s.l/dot(x-s.q,x-s.q)          # |g'(x)|
    def dg(s,x):  return s.jac(x)*(s.O*R(x-s.q))
    def inv(s): return Mob(s.q,s.p,s.l,s.O.T)
    def __mul__(s,h):                                    # formula (1.5)
        e=h.p-s.q
        return Mob(s(h.p),h.inv()(s.q),s.l*h.l/dot(e,e),s.O*R(e)*h.O)
def randM(n,lam): return Mob(rv(n),rv(n),mpf(lam),randO(n))
def rel(a,b): return abs(a-b)/abs(b)
bad=0
def ck(name,err,tol=mpf(10)**(-45)):
    global bad
    ok = err<tol
    if not ok: bad+=1
    print(f"{'ok ' if ok else 'BAD'} {name}: {m.nstr(err,3)}")

# 1. product formula (1.5), chain rule, equivariance of |x-y|^2
g=randM(3,.3); h=randM(3,.2); x=rv(3); y=rv(3)
gh=g*h
ck("(1.5) gh(x)=g(h(x))", nrm(gh(x)-g(h(x))))
ck("|gx-gy|^2=|g'x||g'y||x-y|^2", rel(dot(g(x)-g(y),g(x)-g(y)), g.jac(x)*g.jac(y)*dot(x-y,x-y)))
gi=g.inv()
ck("|g'(x)|/|gx-y|^2=|(g^-1)'(y)|/|x-g^-1 y|^2", rel(g.jac(x)/dot(g(x)-y,g(x)-y), gi.jac(y)/dot(x-gi(y),x-gi(y))))

# 2. Section 8.4: g=l m R
l=randM(3,1e-3); mm=randM(3,1e-4); RR=randM(3,1e-2)
gg=l*mm*RR; y=rv(3); yp=l.inv()(y)
lhs=gg.inv().jac(y)
rhs=l.inv().jac(y)*RR.l*mm.jac(RR.p)/dot(yp-mm(RR.p),yp-mm(RR.p))
ck("8.4: |(g^-1)'(y)|", rel(lhs,rhs))
x=RR.p
E=dot(J(yp-mm.p), mm.O*J(x-mm.q))
lhs=dot(yp-mm(x),yp-mm(x)); v=yp-mm.p
rhs=dot(v,v)*(1-2*mm.l*E)+mm.l**2*dot(J(x-mm.q),J(x-mm.q))
ck("8.4: |y'-m(x)|^2 (exact with the square term)", rel(lhs,rhs))
# size of the phase error for lambda_m=T^{-1+2kappa}
for T in (1e4,1e6,1e8):
    kap=mpf('0.01'); lam=mpf(T)**(-1+2*kap)
    M_=Mob(mm.p,mm.q,lam,mm.O); s=mpf('1.2')+1j*mpf(T)
    E=dot(J(yp-M_.p), M_.O*J(x-M_.q))
    A=(dot(yp-M_(x),yp-M_(x))/dot(v,v))**(-s); B=m.expj(2*mpf(T)*lam*E)
    print("   phase error/(lam+T lam^2) at T=%g:"%T, m.nstr(abs(A-B)/(lam+T*lam**2),4))

# 3. second derivation: (jg)'(z) with z in closed half space R^4_+ , O acts trivially on the height
def ext(g):
    n=3; O=matrix(4,4)
    for i in range(3):
        for k in range(3): O[i,k]=g.O[i,k]
    O[3,3]=1
    return Mob(matrix(list(g.p)+[0]),matrix(list(g.q)+[0]),g.l,O)
z=matrix([mpf('.3'),mpf('-.2'),mpf('.7'),mpf('.41')])
G=ext(g); w=matrix([mpf('-.6'),mpf('.1'),mpf('.2'),mpf('.9')])
ck("height: h(gz)=|g'(z)|h(z)", rel(G(z)[3],G.jac(z)*z[3]))
ck("isometry of H^4 (cosh dist)", rel(dot(G(z)-G(w),G(z)-G(w))/(G(z)[3]*G(w)[3]), dot(z-w,z-w)/(z[3]*w[3])))
j=randM(3,1e-2); jg=ext(j*gg)
Gg=ext(gg); qj=matrix(list(j.q)+[0]); z=matrix([mpf('.3'),mpf('-.2'),mpf('.7'),mpf('.05')])
gi=Gg.inv()
ck("|(jg)'(z)|=lam_j |(g^-1)'(q_j)| |z-g^-1 q_j|^-2", rel(jg.jac(z), j.l*gi.jac(qj)/dot(z-gi(qj),z-gi(qj))))
print("number of BAD:",bad)

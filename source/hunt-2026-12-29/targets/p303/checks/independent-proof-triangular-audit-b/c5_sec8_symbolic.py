# Exact check of the algebra of Section 8.  Auditor B.
from sympy import *
ok = True
def chk(name, e):
    global ok
    e = simplify(together(e)); good = (e == 0)
    print(("OK   " if good else "FAIL ")+name); ok &= good
    if not good: print("    ", e)
x0,x1,x2,x,w,t,p,u,s = symbols('x0 x1 x2 x w t p u s')
Cs = Matrix([[-1,-2,-2],[-2,2,-1],[-2,-1,2]])/3
v = Matrix([2,1,1])/sqrt(6)
chk("C_* = 1-2vv^T", (Cs-(eye(3)-2*v*v.T)).norm())
chk("C_* unitary", (Cs*Cs.T-eye(3)).norm()); print("det C_* =", Cs.det())
X = diag(x0,x1,x2); xs=[x0,x1,x2]; us=[(1+a)/(1-a) for a in xs]
L = sum(v[j]**2*us[j] for j in range(3))
inv = (eye(3)-X*Cs).inv()
for i in range(3):
    for j in range(3):
        rhs = (Rational(1,2)*(us[i]+1) if i==j else 0) - Rational(1,2)*v[i]*v[j]*(us[i]-1)*(us[j]+1)/L
        chk("(8.1) entry %d%d"%(i,j), inv[i,j]-rhs)
chk("x du/dx = (u^2-1)/2", x*diff((1+x)/(1-x),x)-(((1+x)/(1-x))**2-1)/2)
# 8.2 : solve the linear relations with G00 = 1
F,G0 = symbols('F G0')
v2=[Rational(2,3),Rational(1,6),Rational(1,6)]
G11,G01,G12,G1=symbols('G11 G01 G12 G1')
sol=solve([v2[0]*(1-F)-v2[1]*(G11-F), v2[0]*1+2*v2[1]*G01-1, v2[0]*G01+v2[1]*G11+v2[2]*G12-1, v2[0]*G0+2*v2[1]*G1-1],[G11,G01,G12,G1],dict=True)[0]
print("8.2 solution:", sol)
chk("G11", sol[G11]-(4-3*F)); chk("G01", sol[G01]-1); chk("G12", sol[G12]-(3*F-2)); chk("G1", sol[G1]-(3-2*G0))
GG=Matrix([[1,sol[G01],sol[G01]],[sol[G01],sol[G11],sol[G12]],[sol[G01],sol[G12],sol[G11]]]); g=[G0,sol[G1],sol[G1]]
f=(F-1)/2; T=1-G0
M=Matrix(3,3,lambda i,j:(1 if i==j else 0)-Rational(1,2)*v[i]*v[j]*(GG[i,j]+g[i]-g[j]-F))
M83=eye(3)+Matrix([[2*f/3,f/3+T/2,f/3+T/2],[f/3-T/2,2*f/3,-f/3],[f/3-T/2,-f/3,2*f/3]])
chk("(8.3)", (M-M83).applyfunc(simplify).norm())
# 8.3
q=x*(3+x)**2-w*(1+3*x)**2
P=w/x; U=(1+x)/(1-x)
X1,X2=symbols('X1 X2')
chk("u1+u2", ((1+X1)/(1-X1)+(1+X2)/(1-X2)-2*(1-X1*X2)/(1+X1*X2-X1-X2)))
A=4*u*(1+p)+2*(1-p)
chk("1/L", 6/(4*u+2*(1-p)/(1+p-s))-6/(4*u)*(1-2*(1-p)/(A-4*u*s)))
chk("A^2-64u^2p", (A**2-64*u**2*p).subs(u,U)-4*(1-p)/(1-x)**2*((3+x)**2-p*(1+3*x)**2))
y2=(x-w)/q
chk("y^2 with p=w/x", y2-((1-p)/((3+x)**2-p*(1+3*x)**2)).subs(p,P))
# (8.6): logarithmic derivatives
chk("(8.6) d_w y / y", diff(log(x-w)-log(q),w)/2-4*x*(x**2-1)/((x-w)*q))
h=Function('h')(x)
chk("(8.6) d_x(hy)/y", diff(h,x)+h*diff(log(x-w)-log(q),x)/2-(2*(x-w)*q*diff(h,x)+h*(q-(x-w)*diff(q,x)))/(2*(x-w)*q))
chk("q-(x-w)q'", q-(x-w)*diff(q,x)-(-2*x**3+(12*w-6)*x**2+(12*w-18*w**2)*x+8*w-6*w**2))
num=lambda hh: 2*(x-w)*q*diff(hh,x)+hh*(q-(x-w)*diff(q,x))
h1=((3*w-1)*x+w-3)/(3*w*(1-w))
chk("certificate for (8.7)", num(h1)-8*(1+x)*(x**2-1))
chk("(1-x)^2/(x(1+x))", (1-x)**2/(x*(1+x))-(1+1/x-4/(1+x)))
# 8.4
tt=(x-w)/((1-w)*(1+x)); Xi=-4*w/(1-w)**2
hh2=tt**2*(3-2*tt)**2-2*Xi*tt
# h = (dt/dx)(x-w)/((1-w) y)
chk("h^2 of 8.4", (diff(tt,x)*(x-w)/(1-w))**2/y2-hh2)
chk("t(1-w)/(x-w)=1/(1+x)", tt*(1-w)/(x-w)-1/(1+x))
print("t(x=-3) =", simplify(tt.subs(x,-3)), " (w=0: 3/2)")
XI=symbols('Xi'); a=t*(3-2*t); H=sqrt(a**2-2*XI*t)
chk("d/dt log((a+h)/(a-h))", simplify((diff(a,t)+diff(H,t))/(a+H)-(diff(a,t)-diff(H,t))/(a-H)-3*(1-2*t)/H))
# (8.10): coefficients
for n in range(0,9):
    c=3*binomial(2*n,n)*Rational(1,2)**n*(Rational(1,3)**(2*n+1)*Rational(2,3)**n*binomial(3*n,n))
    assert c==factorial(3*n)/factorial(n)**3/Integer(27)**n
    # [t^n](3-2t)^(-2n-1)
    assert series((3-2*t)**(-2*n-1),t,0,n+1).removeO().coeff(t,n)==Rational(1,3)**(2*n+1)*Rational(2,3)**n*binomial(3*n,n)
print("OK   (8.10) for n<=8; general: [t^n](3-2t)^(-2n-1)=3^(-2n-1)(2/3)^n binom(3n,n)")
nn=symbols('n'); 
chk("quotient", (3*nn+3)*(3*nn+2)*(3*nn+1)/(27*(nn+1)**3)-(nn+Rational(1,3))*(nn+Rational(2,3))/(nn+1)**2)
# (8.11)
Fw=Function('F')(w); th=lambda e: w*diff(e,w); kap=(1-w)/(1+w)
chk("theta_Xi", Xi/diff(Xi,w)/w-kap)
thX=lambda e: kap*th(e)
lhs=thX(thX(Fw))-Xi*(thX(thX(Fw))+thX(Fw)+Rational(2,9)*Fw)
chk("(8.11)", lhs-(th(th(Fw))+2*w/(1-w**2)*th(Fw)+8*w/(9*(1-w)**2)*Fw))
# (8.12) certificate
h2=-((1+w)*x+3-5*w)/(4*w*(1-w))
br=3*(1-w)*(x**2-1)-6*(1+w)*x*(x-1)-q
chk("certificate for (8.12)", num(h2)-2*br)
# integrand identity: theta_w T - (1+w)/(1-w) theta_w F - 4w/(3(1-w)^2) F , integrands per y
iT=3*w*4*x*(x**2-1)/((x-w)*q)/x; iF=6*w*4*x*(x**2-1)/((x-w)*q)/(1+x); iF0=3*(1-w)/(x-w)
chk("(8.12) integrand", iT-(1+w)/(1-w)*iF-4*w/(3*(1-w)**2)*iF0-4*w/(1-w)*br/((x-w)*q))
# 8.6: ODE for a, F=(1-w)a
aw=Function('a')(w)
odea=(w**2-1)*th(th(aw))+2*w**2*th(aw)+w**2*aw+w*(1+w)/(9*(1-w))*aw
Fa=(1-w)*aw
chk("ODE of a <=> (8.11) for (1-w)a", odea+(1+w)*(th(th(Fa))+2*w/(1-w**2)*th(Fa)+8*w/(9*(1-w)**2)*Fa))
# derivation of ODE for a from the three relations
b_=Function('b')(w)
e_=(1+w)/3*b_+w**2*(th(aw)+aw)-th(aw)
expr=th(e_)-(w/3*b_+w**2*(th(aw)+aw))
expr=expr.subs(diff(b_,w),aw/(3*(1-w)))    # (1-w) theta b = w a/3
chk("elimination gives the ODE of a", expr-odea)
Tt=(1+w)*aw-2*b_-1
chk("Ttilde solves (8.12)", (th(Tt)-((1+w)/(1-w)*th(Fa)+4*w/(3*(1-w)**2)*Fa)).subs(diff(b_,w),aw/(3*(1-w))))
print("ALL OK" if ok else "SOMETHING FAILED")

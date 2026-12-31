# exact Levi matrix of v_eta = -|x^y|^2/(s_eta rho^2) in the frame e=y/|y|, x=te+Re2, d=3
import sympy as sp
x=sp.symbols('x1:4',real=True); y=sp.symbols('y1:4',real=True)
t,R,s=sp.symbols('t R s',real=True); eta=sp.symbols('eta',positive=True)
X=sum(a*a for a in x); Y=sum(b*b for b in y); XY=sum(a*b for a,b in zip(x,y))
se=sp.sqrt(Y+eta**2); r2=X+Y+eta**2
v=-(X*Y-XY**2)/(se*r2)
pt={x[0]:t,x[1]:R,x[2]:0,y[0]:s,y[1]:0,y[2]:0}
dz=lambda f,j:(sp.diff(f,x[j])-sp.I*sp.diff(f,y[j]))/2
dzb=lambda f,j:(sp.diff(f,x[j])+sp.I*sp.diff(f,y[j]))/2
S,P=sp.symbols('S P',positive=True)   # S=s_eta, P=rho^2
for (j,k) in ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2)):
    e=sp.simplify(dzb(dz(v,j),k).subs(pt))
    # multiply by s_eta^5 rho^6 / s_eta^(odd) to obtain a polynomial
    q=sp.factor(sp.simplify(sp.expand(sp.simplify(e*(s**2+eta**2)**sp.Rational(5,2)*(R**2+t**2+s**2+eta**2)**3))))
    print("L%d%d * s_eta^5 rho^6 ="%(j+1,k+1),q)

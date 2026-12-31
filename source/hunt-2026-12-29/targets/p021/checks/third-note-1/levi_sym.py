# Exact Levi matrix of v(z) = -|x^y|^2/(|y||z|^2) at z = (t+is, R, 0) (y = s e_1, x = t e_1 + R e_2), d = 3.
# (d=3 is enough: all directions e_j, j>=3, are equivalent by rotation.)
import sympy as sp
x=sp.symbols('x1:4',real=True); y=sp.symbols('y1:4',real=True)
t,R=sp.symbols('t R',real=True); s=sp.symbols('s',positive=True)
X=sum(a*a for a in x); Y=sum(b*b for b in y); XY=sum(a*b for a,b in zip(x,y))
wedge=X*Y-XY**2
v=-wedge/(sp.sqrt(Y)*(X+Y))
pt={x[0]:t,x[1]:R,x[2]:0,y[0]:s,y[1]:0,y[2]:0}
def dz(f,j):   # d/dz_j
    return (sp.diff(f,x[j])-sp.I*sp.diff(f,y[j]))/2
def dzb(f,j):
    return (sp.diff(f,x[j])+sp.I*sp.diff(f,y[j]))/2
L=sp.zeros(3,3); LY=sp.zeros(3,3)
rho2=R**2+t**2+s**2
for j in range(3):
    for k in range(3):
        L[j,k]=sp.simplify(dzb(dz(v,j),k).subs(pt))
        LY[j,k]=sp.simplify(dzb(dz(sp.sqrt(Y),j),k).subs(pt))
print("Levi matrix of |y| :"); sp.pprint(LY)
print("Levi matrix of v :")
for j in range(3):
    for k in range(j,3):
        print(j+1,k+1, sp.factor(L[j,k]))
print("claim (iv): ", sp.simplify(L[0,0]-2*s*R**4/rho2**3)==0)
# identity |z.z|^2 = |z|^4 - 4 |x^y|^2
zz=(X-Y)**2+4*XY**2
print("identity q:", sp.expand(zz-((X+Y)**2-4*wedge))==0)
u=sp.symbols('u')
f=-s/(1+t**2+s**2)
print("Laplacian:", sp.simplify(sp.diff(f,t,2)+sp.diff(f,s,2)-8*s/(1+t**2+s**2)**3)==0)

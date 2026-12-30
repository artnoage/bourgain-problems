# symbolic check of the identities used in the second derivation of (5.1)
import sympy as sp
y,yp,a,b=sp.symbols('y yp a b')
E=sp.Matrix([[0,1],[0,0]]);F=sp.Matrix([[0,0],[1,0]]);H=sp.Matrix([[1,0],[0,-1]]);J=sp.Matrix([[0,-1],[1,0]])
def A(t): return sp.Matrix([[t,-1],[1,0]])   # A_lambda(b), t=lambda-b
def Ad(G,X): return sp.simplify(G*X*G.inv())
def br(X,Y): return sp.simplify(X*Y-Y*X)
def xs(t):
    G=A(t).inv(); x0=F; x1=Ad(G,x0); x2=Ad(G,x1); return x0,x1,x2,br(x1,x0)
x0,x1,x2,c=xs(y); X0,X1,X2,C=xs(yp)
print("x1 = -E+yH+y^2F:", sp.simplify(x1-(-E+y*H+y**2*F))==sp.zeros(2))
print("c = -H-2yF:", sp.simplify(c-(-H-2*y*F))==sp.zeros(2))
print("[c,x0]=2x0,[c,x1]=-2x1:", sp.simplify(br(c,x0)-2*x0)==sp.zeros(2), sp.simplify(br(c,x1)+2*x1)==sp.zeros(2))
print("x2=x0+y c+y^2 x1:", sp.simplify(x2-(x0+y*c+y**2*x1))==sp.zeros(2))
d1=sp.simplify(x2-x0-y*c-y**2*x1); d2=sp.simplify(X2-X0-y*C-y**2*X1-(yp-y)*(C+(y+yp)*X1))
print("X2-X0-y[X1,X0]-y^2X1 = (0,(y'-y)(c'+(y+y')x1')):", d1==sp.zeros(2), d2==sp.zeros(2))
# A_lambda(b)^{-1} A_lambda(a) = exp((a-b)F)
lam=sp.symbols('lam')
P=sp.simplify(A(lam-b).inv()*A(lam-a)); print("A_lam(b)^-1 A_lam(a) = exp((a-b)F):", sp.simplify(P-(sp.eye(2)+(a-b)*F))==sp.zeros(2))
# p_j = A(b)^{-j-1}A(a)A(b)^j = exp((a-b) x_j)
for j,xj in ((1,x1),(2,x2)):
    G=A(y); Pj=sp.simplify(G.inv()**(j+1)*A(y+b-a)*G**j)
    print("p_%d = 1+(a-b)x_%d (x_j nilpotent):"%(j,j), sp.simplify(Pj-(sp.eye(2)+(a-b)*xj))==sp.zeros(2), sp.simplify(xj*xj)==sp.zeros(2))

# exact / symbolic sanity checks
import sympy as sp
from sympy import Rational as Rt
# 1. engine resonance
A=[0,4,5];B=[1,2,6]
print("engine:",len(A)-len(B),sum(A)-sum(B),sum(a*a for a in A)-sum(b*b for b in B))
# 2. S in terms of p,q and the ODE for P=p^2
P,b,e,X=sp.symbols('P b epsilon X')
# (P')^2 = 16 e^4 P (1-P)^3 sin^2 q,   2(1-P)^{3/2} cos q = 2 - b P  on zero energy
expr=16*e**4*P*((1-P)**3-((2-b*P)/2)**2)
print("ODE:",sp.expand(expr-4*e**4*P**2*((4*b-12)-(b**2-12)*P-4*P**2)))
# 3. solution
t=sp.symbols('t',real=True)
a0=4*b-12;b0=b**2-12
D=sp.sqrt(b0**2+16*a0)
C=sp.symbols('C') # cosh
# Z=(b0+D*C)/(2a0); Z'^2 = (D/(2a0))^2*kappa^2*(C^2-1), kappa=2e^2 sqrt(a0)
Z=(b0+D*C)/(2*a0)
print("sol:",sp.simplify((D/(2*a0))**2*4*e**4*a0*(C**2-1)-4*e**4*(a0*Z**2-b0*Z-4)))
# 4. resonant vectors
z,Dd=sp.symbols('z D')
Rpoly=sp.expand((z**5-1)**3*(Dd*z**5-1))
print("R_D:",sp.Poly(Rpoly,z).all_coeffs()[::5])
for r in range(3):
    print(" derivative",r,"at 1:",sp.simplify(sp.diff(Rpoly,z,r).subs(z,1)))
co=[sp.Poly(Rpoly,z).coeff_monomial(z**(5*j)) for j in range(5)]
print(" orthogonal to D^{-m}:",sp.simplify(sum(co[j]*Dd**(-j) for j in range(5))))
print(" l1 norm for D=7:",sum(abs(c.subs(Dd,7)) for c in co), 8*(7+1))
# 5. the path
e3=sp.Matrix([-1,2,0,-2,1])/sp.sqrt(10); e4=sp.Matrix([1,-4,6,-4,1])/sp.sqrt(70)
one=sp.Matrix([1]*5); l=sp.Matrix(range(5)); l2=sp.Matrix([i*i for i in range(5)])
print("orth:",[ (u.T*v)[0] for u in (e3,e4) for v in (one,l,l2)], (e3.T*e3)[0],(e4.T*e4)[0],(e3.T*e4)[0])
print("max |x_l-1|^2:",[sp.nsimplify((e3[i]**2+e4[i]**2)/4) for i in range(5)])
# 6. basis: determinant of the Gram matrix nonzero, index of lattice
import itertools
def basis(D,N):
    Rp=sp.Poly((z**5-1)**3*(D*z**5-1),z); Rq=sp.Poly((z-1)**3,z)
    rows=[]
    for i in range(0,N-19):
        rows.append([Rp.coeff_monomial(z**(n-i)) if n>=i else 0 for n in range(N+1)])
    for i in range(N-19,N-2):
        rows.append([Rq.coeff_monomial(z**(n-i)) if n>=i else 0 for n in range(N+1)])
    return sp.Matrix(rows)
for (D_,N_) in ((2,24),(3,29),(5,34)):
    M=basis(D_,N_)
    G=M*M.T
    v=[sp.Matrix([n**r for n in range(N_+1)]) for r in range(3)]
    print(D_,N_,M.shape,"det Gram:",G.det(), "orth to 1,i,i^2:",all((M*vv).norm()==0 for vv in v))

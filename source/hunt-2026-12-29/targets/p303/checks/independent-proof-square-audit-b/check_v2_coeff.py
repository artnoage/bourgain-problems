# Step (beta) of 8.2: the first and the last coefficient of the polynomial w*det(1-D(kappa)C) in w=e^{i kappa_1}
# do not vanish for any real kappa_2 (coin of 8.2, exact arithmetic, s=0; small s: compactness of the circle).
# Criterion: a zero of c(z) with |z|=1 is a common zero of c and of its reciprocal polynomial, so Res(c,c_rec)!=0 excludes it.
from sympy import symbols, Rational as R, sqrt, I, Matrix, eye, zeros, diag, simplify, expand, nsimplify, Poly, factor, resultant, conjugate, discriminant
w,z=symbols('w z')
r2=sqrt(2)
f=Matrix([[1/r2,0,R(1,2)],[-1/r2,0,R(1,2)],[0,1/r2,-R(1,2)],[0,-1/r2,-R(1,2)]])
u=Matrix([1,1,1,1])/2
K=Matrix([[-1,1+I,I/r2],[1-I,-1,I/(2*r2)],[-I/r2,-I/(2*r2),0]])
E=eye(3)
C=(u*u.T+f*((K-I*E)*(K+I*E).inv())*f.T).applyfunc(lambda e: simplify(expand(e)))
print("C unitary:",(C*C.H-eye(4)).applyfunc(simplify)==zeros(4))
print("first row of C times 1066:",[simplify(1066*e) for e in C[0,:]])
D=diag(w,1/w,z,1/z)
pol=Poly(expand(simplify(expand(w*z*(eye(4)-D*C).det()))),w)
print("degree in w:",pol.degree())
def rec(c):
    p=Poly(c,z); cs=p.all_coeffs()
    return Poly([conjugate(a) for a in reversed(cs)],z).as_expr(), p.degree()
for name,k in (("coefficient of w^2",2),("coefficient of w^0",0)):
    c=expand(simplify(pol.coeff_monomial(w**k)))
    cr,n=rec(c)
    res=simplify(expand(resultant(c,cr,z)))
    print(name,":",factor(c),"| degree",n,"| moduli of the zeros",[round(abs(complex(q)),6) for q in Poly(c,z).nroots(n=30)],"| resultant",res,"nonzero:",res!=0)
d=factor(simplify(expand(pol.coeff_monomial(w)**2-4*pol.coeff_monomial(w**2)*pol.coeff_monomial(1))))
print("discriminant in w:",d)
zs=(-2+3*I)/(-2-3*I)   # e^{i kappa_2}=(v+i)/(v-i) at v=-2/3
print("e^{i kappa_2} at v=-2/3:",simplify(zs)," discriminant there:",simplify(expand(d.subs(z,zs)))," derivative there nonzero:",simplify(expand(d.diff(z).subs(z,zs)))!=0)

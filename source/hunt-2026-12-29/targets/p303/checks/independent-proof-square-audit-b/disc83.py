"""Remark in F7: in 8.3 the discriminant of P(.,v) in X vanishes only at the critical points.  Exact (sympy), general p,q,x,y,K_13,K_23,K_33 for (C0); (A),(B) from the product form."""
from sympy import *
X,v,p,q,x,y,X0,v0,t=symbols('X v p q x y X0 v0 t',real=True)
k1r,k1i,k2r,k2i,K33=symbols('k1r k1i k2r k2i K33',real=True)
s2=sqrt(2)
Q=Matrix([[q,-x],[-x,p]]); r=Matrix([(X-X0),-(t)])/s2
PAB=-(r.T*Q*r)[0]
print("(A),(B): disc_X P =",factor(discriminant(expand(PAB),X)))
Kp=Matrix([[p,x+I*y],[x-I*y,0]]); k=Matrix([k1r+I*k1i,k2r+I*k2i]); rr=Matrix([X,-v])/s2
adj=Matrix([[0,-(x+I*y)],[-(x-I*y),p]]); P=expand(K33*expand(Kp.det())-((k-rr).H*adj*(k-rr))[0]); P=expand(re(expand_complex(P)))
c=Poly(P,X).all_coeffs(); print("(C0): degree in X:",Poly(P,X).degree()," coefficient of X:",factor(c[0]))
m1=re(expand_complex((adj*k)[0])); print("     zero of this coefficient at v=m_1/(ahat x):",simplify(c[0].subs(v,m1*s2/x))==0)

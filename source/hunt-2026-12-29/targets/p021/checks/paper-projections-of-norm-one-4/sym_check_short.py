# Exact check of the short proof in AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-4.md (Section 7.A): Levi matrix of v = -|x^y|^2/(|y||z|^2) at x = t e1 + R e2, y = s e1.
import sympy as sp
t,R,s=sp.symbols('t R s',positive=True); X=sp.symbols('x1:4',real=True); Y=sp.symbols('y1:4',real=True)
xx=sum(a*a for a in X); yy=sum(a*a for a in Y); xy=sum(a*b for a,b in zip(X,Y))
v=-(xx*yy-xy**2)/(sp.sqrt(yy)*(xx+yy)); pt=dict(zip(X,(t,R,0)))|dict(zip(Y,(s,0,0))); q=R**2+s**2+t**2
def H(a,b): return sp.simplify(sp.diff(v,a,b).subs(pt))
# coefficient of a_j conj(a_k): (1/4)[(v_{xj xk}+v_{yj yk}) + i (v_{xj yk}*(-1)... )]; d/dz_j d/dzbar_k = (1/4)(d_xj - i d_yj)(d_xk + i d_yk)
L=sp.Matrix(3,3,lambda j,k: sp.simplify((H(X[j],X[k])+H(Y[j],Y[k])+sp.I*(H(X[j],Y[k])-H(Y[j],X[k])))/4))
c=[('L11',sp.simplify(L[0,0]-2*s*R**4/q**3)),('L12 or its conjugate',sp.simplify(L[0,1]-sp.I*R**3*(R**2+5*s**2+t**2+4*sp.I*s*t)/(2*q**3)),sp.simplify(L[0,1]+sp.I*R**3*(R**2+5*s**2+t**2-4*sp.I*s*t)/(2*q**3))),('L13',L[0,2]),('L23',L[1,2])]
for z in c: print(z)
m22=sp.factor(sp.simplify(-4*s*L[1,1])); m33=sp.factor(sp.simplify(-4*s*L[2,2]))
print('m22 =',m22); print('m33 =',m33)
print('(2-m22) q^3 =',sp.expand(sp.simplify((2-m22)*q**3))); print('(2-m33) q^2 =',sp.expand(sp.simplify((2-m33)*q**2)))
print('m22 q^3 =',sp.expand(sp.simplify(m22*q**3))); print('m33 q^2 =',sp.expand(sp.simplify(m33*q**2)))
A=sp.symbols('A',positive=True)
print('25 q^2 - |R^2+5s^2+t^2+4ist|^2 =',sp.expand(25*q**2-((R**2+5*s**2+t**2)**2+16*s**2*t**2)))
d=sp.expand(sp.simplify(((s*R**4/q**3)*(27-m22)/(4*s)-R**6*((R**2+5*s**2+t**2)**2+16*s**2*t**2)/(4*q**6))*q**6/R**4))
print('det*q^6/R^4 =',d,'; all coefficients >= 0:',all(k>=0 for k in sp.Poly(d,R,s,t).coeffs()))

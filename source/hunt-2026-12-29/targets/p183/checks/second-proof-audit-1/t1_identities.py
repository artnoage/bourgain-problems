# exact symbolic check of the identities (1.3),(1.5), Lemma 1.1 algebra, Lemma 1.2, (2.3)
import sympy as sp
E,l,x,y,th,a,b,c,r,s=sp.symbols('E lambda x y theta alpha beta gamma r s',real=True)
Ap=sp.Matrix([[E-l,-1],[1,0]]); Am=sp.Matrix([[E+l,-1],[1,0]])
J=sp.Matrix([[0,1],[1,0]])
print('A^-1=JAJ', sp.simplify(Ap.inv()-J*Ap*J)==sp.zeros(2), sp.simplify(Am.inv()-J*Am*J)==sp.zeros(2))
print('U', sp.simplify(Am*Ap.inv())); print('L', sp.simplify(Am.inv()*Ap))
w=sp.Matrix([[a,b],[c,-a]]); z=sp.Matrix([sp.cos(th),sp.sin(th)])
q=sp.Matrix.hstack(z,w*z).det()
print('(1.3)', sp.simplify(q-((c-b)/2+(c+b)/2*sp.cos(2*th)-a*sp.sin(2*th))))
M=sp.Matrix([[E+s,-1],[1,0]]); v=sp.Matrix([x,y]); Q=lambda v: v[0]**2-E*v[0]*v[1]+v[1]**2
print('Q id', sp.expand(Q(M*v)-Q(v)-(s*x*(E*x-2*y)+s**2*x**2)))
print('norm id', sp.expand((M*v).dot(M*v)-v.dot(v)-((E+s)*x*(E*x-2*y)+(E+s)*s*x**2)))
U=Am*Ap.inv(); L=Am.inv()*Ap
print('UA_-', sp.simplify(U*Am-Am*Ap.inv()*Am)==sp.zeros(2),'UA_+',sp.simplify(U*Ap-Am)==sp.zeros(2), 'L^-1',sp.simplify(Ap.inv()*Am-L.inv())==sp.zeros(2))
e=sp.Matrix([[0,1],[0,0]]);f=sp.Matrix([[0,0],[1,0]]);h=sp.Matrix([[1,0],[0,-1]])
br=lambda p,q:p*q-q*p
print('brackets', br(e,f)==h, br(h,e)==2*e, br(f,h)==2*f)

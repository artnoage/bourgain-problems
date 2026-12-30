import sympy as sp, numpy as np
t,s=sp.symbols('t s')
eps=sp.Rational(1,1000)
Q=sp.expand(-(s**2-t)**2+eps**2)
P=sp.Poly(sp.expand(Q*s*(s-1)),t,s); fac=[f.as_expr() for f,_ in sp.factor_list(P)[1]]; print("factors",fac)
RR=sp.expand(sp.prod(fac)); disc=sp.factor(sp.discriminant(RR,s)); print("disc",disc)
# exact branches: s=+-sqrt(t+-eps), 0, 1 ; second derivatives have constant sign wherever they are real:
for a in (eps,-eps):
    print("s=sqrt(t+(%s)): s''="%a, sp.simplify(sp.diff(sp.sqrt(t+a),t,2)))
cf=[sp.lambdify(t,c,'numpy') for c in sp.Poly(RR,s).all_coeffs()]
q=sorted(set([0.0,1.0]+[float(r) for r in sp.real_roots(sp.Poly(disc,t)) if 0<r<1])); print("T1",q)
for a,b in zip(q[:-1],q[1:]):
    T=np.linspace(a,b,43)[1:-1]
    br=[np.sort((lambda r:r[np.abs(r.imag)<1e-7].real)(np.roots([float(c(tt)) for c in cf]))) for tt in T]
    print((a,b),"numbers of real roots",set(map(len,br)))
    br=np.array(br)
    for j in range(br.shape[1]):
        d=np.diff(br[:,j],2); print("   branch",j,"mid value %.4f"%br[20,j],"second differences in [%.3e, %.3e]"%(d.min(),d.max()))

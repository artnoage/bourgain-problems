# Section 7: all critical zeros at C_* by elimination (Groebner basis over Q), independent of (3.2)-(3.4).  Auditor B.
from sympy import *
d1,d2,z,W = symbols('d1 d2 z W')
Cs = Matrix([[-1,-2,-2],[-2,2,-1],[-2,-1,2]])/3
d0 = 1/(d1*d2)
Delta = expand((eye(3)-z*diag(d0,d1,d2)*Cs).det())
print("Delta =", Delta)
E = [together(Delta), together(d1*diff(Delta,d1)), together(d2*diff(Delta,d2))]
N = [numer(e) for e in E]
# saturate by z d1 d2
G = groebner(N+[1-W*z*d1*d2], W, d1, d2, z, order='lex')
last = [g for g in G.exprs if g.free_symbols <= {z}]
print("elimination ideal in z:", [factor(g) for g in last])
print("Groebner basis size", len(G.exprs))
# list of all solutions
sols = solve([g for g in G.exprs if W not in g.free_symbols], [d1,d2,z], dict=True)
print(len(sols), "solutions (complex):")
D3 = diag(d0,d1,d2)
for s in sols:
    v = {k: complex(N_) for k, N_ in ((k, s[k].evalf()) for k in s)}
    zz, a, b = v[z], v[d1], v[d2]
    import cmath, numpy as np
    A = np.diag([1/(a*b), a, b])@np.array(Cs.tolist(), dtype=float)
    ev = np.linalg.eigvals(A); mult = int(sum(abs(ev-1/zz) < 1e-6))
    # Hessian of theta: via Hessian of Delta in log-variables (k1,k2)
    H = hessian(Delta.subs({d1:exp(I*symbols('k1'))*a, d2:exp(I*symbols('k2'))*b, z:zz}), (symbols('k1'),symbols('k2'))).subs({symbols('k1'):0,symbols('k2'):0})
    dh = complex(H.det().evalf())
    print("  z=%.4f%+.4fi z^3=%.3f%+.3fi |d1|=%.4f |d2|=%.4f arg/pi=(%.4f,%.4f) multiplicity of the eigenvalue %d  det Hess = %.5f%+.5fi" % (zz.real, zz.imag, (zz**3).real, (zz**3).imag, abs(a), abs(b), cmath.phase(a)/np.pi, cmath.phase(b)/np.pi, mult, dh.real, dh.imag))

"""Lemma 2: ||T_1^2|| does not depend on E.  Proof: T_1 = S_E P C U with C g = rho*g, U f(w)=|w|^{-1}f(1/w), P parity, S_E shift
(U, P, S_E unitary).  P C = C~ P with C~ g = rho~*g, rho~(x)=rho(-x), and C~ commutes with S_E.  Hence
T_1^2 = S_E P (C U C~) S_E P U and ||T_1^2|| = ||C U C~|| for every E.
Small numerical check of the two operator identities on test functions (Gaussian quadrature), rho uniform on [-B,B]."""
import numpy as np
from numpy.polynomial.legendre import leggauss
xg, wg = leggauss(80)
B = 1.5
rho = lambda s: np.where(np.abs(s) <= B, 1/(2*B), 0.0)
f = lambda y: np.exp(-(y-0.3)**2)*(1+0.5*y)*y**2          # smooth, vanishes at 0: no singularity of |y|^{-1}
U = lambda F: (lambda w: F(1/w)/np.abs(w))
C = lambda F: (lambda x: sum(w*F(x-B*t) for t, w in zip(xg, wg))/2)   # rho*F
def T1(F, E):
    # int rho(E-x-1/y)|y|^{-1}F(y)dy, substitution y=1/w: int rho(E-x-w) F(1/w)/|w| dw, w=E-x-B t
    return lambda x: sum(w*F(1/(E-x-B*t))/np.abs(E-x-B*t) for t, w in zip(xg, wg))/2
x = np.linspace(4.0, 6.0, 5)
for E in (0.0, 0.8, 2.1):
    lhs = T1(f, E)(x); rhs = C(U(f))(E-x)                 # S_E P C U f (x) = (C U f)(E-x)
    print(f"E={E}: max|T_1 f - S_E P C U f| = {np.abs(lhs-rhs).max():.1e}")

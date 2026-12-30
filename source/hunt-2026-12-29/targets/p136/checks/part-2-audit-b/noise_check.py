"""Check of my own statement 'values at vs=1e-6 are rounding noise' (NOTES, Step 2).
[S(g0)-S(f_e)/2]/(a* vs sqrt mu) with (i) the old reference integral (quad+brentq, xtol 2e-12) and (ii) Gauss-Legendre+Newton
with 40 and 80 nodes, for several integrator tolerances and starting distances dq0.
Prediction if the offset is an artefact: with (ii) the value is linear in vs, 4.45e-7*(vs/1e-6) for alpha=0.02, and below 3.16e-4 for vs<=1e-4."""
import numpy as np
from scipy.integrate import solve_ivp
import one_crossing as oc
from one_crossing import Model, R
def S_GL(M, f, n=40):
    x, w = np.polynomial.legendre.leggauss(n); q = np.pi/2+(x+1)*np.pi/4; w = w*np.pi/4; s2 = np.sin(q)**2
    c = M.mu*(1+M.vs*f)*s2; v = np.sqrt(c/10)
    for _ in range(100):
        m = (1-v*v)*(1-9*v*v)**3; dm = -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
        d = (10*v*v-c*m)/(20*v-c*dm); v = v-d
        if np.max(np.abs(d)) < 1e-17: break
    return float(np.dot(w, v))
orig = oc.solve_ivp
def with_tol(rtol, atol):
    def f(*a, **k): k.update(rtol=rtol, atol=atol); return orig(*a, **k)
    return f
print("vs     alpha  rtol    dq0    old reference   GL40          GL80         [allowed 3.16e-4]   abs. offset old-GL40")
for al in (0.02, 0.1, np.pi/4):
    for vs in (1e-6, 1e-5, 1e-4, 1e-3):
        for rtol, atol in ((1e-12, 1e-17), (1e-13, 1e-18), (3e-14, 1e-19)):
            oc.solve_ivp = with_tol(rtol, atol)
            M = Model(vs=vs); e = (np.cos(al), np.sin(al)); A1, A2, _, _ = M.A(0, R*e[0], R*e[1]); a = min(A1, A2); fe = -(A1+A2)
            u = a*vs*np.sqrt(M.mu); S0 = M.at(0.0, np.pi, np.pi, al)[0]
            so, s4, s8 = M.Sf(fe), S_GL(M, fe), S_GL(M, fe, 80)
            print(f"{vs:.0e}  {al:.3f}  {rtol:.0e}  1e-7   {(S0-so)/u: .3e}     {(S0-s4)/u: .3e}   {(S0-s8)/u: .3e}                       {so-s4: .2e}")

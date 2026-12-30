"""Pointwise lower bound of my second derivation against the true minimal excess, with the accurate reference integral S_GL
(replaces the comparison in one_crossing.py, whose reference integral had a constant error -4.2e-14, see noise_check.py):
   S_e^+(g) >= 1/2 S(f_e + A_b(1+cos phi_b(0,X_0)) - eta_b) + c_*|Q_0|^2/2,  eta_b = 20 A_b kap_b/sqrt(mu) + 3e-4 a_*,  b=1,2  (c_*=0 here)."""
import numpy as np
from one_crossing import Model, R
from noise_check_fn import S_GL
M = Model(); unit = M.vs*np.sqrt(M.mu)
for al in (0.02, 0.1, 0.4, np.pi/4):
    e = (np.cos(al), np.sin(al)); A1, A2, _, _ = M.A(0, R*e[0], R*e[1]); a = min(A1, A2); fe = -(A1+A2)
    eta = [20*A1*M.k1/np.sqrt(M.mu)+3e-4*a, 20*A2*M.k2/np.sqrt(M.mu)+3e-4*a]
    rng = np.random.default_rng(1)
    pts = [(0.0, np.pi, f) for f in np.linspace(0, 2*np.pi, 13)]+[(0.0, f, np.pi) for f in np.linspace(0, 2*np.pi, 13)]
    pts += [(rng.uniform(-1, 1)*2e-5, rng.uniform(0, 2*np.pi), rng.uniform(0, 2*np.pi)) for _ in range(30)]
    d, gain = [], []; S0 = M.at(0.0, np.pi, np.pi, al)[0]
    for Q0, f1, f2 in pts:
        S = M.at(Q0, f1, f2, al)[0]; lb = max(S_GL(M, fe+A1*(1+np.cos(f1))-eta[0]), S_GL(M, fe+A2*(1+np.cos(f2))-eta[1])); d.append((S-lb)/(a*unit))
        if max(1+np.cos(f1), 1+np.cos(f2)) >= .05: gain.append((S-S0)/(a*unit))
    print(f"alpha={al:.3f} a*={a:.5f} eta/a*=({eta[0]/a:.1e},{eta[1]/a:.1e}): min (S-bound)/(a* vs sqrt mu) = {min(d):+.2e} (predicted at g°: {min(eta)/a*0.158:+.1e}); min gain = {min(gain):.4f} (needed 0.003)", flush=True)

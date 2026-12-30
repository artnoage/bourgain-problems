"""Second run of the one-crossing model: resolution of (10.25) and of Lemma 10.8 near the threshold 1+cos f=0.05;
also the role of the condition Delta>=2|zeta|^2 (item 14 of the guide): vs is varied."""
import numpy as np
from one_crossing import *
print(" vs      alpha   a*         [S(g0)-S(f_e)/2]/(a* vs sqrt mu)   allowed by (10.25): 0.002/(2 sqrt10)=%.2e" % (0.002/2/np.sqrt(10)))
for vs in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1):
    M = Model(vs=vs); unit = vs*np.sqrt(M.mu)
    for al in (0.02, 0.1, np.pi/4):
        e = (np.cos(al), np.sin(al)); A1, A2, _, _ = M.A(0, R*e[0], R*e[1]); astar = min(A1, A2); fe = -(A1+A2)
        S0, z0, _, r0 = M.at(0.0, np.pi, np.pi, al)
        print(f"{vs:.0e}  {al:.3f}  {astar:.5f}   {(S0-M.Sf(fe))/(astar*unit): .3e}")
print("gain (S(g)-S(g0))/(a* vs sqrt mu) for phases with 1+cos f_b slightly above 0.05 (hypothesis of Lemma 10.8); theory 0.158*0.05=%.5f, needed 0.003" % (0.05/2/np.sqrt(10)))
fth = np.pi+np.arccos(1-0.0501)
for al in (0.02, 0.1, 0.4, np.pi/4):
    M = Model(vs=1e-5); unit = M.vs*np.sqrt(M.mu)
    e = (np.cos(al), np.sin(al)); A1, A2, _, _ = M.A(0, R*e[0], R*e[1]); astar = min(A1, A2)
    S0, *_ = M.at(0.0, np.pi, np.pi, al)
    out = []
    for f1, f2 in ((np.pi, fth), (fth, np.pi), (np.pi, 2*np.pi-fth), (2*np.pi-fth, np.pi)):
        S, *_ = M.at(0.0, f1, f2, al); out.append((S-S0)/(astar*unit))
    print(f"alpha={al:.3f}: ", np.round(out, 5))
print("dependence on Q0 (lock): [S(Q0)-S(0)] / (Q0^2/2) should be about c_lock = sqrt(8k^2 w):", np.sqrt(8*4*2e-3))
M = Model(vs=1e-5)
for Q0 in (1e-4, 3e-4, 1e-3, 3e-3):
    S, *_ = M.at(Q0, np.pi, np.pi, 0.4); S0, *_ = M.at(0., np.pi, np.pi, 0.4)
    print(Q0, 2*(S-S0)/Q0**2)

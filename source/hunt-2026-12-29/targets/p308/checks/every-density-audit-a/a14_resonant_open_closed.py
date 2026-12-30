# Direct check of "closed"/"open" for the resonant front of a12_resonant_front.py (L = 24, K = 20): full matrices on V* and V'*.
# Expected: V' = Q minus front is closed (max |G(Y',f')| of the order of the width of v_R - v0_R), Q itself is not closed for the potentials tried.
import numpy as np
from pool import Design
from geom import Shape, nb
L, K, nu = 24, 20, 0.8
c = (1, 1)
D = Design(L, K, nu, wfac=1e-1, g0=0.0)
sh = D.sh; Z = sh.Z; iz = {z: i for i, z in enumerate(Z)}; nz = len(Z)
R = sh.front[c]; Vp = sh.cut(c); Zp = Vp.Z
rng = np.random.default_rng(11)
ends = [(L, L-K-1), (L-K-1, L)]; nxt = [(L, L-K-2), (L-K-2, L)]
oth = np.array([0.0 if (z in R or z in ends or z in nxt) else 1.0 for z in Z])
W = rng.normal(size=(nz, nz)); W = (W+W.T)/2*np.outer(oth, oth)
rho = np.zeros(nz); rho[iz[ends[0]]] = 0.6; rho[iz[ends[1]]] = 0.3
Th = 0.3*W+1j*(np.outer(rho, rho)+0.1*np.diag(oth))
for x in R: Th[iz[x], iz[x]] = D.v0z[iz[x]]
for z in nxt: Th[iz[z], iz[z]] = 1e8
def Gmax(shape, Theta, pot):
    S = [x for x in shape.V if x != (0, 0)]; ix = {x: i for i, x in enumerate(S)}; n = len(S)
    N = np.zeros((n, n), complex)
    for x in S:
        i = ix[x]; N[i, i] = pot[x]
        for y in nb(x):
            if y in ix: N[i, ix[y]] = 1
    jz = [ix[z] for z in shape.Z]
    N[np.ix_(jz, jz)] -= Theta
    rhs = np.zeros((n, len(shape.front[c])), complex)
    for k, x in enumerate(shape.front[c]): rhs[ix[x], k] = 1
    G = np.linalg.solve(N, rhs)
    return abs(G[[ix[y] for y in shape.Y]]).max()
v0 = {x: D.v0[x]-D.E for x in sh.V}
for wR in (1e-2, 1e-4, 1e-6):
    vR = np.array([v0[x] for x in R])+wR*rng.uniform(0.3, 1, size=len(R))
    ir = [iz[x] for x in R]
    C = np.array([[(1.0 if y in nb(z) else 0.0)-(Th[iz[z], iz[y]] if z in iz else 0) for y in R] for z in Zp])
    T0 = np.array([[Th[iz[z], iz[z2]] if (z in iz and z2 in iz) else 0 for z2 in Zp] for z in Zp])
    Thp = T0+C@np.linalg.solve(np.diag(vR)-Th[np.ix_(ir, ir)], C.T)
    print('v_R - v0_R ~ %.0e: V\': max|G(Y\',f\')| at the design values %.2e' % (wR, Gmax(Vp, Thp, v0)), flush=True)
m = [Gmax(sh, Th, v0)]
for k in range(12):
    pot = {x: rng.uniform(-5, 5) for x in sh.V}
    m.append(Gmax(sh, Th, pot))
print('Q: max|G(Y,f)| at the design values %.2e; over 12 random v in [E-5,E+5]: min %.2e' % (m[0], min(m[1:])))

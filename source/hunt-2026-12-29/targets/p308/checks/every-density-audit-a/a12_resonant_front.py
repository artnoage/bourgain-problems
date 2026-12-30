# Explicit example 2: the "resonant front".  Theta_RR = diag(v0_x - E) on the front R of one corner (real), no other coupling of R,
# Dirichlet conditions (Theta = 1e8) at the two side sites next to the future front of V' = V minus R, source at the two ends of that front.
# For potentials v_R within w of v0_R the equations at R say psi(x'_m)+psi(x'_{m+1}) = O(w): the corner is closed for V' with strength 1/w,
# but it is open for V = Q.  Prediction: |t| ~ w |r| for BOTH shapes (t does not depend on the choice of the shape), i.e. a factor of the
# size of the width of the law is really lost at the boundary; this is allowed by Prop. 5.3 (exp(-C (log L)^2) << w = L^{-D_1}).
# (L = 24, K = 20; v_R is recovered by repeating the first draws of Design.sample.)
import numpy as np
from pool import Design
from geom import Shape, nb
L, K, nu = 24, 20, 0.8
c = (1, 1)
for wfac in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
    D = Design(L, K, nu, wfac=wfac, g0=0.0)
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
    r = np.linalg.solve(np.eye(nz)-1j*Th, rho.astype(complex))
    ir = [iz[x] for x in R]
    C = np.array([[(1.0 if y in nb(z) else 0.0)-(Th[iz[z], iz[y]] if z in iz else 0) for y in R] for z in Zp])
    T0 = np.array([[Th[iz[z], iz[z2]] if (z in iz and z2 in iz) else 0 for z2 in Zp] for z in Zp])
    a1, a2 = [], []
    for k in range(16):
        st = rng.bit_generator.state
        dz = np.array([rng.uniform(-D.w[z], D.w[z]) for z in Z])       # the first draws of sample(); g0 = 0: no gaps
        rng.bit_generator.state = st
        S, b, cal, cs, Ns = D.sample(rng)
        G = np.linalg.inv(S-Th); bG = b@G; X = cal+bG@b; t = -(bG@rho)/(X+1j)
        a1.append(abs(t)/np.linalg.norm(r))
        DR = np.diag(D.v0z[ir]+dz[ir])-Th[np.ix_(ir, ir)]               # front sites are not neighbours of each other
        Thp = T0+C@np.linalg.solve(DR, C.T)
        rhop = np.array([rho[iz[z]] if z in iz else 0 for z in Zp])-C@np.linalg.solve(DR, rho[ir].astype(complex))
        rp = np.linalg.solve(np.eye(len(Zp))-1j*Thp, rhop)
        a2.append(abs(t)/np.linalg.norm(rp))
    wm = [D.w[x] for x in R]
    print('widths on the front %.1e ... %.1e: |t|/|r| for V = Q: median %.2e (min %.1e, max %.1e);  |t|/|r\'| for V\': median %.2e;  median/(max width) = %.2e'
          % (min(wm), max(wm), np.median(a1), min(a1), max(a1), np.median(a2), np.median(a1)/max(wm)), flush=True)

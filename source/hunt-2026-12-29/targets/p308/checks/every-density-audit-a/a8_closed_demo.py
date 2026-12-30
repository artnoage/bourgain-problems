# Closed corner of strength tau: |t|/|r| for the shape Q goes to 0 with 1/tau (no bound of the form of Prop. 5.3 can hold for Q),
# while for V = Q minus front the quotient |t|/|r'| stays bounded below - for all sampled potentials.  (L = 24, K = 20.)
import numpy as np, sys
from pool import Design
from geom import Shape, nb, CORN
L, K, nu = 24, 20, 0.8
rng = np.random.default_rng(5)
D = Design(L, K, nu)
sh = D.sh; Z = sh.Z; iz = {z: i for i, z in enumerate(Z)}; nz = len(Z)
c = (1, 1); f = sh.front[c]; R = f
Vp = sh.cut(c)
Zp = Vp.Z
def exterior(tau):
    U = []
    for i in range(K):
        q = np.zeros(nz); q[iz[f[i]]] = q[iz[f[i+1]]] = 1; U.append(q)
    for z in [(L, L-K-1), (L-K-1, L)]:            # the two side sites next to the ends of the front: Dirichlet
        q = np.zeros(nz); q[iz[z]] = 1; U.append(q)
    Q, _ = np.linalg.qr(np.array(U).T)
    alt = np.zeros(nz)
    for i, x in enumerate(f): alt[iz[x]] = (-1)**i
    rho = alt/np.linalg.norm(alt)*0.7
    W = rng.normal(size=(nz, nz)); W = (W+W.T)/2
    side = np.zeros(nz)
    for z in Z:
        if z not in f: side[iz[z]] = 1
    Pside = np.outer(side, side)
    Th = tau*Q@Q.T+0.3*W*Pside+1j*(np.outer(rho, rho)+0.1*np.diag(side))
    return Th, rho.astype(complex)
state = rng.bit_generator.state
for tau in (1e1, 1e2, 1e3, 1e4, 1e6):
    rng.bit_generator.state = state
    Th, rho = exterior(tau)
    r = np.linalg.solve(np.eye(nz)-1j*Th, rho)
    q1, q2, clos = [], [], []
    for k in range(12):
        S, b, cal, cs, Ns = D.sample(rng)
        # random potentials on the front: replace the narrow law by a broad one in [E-5,E+5]  (S contains v_z - E on the diagonal)
        vR = rng.uniform(-5, 5, size=len(R))
        for i, x in enumerate(R): S[iz[x], iz[x]] += vR[i]-D.v0z[iz[x]]
        G = np.linalg.inv(S-Th)
        bG = b@G
        X = cal+bG@b
        t = -(bG@rho)/(X+1j)
        q1.append(abs(t)/np.linalg.norm(r))
        # eliminate the front: exterior of V'
        ir = [iz[x] for x in R]
        A_RR = np.array([[1.0 if y in nb(x) else 0.0 for y in R] for x in R])+np.diag(vR)-Th[np.ix_(ir, ir)]
        C = np.array([[(1.0 if y in nb(z) else 0.0)-(Th[iz[z], iz[y]] if z in iz else 0) for y in R] for z in Zp])
        T0 = np.array([[Th[iz[z], iz[z2]] if (z in iz and z2 in iz) else 0 for z2 in Zp] for z in Zp])
        Thp = T0+C@np.linalg.solve(A_RR, C.T)
        rhop = np.array([rho[iz[z]] if z in iz else 0 for z in Zp])-C@np.linalg.solve(A_RR, rho[ir])
        rp = np.linalg.solve(np.eye(len(Zp))-1j*Thp, rhop)
        q2.append(abs(t)/np.linalg.norm(rp))
        assert np.linalg.eigvalsh(Thp.imag).min() > -1e-9
    print('tau %.0e: |t|/|r| for Q: median %.2e max %.2e;   |t|/|r\'| for V = Q minus front: median %.2e min %.2e' % (tau, np.median(q1), np.max(q1), np.median(q2), np.min(q2)))

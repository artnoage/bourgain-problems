# Sections 5.2-5.4 and 6 on a true strip Z x Z_W (cyclic direction), E=0, V^0=-5 outside C (gap), C={|y|<=3} minus corners.
# Exterior: random real potentials, random ports, and exteriors tuned to be nearly singular.
import numpy as np
from scipy.linalg import eigh
rng = np.random.default_rng(99)
E = 0.; Vout = -5.; R = 3; w = 0.05; v2 = -1.3; z = v2 - 1j * w
inC = lambda p: max(abs(p[0]), abs(p[1])) <= R and not (abs(p[0]) == R and abs(p[1]) == R)

def build(pts, wrap=None):
    ix = {p: i for i, p in enumerate(pts)}; A = np.zeros((len(pts),) * 2)
    for p in pts:
        for q in ((p[0] + 1, p[1]), (p[0], p[1] + 1)):
            if wrap and q[1] > wrap[1]: q = (q[0], wrap[0])
            if q in ix: A[ix[p], ix[q]] += 1; A[ix[q], ix[p]] += 1
    return ix, A
C = sorted([(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1) if inC((a, b))], key=lambda p: p != (0, 0)); nC = len(C); iE = C.index((1, 0))
big = C + [(a, b) for a in range(-16, 17) for b in range(-16, 17) if not inC((a, b))]
_, AB = build(big)
HB = AB[nC:, nC:] + (Vout - E) * np.eye(len(big) - nC)
GB = np.linalg.inv(HB)
Z0 = E * np.eye(nC) - AB[:nC, :nC] + AB[:nC, nC:] @ GB @ AB[nC:, :nC]; Z0 = (Z0 + Z0.T) / 2
nu = np.arccosh(5 / 2 - 1)
# a kernel vector with all components non-zero: choose generic potentials on C near a constant and solve for one of them
while True:
    Vc = -1.5 + .8 * rng.uniform(-1, 1, nC); M = np.diag(Vc) - Z0
    Mi = np.linalg.inv(M); Vc[0] -= 1 / Mi[0, 0]           # makes det = 0
    M = np.diag(Vc) - Z0; ev, U = np.linalg.eigh(M); psi = U[:, np.abs(ev).argmin()]
    if abs(Vc[0]) < 3.9 and Vc[0] < 0 and np.abs(psi).min() > 2e-2 * np.abs(psi[0]): break
phi0 = psi / psi[0]
print("design example: |C|=%d, second eigenvalue %.2f, min|phi^0_b|=%.3f, max=%.2f, V_0^0=%.2f" % (nC, np.sort(np.abs(ev))[1], np.abs(phi0).min(), np.abs(phi0).max(), Vc[0]))
Vb = lambda ph, Zs: (Zs @ ph) / ph
# 5.4: derivative formula, e-lines
M0 = np.diag(Vc) - Z0; e54 = 0
ph = phi0.copy(); ph[1:] += 1e-3 * rng.uniform(-1, 1, nC - 1); V_ = Vb(ph, Z0); Mm = np.diag(V_) - Z0
for b1 in range(1, nC):
    h = 1e-6; pp = ph.copy(); pm = ph.copy(); pp[b1] += h; pm[b1] -= h
    e54 = max(e54, np.abs((Vb(pp, Z0) - Vb(pm, Z0))[1:] / (2 * h) + Mm[1:, b1] / ph[1:]).max())
pp = ph.copy(); pp[iE] += .3
print("5.4: dV_b/dphi_b' = -M_bb'/phi_b error %.1e ; e-line: c(phi+t e)-c(phi)+t = %.1e ; M phi=0: %.1e ; |M0_F'F'^-1| = %.1f" % (e54, (Z0 @ pp)[0] - (Z0 @ ph)[0] + .3, np.abs(Mm @ ph).max(), np.linalg.norm(np.linalg.inv(M0[1:, 1:]), 2)))

err = dict(ImXi=0, i_CC=0, i_jb=0, i_jy=0, det=0, ii_q=0, ii_X=0, Xiv=0, qv=0, u2=0, dgdv=0, rot=0, Xie=0, kape=0)
rows = []
for l in (5, 6, 7, 8):
    Wd = 2 * l + 7; half = (Wd - 1) // 2; La = l + 4
    S = [(a, b) for a in range(-La, La + 1) for b in range(-half, half + 1)]
    I = [p for p in S if max(abs(p[0]), abs(p[1])) <= l]
    isI = set(I); nb = lambda p: [(p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)]
    Y1 = sorted({q for p in I for q in nb(p)} - isI); Y2 = sorted({q for p in Y1 for q in nb(p)} - isI - set(Y1)); Zr = Y1 + Y2; N = len(Zr)
    assert N == 16 * l + 12 and len(I) + N == (2 * l + 1) ** 2 + 16 * l + 12
    Ib = [p for p in I if not inC(p)]; Rset = isI | set(Zr); X_ = [p for p in S if p not in Rset]
    pts = C + Ib + Zr + X_; ix, A = build(pts, wrap=(-half, half)); n = len(pts); assert A.max() == 1
    for p in list(isI) + Y1:           # no site of I u Y_1 has a neighbour outside R
        assert all(pts[k] in Rset for k in np.where(A[ix[p]])[0])
    iIb = np.arange(nC, nC + len(Ib)); iZ = np.arange(nC + len(Ib), nC + len(Ib) + N); iX = np.arange(iZ[-1] + 1, n)
    mx = 0
    for t in range(24):
        # interior within h_0 of V^0
        dV = np.full(n, 0., complex); vI = Vout + .05 * rng.uniform(-1, 1, len(Ib)); dV[iIb] = vI
        kind = t % 4
        dV[iX] = rng.uniform(-4, 4, len(iX)) * (1 if kind < 3 else 1e3 * (rng.random(len(iX)) < .5))
        if kind == 1:
            pr = rng.random(len(iX)) < .1; dV[iX[pr]] -= 1j * 10 ** rng.uniform(-3, 2, pr.sum())
        dV[iZ] = z
        # Z^sharp: V on I^flat, V^0 outside I
        dB = np.full(len(big) - nC, Vout); pos = {p: k for k, p in enumerate(big[nC:])}
        for p, v in zip(Ib, vI): dB[pos[p]] = v
        HS = AB[nC:, nC:] + np.diag(dB - E); GAS = np.linalg.solve(HS, AB[nC:, :nC]); Zs = E * np.eye(nC) - AB[:nC, :nC] + AB[:nC, nC:] @ GAS; Zs = (Zs + Zs.T) / 2
        def env(dd):
            Go = np.linalg.inv(A[nC:, nC:] + np.diag(dd[nC:] - E)); GA = Go @ A[nC:, :nC]
            return Go, E * np.eye(nC) - A[:nC, :nC] + A[:nC, nC:] @ GA - Zs, -GA
        if kind == 2:       # tune one exterior potential so that the exterior alone is singular (resonant)
            y = iX[rng.integers(len(iX))]; iXX = iX; Hx = A[np.ix_(iXX, iXX)] + np.diag(dV[iXX] - E); g = np.linalg.inv(Hx)[list(iXX).index(y)][list(iXX).index(y)]; dV[y] -= 1 / g - 1e-9
        Go, Xi, kap = env(dV); mx = max(mx, np.linalg.norm(Xi, 2))
        # identity of the proof of Lemma 6.2: Xi_* = r^a.G r^b - r^a.psi^b
        ps = np.zeros((n - nC, nC), complex)
        for k, p in enumerate(pts[nC:]):
            if p in isI or p in set(Y1): ps[k] = -GAS[pos[p]]
        r = (A[nC:, nC:] + np.diag(dV[nC:] - E)) @ ps + A[nC:, :nC]
        supp = np.where(np.abs(r).max(1) > 1e-12)[0]; assert set(supp) <= set(iZ - nC)
        err['rot'] = max(err['rot'], np.abs(Xi - (r.T @ Go @ r - r.T @ ps)).max() / np.exp(-2 * nu * l))
        sg_a = -dV[nC:].imag; ImXi = (Xi - Xi.conj().T) / 2j
        err['ImXi'] = max(err['ImXi'], np.abs(ImXi - (kap.conj().T * sg_a) @ kap).max() / np.abs(Xi).max())
        err['Xie'] = max(err['Xie'], np.abs(Xi[iE]).max()); err['kape'] = max(err['kape'], np.abs(kap[:, iE]).max())
        # Lemma 6.1 with random real ring potentials
        d2 = dV.copy(); d2[iZ] = v2 + w * np.tan(rng.uniform(-1.5, 1.5, N)); y = iZ[rng.integers(N)]
        sg = 10 ** rng.uniform(-6, -1); ph = phi0.copy(); ph[1:] += .01 * rng.uniform(-1, 1, nC - 1); V_ = Vb(ph, Zs); d2[:nC] = V_; d2[0] -= 1j * sg
        inv = lambda dd: np.linalg.inv(A + np.diag(dd - E))
        G = inv(d2); Go, Xi, kap = env(d2); M = np.diag(V_) - Zs; e0 = np.eye(nC)[0]; X = M - Xi - 1j * sg * np.outer(e0, e0); q = 1 / G[0, 0]
        Xin = np.linalg.inv(X); rel = lambda a, b: np.abs(a - b).max() / np.abs(b).max()
        err['i_CC'] = max(err['i_CC'], rel(Xin, G[:nC, :nC])); err['i_jb'] = max(err['i_jb'], rel(kap @ Xin, G[nC:, :nC]))
        err['i_jy'] = max(err['i_jy'], rel(Go + kap @ Xin @ kap.T, G[nC:, nC:]))
        s1, l1 = np.linalg.slogdet(X); s2, l2 = np.linalg.slogdet(X[1:, 1:]); err['det'] = max(err['det'], abs(s1 / s2 * np.exp(l1 - l2) / q - 1))
        Nn = np.zeros((nC, nC), complex); Nn[1:, 1:] = np.linalg.inv(X[1:, 1:]); pt = ph + Nn @ Xi @ ph
        err['ii_q'] = max(err['ii_q'], abs((-1j * sg - ph @ Xi @ ph - (Xi @ ph) @ Nn @ (Xi @ ph)) / q - 1)); err['ii_X'] = max(err['ii_X'], rel(np.outer(pt, pt) / q + Nn, Xin))
        v = d2[y].real; dz = d2.copy(); dz[y] = z; Goz, Xz, kz = env(dz); k0 = y - nC; zo = z - 1 / Goz[k0, k0]; k = (z - zo) * kz[k0]; Rf = lambda v: (z - v) / ((v - zo) * (z - zo))
        cond = np.linalg.norm(Goz, 2) * np.linalg.norm(A[nC:, nC:] + np.diag(dz[nC:] - E), 2)
        if zo.imag < 0: print("   note: Im zeta0 = %.2e, |zeta0-z|=%.2e, cond=%.1e, kind=%d  (negative only at rounding level?)" % (zo.imag, abs(zo - z), cond, kind))
        assert zo.imag > -1e-13 * cond * max(1, abs(zo - z)) ** 2
        err['Xiv'] = max(err['Xiv'], np.abs(Xi - Xz - Rf(v) * np.outer(k, k)).max() / max(np.abs(Xi).max(), np.abs(Xz).max()))
        Xx = M - Xz - 1j * sg * np.outer(e0, e0); Nz = np.zeros((nC, nC), complex); Nz[1:, 1:] = np.linalg.inv(Xx[1:, 1:]); pz = ph + Nz @ Xz @ ph
        qz = -1j * sg - ph @ Xz @ ph - (Xz @ ph) @ Nz @ (Xz @ ph); pp_ = (k @ pz) ** 2; bb = k @ Nz @ k; qv = qz - pp_ * Rf(v) / (1 - bb * Rf(v))
        err['qv'] = max(err['qv'], abs(qv / q - 1)); u2 = sg * abs(G[y, 0]) ** 2
        err['u2'] = max(err['u2'], abs(sg * abs(pp_) / (abs(v - zo) ** 2 * abs(1 - bb * Rf(v)) ** 2 * abs(qv) ** 2) / u2 - 1))
        dp = d2.copy(); dm = d2.copy(); h = 1e-6 * abs(1 / (abs(G[y, y]) + 1)); dp[y] += h; dm[y] -= h
        err['dgdv'] = max(err['dgdv'], abs(abs(sg * (inv(dp)[0, 0] - inv(dm)[0, 0]) / (2 * h)) / u2 - 1))
    rows.append((l, N, mx, mx / (N * np.exp(-2 * nu * l)), len(S)))
print("Lemma 6.1/6.2 identities, max relative errors:", {k: "%.0e" % v for k, v in err.items()})
for r_ in rows: print("   l=%d N=%d  sup||Xi_*||=%.2e   /(N e^{-2 nu l}) = %.3f   (%d sites)" % r_)

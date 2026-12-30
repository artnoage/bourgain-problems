# Section 4: (a) trace formulas of Lemma 4.1(1); (b) covering claim (2) for increasing K; (c) Lemma 4.3 Steps 2-5 on a lattice
# with a genuine exterior (V=-5 outside C, E=0, so that E is in a gap), direct tests of: |v*-v_1|<=K/R, p_i=||1_{C_i}psi||^2,
# |det DX^{(l)}|=p_l, five-colour inequality, dw/dV_y=-eta_y^2, non-vanishing of the kernel vector.
import numpy as np, itertools
rng = np.random.default_rng(7)

# (a)
err = 0
for t in range(2000):
    lam = rng.uniform(.05, 2); eps = rng.uniform(.01, 1); n = rng.integers(1, 40)
    T0 = np.array([[lam, -1.], [1, 0]]); T1 = np.array([[lam * np.exp(eps), -1.], [1, 0]]); be = lam * (np.exp(eps) - 1)
    if lam * np.exp(eps) >= 2: continue
    t0, t1 = np.arccos(lam / 2), np.arccos(lam * np.exp(eps) / 2)
    P0 = np.linalg.matrix_power(T0, n); P1 = np.linalg.matrix_power(T1, n)
    s0, s1 = (n + 1) * t0, (n + 1) * t1
    err = max(err, abs(np.trace(T1 @ P0) - (2 * np.cos(s0) + be / np.sin(t0) * np.sin(s0))) / (1 + be / np.sin(t0)),
              abs(np.trace(T0 @ P1) - (2 * np.cos(s1) - be / np.sin(t1) * np.sin(s1))) / (1 + be / np.sin(t1)),
              abs(P0[0, 0] - np.sin((n + 1) * t0) / np.sin(t0)) * np.sin(t0))
print("(a) trace formulas, max scaled error %.1e" % err)

# (b) thin spectrum for small eps as well: eps=0.2, lambda_0=0.3
for eps, lam0 in ((.5, .5), (.25, .4)):
    lam = np.linspace(lam0, 2, 1501)
    def trw(word):
        a, b, c, d = np.ones_like(lam), np.zeros_like(lam), np.zeros_like(lam), np.ones_like(lam)
        for j in word:
            x = lam * np.exp(j * eps)
            a, b, c, d = x * a - c, x * b - d, a, b
        return np.abs(a + d)
    words = []
    for n in range(1, 60):
        words += [(1,) + (0,) * n, (0,) + (1,) * n]
    words += [(1,)]
    tr = np.array([trw(w) for w in words]); eta0 = 0.02
    left = np.ones(len(lam), bool); ch = []
    while left.any():
        gain = ((tr > 2 + eta0) & left).sum(1); k = gain.argmax()
        if gain[k] == 0: break
        ch.append(words[k]); left &= ~(tr[k] > 2 + eta0)
    print("(b) eps=%.2f lam0=%.2f: %d words of the two families cover [lam0,2] with |tr|>%.2f, uncovered grid points %d" % (eps, lam0, len(ch), 2 + eta0, left.sum()))
    for K in (2, 4, 8, 16):
        p = np.array([j for w in ch for _ in range(K) for j in w]); P = len(p)
        if P > 6000: continue
        # measure of {|tr monodromy|<=2} on a fine grid, via scaled products
        lf = np.linspace(lam0, 2, 6001); a, b, c, d = np.ones_like(lf), np.zeros_like(lf), np.zeros_like(lf), np.ones_like(lf); lg = np.zeros_like(lf)
        for j in p:
            x = lf * np.exp(j * eps); a, b, c, d = x * a - c, x * b - d, a, b
            s = np.maximum.reduce([abs(a), abs(b), abs(c), abs(d)]); a, b, c, d = a / s, b / s, c / s, d / s; lg += np.log(s)
        ins = (np.log(np.abs(a + d) + 1e-300) + lg) <= np.log(2)
        print("      K=%d period %d: fraction of grid points of [lam0,2] in spec S_p: %.4f" % (K, P, ins.mean()))

# (c)
def lat(R, ext):
    pts = [(a, b) for a in range(-ext, ext + 1) for b in range(-ext, ext + 1)]
    inC = lambda p: max(abs(p[0]), abs(p[1])) <= R and not (abs(p[0]) == R and abs(p[1]) == R)
    C = [p for p in pts if inC(p)]; C.sort(key=lambda p: p != (0, 0)); D = [p for p in pts if not inC(p)]
    s = C + D; ix = {p: i for i, p in enumerate(s)}; A = np.zeros((len(s),) * 2)
    for p in s:
        for q in ((p[0] + 1, p[1]), (p[0], p[1] + 1)):
            if q in ix: A[ix[p], ix[q]] = A[ix[q], ix[p]] = 1
    return s, ix, A, len(C)
E = 0.; Vout = -5.
mxcol = 0; ej = 0; ep = 0; ew = 0; minphi = []
for R in (3, 4, 6, 8, 10):
    s, ix, A, nC = lat(R, R + 9); C = s[:nC]
    Zt = E * np.eye(nC) - A[:nC, :nC] + A[:nC, nC:] @ np.linalg.solve(A[nC:, nC:] + (Vout - E) * np.eye(len(s) - nC), A[nC:, :nC])
    Zt = (Zt + Zt.T) / 2
    inner = np.array([max(abs(p[0]), abs(p[1])) <= R - 1 for p in C])
    assert np.abs(Zt[inner] - (E * np.eye(nC) - A[:nC, :nC])[inner]).max() < 1e-13     # rows with all neighbours in C
    col = np.array([(p[0] + 2 * p[1]) % 5 for p in C])
    dst = []
    for v1 in np.linspace(-3.8, -.2, 19):
        ev = np.linalg.eigvalsh(v1 * np.eye(nC) - Zt); dst.append(np.abs(ev).min())
    v1 = -1.7; ev = np.linalg.eigvalsh(v1 * np.eye(nC) - Zt); k = np.abs(ev).argmin(); vs = v1 - ev[k]
    mk = lambda v5: np.linalg.eigvalsh(np.diag(v5[col]) - Zt)[k]
    r = 2 * abs(ev[k]) + .05
    for t in range(12):
        eta = rng.uniform(-r / 4, r / 4, 4)
        sfun = lambda e4: -mk(np.append(vs + e4, vs))
        s0 = sfun(eta); X = np.append(vs + eta + s0, vs + s0)
        lamv, U = np.linalg.eigh(np.diag(X[col]) - Zt)
        gap = np.sort(np.abs(lamv))[1]
        psi = U[:, np.abs(lamv).argmin()]; p = np.array([np.sum(psi[col == i] ** 2) for i in range(5)]); mxcol = max(mxcol, p.max())
        if gap < 1e-2: continue
        h = 1e-5 * gap; J = np.zeros((5, 4))
        for j in range(4):
            de = np.zeros(4); de[j] = h
            Xp = np.append(vs + eta + de + sfun(eta + de), vs + sfun(eta + de)); Xm = np.append(vs + eta - de + sfun(eta - de), vs + sfun(eta - de)); J[:, j] = (Xp - Xm) / (2 * h)
        for l in range(5):
            ej = max(ej, abs(abs(np.linalg.det(np.delete(J, l, 0))) - p[l]))
        # Step 5: dw/dV_y = -eta_y^2 (with eta_{y1}=1)
        Vc = X[col].copy(); y1 = np.abs(psi).argmax(); et = psi / psi[y1]
        for y in rng.choice(nC, 3):
            if y == y1: continue
            hh = 1e-6
            def w(dv):
                M = np.diag(Vc) - Zt; M[y, y] += dv; Mi = np.linalg.inv(M + 10 * np.outer(np.eye(nC)[y1], np.eye(nC)[y1])); return Vc[y1] + 10 - 1 / Mi[y1, y1]
            ew = max(ew, abs((w(hh) - w(-hh)) / (2 * hh) + et[y] ** 2))
        minphi.append(np.abs(psi).min() / np.abs(psi).max())
    print("(c) R=%2d |C|=%3d: max over v_1 of R*dist(v_1, {v: E in spec H(v)}) = %.2f" % (R, nC, R * max(dst)))
print("    |det DX^(l)|-p_l: %.1e ; dw/dV_y+eta_y^2: %.1e ; largest colour mass %.3f (bound %.4f) ; min|psi|/max|psi| over examples: %.1e" % (ej, ew, mxcol, 247 / 248, min(minphi)))

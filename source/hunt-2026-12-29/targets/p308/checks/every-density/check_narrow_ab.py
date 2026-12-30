"""(I3) with many samples in the narrow case, and (a),(b):  |t| <= C sqrt(rho)|u_{Z+}|,  sqrt(rho) <= C|y_{Z+}|  for full cells.
Search for errors, not a proof."""
import sys, numpy as np
import check_corner_hp as c
from flint import acb, arb, acb_mat
rng = c.rng

def narrow(L, trials):
    V, Z, B, M, nb = c.geometry(L); nZ, nB = len(Z), len(B)
    bi, zi = {b: i for i, b in enumerate(B)}, {z: i for i, z in enumerate(Z)}
    idx = [bi[(L+1, L-1)], bi[(L-1, L+1)], bi[(L, L)]]; e3, z1 = idx[2], zi[(L, L-1)]
    MF, GF = c.F(M), c.F(M.T @ M); oth = [i for i in range(nB) if i != e3]
    ntest = nnar = 0; worst = 0.0; worstK = 0.0; skipped = 0
    for tr in range(trials):
        T = c.F(c.exterior(nB, ["force", "force+abs"][tr % 2], idx) + np.diag(rng.uniform(-1, 1, nB)))
        eta = 10.0 ** rng.uniform(-8, -2.6)
        def sol(et):
            Te = T - GF * acb(0, et); Ri = c.sub(Te, oth, oth).inv()
            zz = Ri * c.sub(Te, oth, [e3]) * acb(-1)
            zeta = -(Te[e3, e3] + (c.sub(Te, [e3], oth) * zz)[0, 0])
            Mo = c.sub(MF, range(nZ), oth)
            return zeta, Mo * zz + c.sub(MF, range(nZ), [e3]), Mo * Ri * Mo.transpose()
        _, d, Kp1 = sol(1.0); zetae, De, Kpe = sol(eta)
        k1 = np.sqrt(sum(c.flo(c.absq(Kp1[i, z1])) for i in range(nZ)))
        if k1 > 1 / (16 * np.sqrt(nZ)):
            skipped += 1; continue
        Y = arb(1) / (4 * nZ * eta)
        worstK = max(worstK, c.flo(abs(Kpe[z1, z1]) / Y))          # claim <= 1/4
        D2 = De[z1, 0] ** 2; s = zetae.imag
        k0 = Y - Kpe[z1, z1].imag
        disc = D2.imag**2 - 4 * k0 * (k0 * s * s - D2.real * s)     # the test set in u is an interval; evaluate at its ends
        if c.flo(disc) <= 0: continue
        ntest += 1
        for sg in (-1, 1):
            p = (D2.imag + sg * disc.sqrt()) / (2 * k0)
            worst = max(worst, c.flo(abs(acb(p, -s)) / (arb(16 * nZ) * arb(eta) * c.absq(d[z1, 0]))))
    print(f"narrow L={L}: {trials} exteriors, not narrow {skipped}, narrow with a non-empty test set {ntest}; "
          f"max ratio in (I3) {worst:.3f} (claim <=1); max |K'_eta(z1,z1)|/Y {worstK:.2e} (claim <= 0.25)", flush=True)

def cell(L, trials):
    V, Z, B, M, nb = c.geometry(L); nV, nZ, nB = len(V), len(Z), len(B)
    vi = {x: i for i, x in enumerate(V)}; bi = {b: i for i, b in enumerate(B)}
    A = np.zeros((nV, nV)); MV = np.zeros((nV, nB))
    for x in V:
        for y in nb(x):
            if y in vi: A[vi[x], vi[y]] = 1
            else: MV[vi[x], bi[y]] = 1
    Zp = sorted({vi[z] for z in Z} | {vi[y] for z in Z for y in nb(z) if y in vi})
    idx = [bi[(L+1, L-1)], bi[(L-1, L+1)], bi[(L, L)]]; r0 = vi[(0, 0)]
    ra = rb = rg = 0.0; mn = np.inf
    for tr in range(trials):
        T = c.exterior(nB, c.KINDS[tr % 5], idx) + np.diag(rng.uniform(-1, 1, nB))
        k = rng.normal(size=nB); sig = 10.0 ** rng.uniform(-8, 0); v = rng.uniform(-1, 1, nV)
        D = np.block([[A + np.diag(v) + 0j, MV], [MV.T, T]]); D[r0, r0] -= 1j * sig
        DF = c.F(D); n = nV + nB
        rhs = acb_mat(n, 2, [acb(0)] * (2 * n))
        for i in range(nB): rhs[nV + i, 0] = acb(k[i])
        rhs[r0, 1] = acb(arb(sig).sqrt())
        X = DF.solve(rhs)
        TF = c.F(T - 1j * (M.T @ M)); r = c.F(M) * TF.solve(c.F(k.reshape(-1, 1)))
        rho = sum((c.absq(r[i, 0]) for i in range(nZ)), arb(0)).sqrt()
        yz = sum((c.absq(X[i, 0]) for i in Zp), arb(0)).sqrt(); uz = sum((c.absq(X[i, 1]) for i in Zp), arb(0)).sqrt()
        t = abs(X[r0, 0]) * arb(sig).sqrt()
        ra = max(ra, c.flo(t / (rho * uz))); rb = max(rb, c.flo(rho / yz))
        rg = max(rg, c.flo(abs(X[r0, 1]) * arb(sig).sqrt()))
    print(f"cell L={L}: {trials} exteriors; max |t|/(sqrt(rho)|u_Z+|) = {ra:.3f}; max sqrt(rho)/|y_Z+| = {rb:.3f}; max |g| = {rg:.4f} (claim <= 1)", flush=True)

narrow(3, 400); narrow(5, 150); cell(3, 200); cell(5, 60)

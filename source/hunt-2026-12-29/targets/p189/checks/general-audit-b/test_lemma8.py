"""Lemma 8: the perturbative scheme (6.9), the exact identity (6.11), the norms (6.6), (6.8), (6.10) and the bounds of Step 5,
with real boxes, real eigenvectors and real polynomials, D = 1 and D = 2.

The lemma is deterministic, so V may be chosen by hand; V is random, but neighbouring values are kept apart, so that (5.1) holds with a small r.
The solution lives on a finite set G that contains the box in its interior (instead of Z^D); the proof is the same.
"""
import itertools, math, sys
import numpy as np
from scipy.integrate import solve_ivp


class Poly:
    """sum of coef * prod a[A] * prod conj(a)[B];  A, B: sorted index arrays."""

    def __init__(self, A, B, c):
        self.A, self.B, self.c = A, B, c

    @staticmethod
    def collect(A, B, c, base):
        A = np.sort(A, axis=1)
        B = np.sort(B, axis=1)
        code = np.zeros(len(c), dtype=object if (A.shape[1] + B.shape[1]) * math.log2(base) > 62 else np.int64)
        for k in range(A.shape[1]):
            code = code * base + A[:, k]
        for k in range(B.shape[1]):
            code = code * base + B[:, k]
        _, idx, inv = np.unique(code, return_index=True, return_inverse=True)
        cc = np.zeros(len(idx), dtype=complex)
        np.add.at(cc, inv, c)
        return Poly(A[idx], B[idx], cc)

    def norm(self):
        return np.abs(self.c).sum()

    def __call__(self, a):
        v = self.c.copy()
        for k in range(self.A.shape[1]):
            v = v * a[self.A[:, k]]
        ac = a.conj()
        for k in range(self.B.shape[1]):
            v = v * ac[self.B[:, k]]
        return v.sum()

    def grad(self, a):
        n = len(a)
        ac = a.conj()
        fa = [a[self.A[:, k]] for k in range(self.A.shape[1])]
        fb = [ac[self.B[:, k]] for k in range(self.B.shape[1])]
        ga = np.zeros(n, complex)
        gb = np.zeros(n, complex)
        F = fa + fb
        for s in range(len(F)):
            v = self.c.copy()
            for t in range(len(F)):
                if t != s:
                    v = v * F[t]
            if s < len(fa):
                np.add.at(ga, self.A[:, s], v)
            else:
                np.add.at(gb, self.B[:, s - len(fa)], v)
        return ga, gb

    def table(self):
        return {(tuple(x), tuple(y)): z for x, y, z in zip(self.A.tolist(), self.B.tolist(), self.c.tolist())}


def run(D, p, K, r, s, sG, W, gap, inner, seed, lam=1.0, amp=0.1, nstates=3, verbose=True):
    rng = np.random.default_rng(seed)
    pts = list(itertools.product(range(-sG, sG + 1), repeat=D))
    ind = {x: i for i, x in enumerate(pts)}
    P = np.array(pts)
    N = len(pts)
    # potential with separated values within l1-distance 2
    V = np.zeros(N)
    done = np.zeros(N, bool)
    off = [o for o in itertools.product(range(-2, 3), repeat=D) if 0 < sum(map(abs, o)) <= 2]
    for i, x in enumerate(pts):
        nb = [ind[tuple(np.add(x, o))] for o in off if tuple(np.add(x, o)) in ind]
        nb = [j for j in nb if done[j]]
        while True:
            v = rng.uniform(-W, W)
            if all(abs(v - V[j]) >= gap for j in nb):
                break
        V[i] = v
        done[i] = True
    H = np.diag(V)
    for i, x in enumerate(pts):
        for k in range(D):
            y = list(x)
            y[k] += 1
            y = tuple(y)
            if y in ind:
                H[i, ind[y]] = H[ind[y], i] = 1.0
    inL = np.where(np.abs(P).max(axis=1) <= s)[0]
    n = len(inL)
    PL = P[inL]
    HL = H[np.ix_(inL, inL)]
    E, Phi = np.linalg.eigh(HL)        # columns
    cen = np.zeros((n, D), int)
    for i in range(n):
        m0 = np.abs(Phi[:, i])
        cand = np.where(m0 >= m0.max() * (1 - 1e-13))[0]
        cen[i] = PL[cand[0]]           # lexicographic order of pts
    # theta from (5.1)
    dist = np.abs(PL[:, None, :] - cen[None, :, :]).max(axis=2)      # x, i
    theta = np.abs(Phi)[dist >= r].max()
    inner = {tuple(np.atleast_1d(x)) for x in inner}
    bd = sorted({tuple(np.add(x, o)) for x in inner for o in itertools.product((-1, 0, 1), repeat=D)} - inner)
    R = 8 * (K + 1) * r
    assert all(max(map(abs, b)) + R <= s for b in bd), "box too small"
    isI = np.array([tuple(c) in inner for c in cen])
    # local mode labels
    dbd = np.array([np.abs(cen - np.array(b)).max(axis=1) for b in bd])     # b, i
    loc = np.where(dbd.min(axis=0) < 2 * (K + 1) * r)[0]
    base = n + 1

    def h_table(i):
        S = np.where(np.abs(cen - cen[i]).max(axis=1) < 2 * r)[0]
        combos = np.array(list(itertools.product(S, repeat=2 * p + 1)))
        w = Phi[:, i][:, None].copy()
        val = np.ones((n, len(combos))) * w
        for k in range(2 * p + 1):
            val *= Phi[:, combos[:, k]]
        c = val.sum(axis=0)
        return combos[:, :p + 1], combos[:, p + 1:], c

    hb = {i: h_table(i) for i in loc}
    # J_1
    As, Bs, Cs = [], [], []
    seen = set()
    for b in range(len(bd)):
        S = np.where(dbd[b] < 2 * r)[0]
        cmb = np.array(list(itertools.product(S, repeat=2 * p + 2)))
        # u^p ubar^p  * ubar_I u_O   (first p: a, next p: abar, then abar in I, a not in I)
        sel = isI[cmb[:, 2 * p]] & ~isI[cmb[:, 2 * p + 1]]
        cmb = cmb[sel]
        if len(cmb) == 0:
            continue
        keys = [tuple(x) for x in cmb.tolist()]
        new = np.array([k not in seen for k in keys])
        seen.update(keys)
        cmb = cmb[new]
        if len(cmb) == 0:
            continue
        c = np.ones(len(cmb))
        val = np.ones((n, len(cmb)))
        for k in range(2 * p + 2):
            val *= Phi[:, cmb[:, k]]
        c = val.sum(axis=0)
        a_ = np.concatenate([cmb[:, :p], cmb[:, 2 * p + 1:2 * p + 2]], axis=1)
        b_ = np.concatenate([cmb[:, p:2 * p], cmb[:, 2 * p:2 * p + 1]], axis=1)
        As += [a_, b_]
        Bs += [b_, a_]
        Cs += [-1j * lam * c, 1j * lam * c]
    J = [None, Poly.collect(np.concatenate(As), np.concatenate(Bs), np.concatenate(Cs), base)]
    U = [None]
    den = []
    report = {}
    for j in range(1, K + 1):
        Jj = J[j]
        f = E[Jj.A].sum(axis=1) - E[Jj.B].sum(axis=1)
        diag = (Jj.A == Jj.B).all(axis=1)
        report[f'max |diag coeff| J_{j}'] = np.abs(Jj.c[diag]).max() if diag.any() else 0.0
        # antisymmetry J* = -J
        T = Jj.table()
        report[f'antisym defect J_{j}'] = max(abs(z + T.get((y, x), 0)) for (x, y), z in T.items())
        # locality with one point b
        allm = np.concatenate([Jj.A, Jj.B], axis=1)
        okb = np.zeros(len(allm), bool)
        for b in range(len(bd)):
            okb |= (dbd[b][allm] < 2 * j * r).all(axis=1)
        report[f'J_{j} consists of {j}-local monomials'] = bool(okb.all())
        report[f'bidegree J_{j} = (pj+1,pj+1)'] = (Jj.A.shape[1] == p * j + 1 and Jj.B.shape[1] == p * j + 1)
        nd = ~diag
        den.append(np.abs(f[nd]).min())
        Uj = Poly(Jj.A[nd], Jj.B[nd], -1j * Jj.c[nd] / f[nd])
        U.append(Uj)
        # J_{j+1}
        q = Uj.A.shape[1]
        est = 2 * q * len(Uj.c) * max(len(x[2]) for x in hb.values())
        if j == K and est > 4e7:
            J.append(None)
            print(f'    (J_{K+1} not expanded: about {est:.1e} terms; it is evaluated by formula (6.9) only)')
            continue
        As, Bs, Cs = [], [], []
        for side in (0, 1):
            X = Uj.A if side == 0 else Uj.B
            for slot in range(q):
                for i in np.unique(X[:, slot]):
                    rows = np.where(X[:, slot] == i)[0]
                    ha, hbb, hc = hb[i]
                    if side == 1:
                        ha, hbb = hbb, ha
                    restA = Uj.A[rows] if side == 1 else np.delete(Uj.A[rows], slot, axis=1)
                    restB = Uj.B[rows] if side == 0 else np.delete(Uj.B[rows], slot, axis=1)
                    nr, nh = len(rows), len(hc)
                    A_ = np.concatenate([np.repeat(restA, nh, axis=0), np.tile(ha, (nr, 1))], axis=1)
                    B_ = np.concatenate([np.repeat(restB, nh, axis=0), np.tile(hbb, (nr, 1))], axis=1)
                    c_ = np.repeat(Uj.c[rows], nh) * np.tile(hc, nr) * (-1j * lam) * (1 if side == 0 else -1)
                    As.append(A_)
                    Bs.append(B_)
                    Cs.append(c_)
        J.append(Poly.collect(np.concatenate(As), np.concatenate(Bs), np.concatenate(Cs), base))
    kap = 2 * min(den)      # (6.1) for the k that really occur
    Gam = 4 * (p * K + 1) * lam * n ** (p + 1) / kap
    report['norms: ||J_1|| <= 2 lam n^{p+2}'] = J[1].norm() <= 2 * lam * n ** (p + 2)
    report['norms: ||U_j|| <= 2/kappa ||J_j||'] = all(U[j].norm() <= 2 / kap * J[j].norm() * (1 + 1e-12) for j in range(1, K + 1))
    report['norms: ||J_{j+1}|| <= Gamma ||J_j||'] = all(J[j + 1].norm() <= Gam * J[j].norm() for j in range(1, K + 1) if J[j + 1] is not None)
    # sharper: with q_j and U_j
    report['norms: ||J_{j+1}|| <= 2 q_j lam n^{p+1} ||U_j||'] = all(J[j + 1].norm() <= 2 * (p * j + 1) * lam * n ** (p + 1) * U[j].norm() for j in range(1, K + 1) if J[j + 1] is not None)

    PhiT = Phi.T
    out = np.setdiff1d(np.arange(N), inL)

    def rhs(t, y):
        u = y[:N] + 1j * y[N:]
        du = -1j * (H @ u + lam * np.abs(u) ** (2 * p) * u)
        return np.concatenate([du.real, du.imag])

    def flow(u, t):
        if t == 0:
            return u
        sol = solve_ivp(rhs, (0, t), np.concatenate([u.real, u.imag]), method='DOP853', rtol=1e-13, atol=1e-18)
        y = sol.y[:, -1]
        return y[:N] + 1j * y[N:]

    HLO = H[np.ix_(inL, out)]

    def terms(u):
        uL = u[inL]
        a = PhiT @ uL
        h = PhiT @ (np.abs(uL) ** (2 * p) * uL)
        e = PhiT @ (HLO @ u[out])
        hbul = np.zeros(n, complex)
        for i, (ha, hbb, hc) in hb.items():
            v = hc.astype(complex)
            for k in range(ha.shape[1]):
                v = v * a[ha[:, k]]
            for k in range(hbb.shape[1]):
                v = v * a.conj()[hbb[:, k]]
            hbul[i] = v.sum()
        uI = Phi[:, isI] @ a[isI]
        uO = uL - uI
        Jx = -1j * lam * np.sum(np.abs(uL) ** (2 * p) * (uI.conj() * uO - uI * uO.conj()))
        E0 = 2 * np.imag(np.sum(a[isI].conj() * e[isI]))
        Fj, Gj, Jn = [], [], []
        for j in range(1, K + 1):
            ga, gb = U[j].grad(a)
            mask = (ga != 0) | (gb != 0)
            assert set(np.where(mask)[0]) <= set(hb)
            dh = np.where(mask, h - hbul, 0)
            Fj.append(-1j * lam * (np.sum(ga * dh) - np.sum(gb * dh.conj())))
            Gj.append(-1j * (np.sum(ga * e) - np.sum(gb * e.conj())))
            Jn.append(-1j * lam * (np.sum(ga * np.where(mask, hbul, 0)) - np.sum(gb * np.where(mask, hbul.conj(), 0))))
        return dict(a=a, h=h, e=e, J=Jx, E0=E0, F=Fj, G=Gj, Jn=Jn)

    def Q(u):
        a = PhiT @ u[inL]
        return np.sum(np.abs(a[isI]) ** 2) + sum(U[j](a) for j in range(1, K + 1))

    def Nfun(u):
        a = PhiT @ u[inL]
        return np.sum(np.abs(a[isI]) ** 2)

    worst = {'(6.11) relative defect': 0.0, 'J_{j+1} polynomial = formula (6.9)': 0.0, '(6.4) relative defect': 0.0}
    ratio = {}
    coef8 = np.array([1 / 280, -4 / 105, 1 / 5, -4 / 5, 0, 4 / 5, -1 / 5, 4 / 105, -1 / 280])
    for st in range(nstates):
        u = amp * (rng.normal(size=N) + 1j * rng.normal(size=N)) / math.sqrt(2)
        if st % 3 == 1:
            u = u * np.exp(-0.3 * np.abs(P - np.array(bd[0])).max(axis=1)) * 3
        t = terms(u)
        rhs611 = t['Jn'][K - 1] + (t['J'] - J[1](t['a'])) + sum(t['F']) + sum(t['G']) + t['E0']
        step = 2e-2 / (W + 4)
        us = [flow(u, k * step) for k in range(-4, 5)]
        lhs = sum(c * Q(x) for c, x in zip(coef8, us)) / step
        lhsN = sum(c * Nfun(x) for c, x in zip(coef8, us)) / step
        for j in range(1, K + 1):
            dU = sum(c * U[j](PhiT @ x[inL]) for c, x in zip(coef8, us)) / step
            fj = -J[j](t['a']) + t['Jn'][j - 1] + t['F'][j - 1] + t['G'][j - 1]
            key = f'd/dt U_{j} = -J_{j} + J_{j+1} + F_{j} + G_{j}, relative defect'
            worst[key] = max(worst.get(key, 0.0), abs(dU - fj) / max(abs(J[j](t['a'])), abs(fj)))
        scale = max(abs(t['J']), abs(t['E0']), abs(J[1](t['a'])))
        worst['(6.11) relative defect'] = max(worst['(6.11) relative defect'], abs(lhs - rhs611) / scale)
        worst['(6.4) relative defect'] = max(worst['(6.4) relative defect'], abs(lhsN - (t['J'] + t['E0'])) / scale)
        for j in range(1, K + 1):
            if J[j + 1] is None:
                continue
            jv = J[j + 1](t['a'])
            worst['J_{j+1} polynomial = formula (6.9)'] = max(worst['J_{j+1} polynomial = formula (6.9)'], abs(jv - t['Jn'][j - 1]) / (abs(jv) + 1e-300))
        mu = (np.abs(u[inL]) ** 2).max()
        nu = (np.abs(u) ** 2).sum()
        w = Gam * (n * mu) ** p
        aa = math.sqrt(n * mu)
        R_ = {}
        # bounds that hold without n mu <= 1:
        R_['|J-J_1| / [4(p+1) lam n^{p+3} theta a^{2p+2}]'] = abs(t['J'] - J[1](t['a'])) / (4 * (p + 1) * lam * n ** (p + 3) * theta * aa ** (2 * p + 2))
        R_['|E0| / [2 sqrt(2D) n nu theta]'] = abs(t['E0']) / (2 * math.sqrt(2 * D) * n * nu * theta)
        near = isI | (dbd.min(axis=0) <= 2 * K * r)
        R_['(6.3) |e_i|'] = np.abs(t['e'][near]).max() / (theta * math.sqrt(2 * D * n * nu))
        for j in range(1, K + 1):
            un = U[j].norm()
            qj = p * j + 1
            R_[f'|U_{j}| / (||U|| a^2q)'] = abs(U[j](t['a'])) / (un * aa ** (2 * qj))
            R_[f'|F_{j}| bound'] = abs(t['F'][j - 1]) / (2 * qj * lam * un * aa ** (2 * qj - 1) * (2 * p + 2) * n ** (p + 2) * theta * aa ** (2 * p + 1))
            R_[f'|G_{j}| bound'] = abs(t['G'][j - 1]) / (2 * qj * un * aa ** (2 * qj - 1) * theta * math.sqrt(2 * D * n * nu))
        for k, v in R_.items():
            ratio[k] = max(ratio.get(k, 0), v)
    if verbose:
        print(f"--- D={D} p={p} K={K} r={r} R={R} box s={s} n={n} W={W} |I|={len(inner)} |bd I|={len(bd)} theta={theta:.2e} kappa={kap:.2e} "
              f"#mon J: {[len(x.c) for x in J[1:] if x is not None]}")
        for k, v in report.items():
            print(f"    {k}: {v}")
        for k, v in worst.items():
            print(f"    {k}: {v:.2e}")
        print("    ratios value/bound (must be <= 1):", {k: float(f'{v:.2g}') for k, v in ratio.items()})
    ok = all(v for k, v in report.items() if isinstance(v, (bool, np.bool_))) and all(v <= 1 for v in ratio.values())
    print("    ALL BOUNDS OK" if ok else "    *** SOME BOUND FAILS ***")
    return ok


if __name__ == '__main__':
    ok = True
    if 'd2' in sys.argv:
        # an inner set with a hole and an irregular shape in D = 2
        I2 = [(0, 0), (1, 0), (0, 1), (2, 1), (2, 2), (1, 3), (0, 3), (-1, 2), (-1, 1)]
        ok &= run(D=2, p=1, K=1, r=1, s=20, sG=21, W=400, gap=15, inner=I2, seed=7, nstates=2)
        ok &= run(D=2, p=1, K=1, r=1, s=20, sG=21, W=100, gap=8, inner=[(0, 0), (1, 1), (2, 2), (2, 1), (-1, 1)], seed=8, nstates=2)
    else:
        ok &= run(D=1, p=1, K=1, r=2, s=36, sG=45, W=60, gap=10, inner=[(x,) for x in range(-2, 3)], seed=1)
        ok &= run(D=1, p=1, K=2, r=1, s=30, sG=36, W=20, gap=5, inner=[(x,) for x in range(-3, 3)], seed=2)
        ok &= run(D=1, p=1, K=3, r=1, s=38, sG=46, W=60, gap=15, inner=[(x,) for x in range(-2, 4)], seed=3)
        ok &= run(D=1, p=2, K=1, r=1, s=20, sG=26, W=60, gap=15, inner=[(x,) for x in range(-1, 2)], seed=4)
        ok &= run(D=1, p=2, K=2, r=1, s=28, sG=34, W=60, gap=15, inner=[(x,) for x in range(-1, 2)], seed=5)
        ok &= run(D=1, p=3, K=1, r=1, s=20, sG=26, W=60, gap=15, inner=[(0,)], seed=6)
    print('TOTAL:', ok)

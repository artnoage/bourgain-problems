#!/usr/bin/env python3
"""Numerical sanity test (60 digits) of the geometry of Sections 3 and 7 of RESULT.md, Part I.

Random special systems of rank n with very different beta_i and singular values u_j.
Tests: (3.2),(3.3),(3.5),(3.6); in Section 7: non-neighbouring cells => |Delta z| >= R/5;
(7.5) both ratios and an independent sharper form of the second one, (7.6);
Step 4: the cells with sigma_Q(zeta) != 0 lie in ONE admissible slab of scale r_+.
"""
import random
import sys
import mpmath as mp

mp.mp.dps = 110
rnd = random.Random(12345)


def rv(m):
    return mp.matrix([rnd.gauss(0, 1) for _ in range(m)])


def dot(a, b):
    return mp.fsum(a[i] * b[i] for i in range(len(a)))


def norm(a):
    return mp.sqrt(dot(a, a))


def gs(vecs):
    out = []
    for v in vecs:
        v = v.copy()
        for _ in range(2):
            for o in out:
                c = dot(v, o)
                v = v - c * o
        nv = norm(v)
        if nv < mp.mpf(10) ** (-30):
            continue
        out.append(v / nv)
    return out


def logu(lo, hi):
    return mp.mpf(10) ** mp.mpf(rnd.uniform(lo, hi))


def make_system(n, bmin, umin):
    d = n - 1
    kappa = mp.mpf(1) / (64 * mp.sqrt(n))
    betas = [logu(bmin, 0) for _ in range(n)]
    gi = []
    for i in range(n):
        g = rv(n)
        gi.append(g * (kappa / 2 * mp.mpf(rnd.random()) / norm(g)))
    A = mp.matrix(n, n)
    for i in range(n):
        for k in range(n):
            A[i, k] = (1 if i == k else 0) / betas[i] + 2 * gi[i][k]
    nu = mp.lu_solve(A, mp.matrix([1] * n))
    # range of L = nu^perp
    bs = gs([nu] + [rv(n) for _ in range(n + 2)])[1:n]
    as_ = gs([rv(d) for _ in range(d + 3)])[:d]
    sig = [mp.sqrt(kappa) * logu(umin, 0) for _ in range(d)]
    L = mp.matrix(n, d)
    for j in range(d):
        L += sig[j] * (bs[j] * as_[j].T)
    # a point of the hyperplane x.nu = 1
    N0 = nu / dot(nu, nu)
    for b in bs:
        N0 += b * mp.mpf(rnd.gauss(0, 1))
    B = L * L.T
    # centres a^(i): 2 L a + N0 = e_i/beta_i + 2 g_i
    cent = []
    for i in range(n):
        rhs = mp.matrix([A[i, k] for k in range(n)]) - N0
        a = mp.matrix(d, 1)
        for j in range(d):
            a += as_[j] * (dot(bs[j], rhs) / (2 * sig[j]))
        cent.append(a)
    return dict(n=n, d=d, kappa=kappa, betas=betas, gi=gi, nu=nu, L=L, N0=N0, B=B, cent=cent, sig=sig)


def wave_geometry(S, i):
    """n_i, H_i, U_i with singular vectors; theta_i is the cap with c = cent[i]."""
    n, d = S['n'], S['d']
    ni = 2 * S['L'] * S['cent'][i] + S['N0']
    # orthonormal basis of H_i
    hb = gs([ni] + [rv(n) for _ in range(n + 2)])[1:n]
    # matrix of L^T|H_i in the basis hb
    M = mp.matrix(d, d)
    for k in range(d):
        col = S['L'].T * hb[k]
        for r in range(d):
            M[r, k] = col[r]
    Minv = M ** -1            # R^d -> coordinates in H_i
    U, s, V = mp.svd_r(Minv)
    # Minv = U diag(s) V ; V rows = a_j
    aj = [mp.matrix([V[j, k] for k in range(d)]) for j in range(d)]
    bj = []
    for j in range(d):
        v = mp.matrix(n, 1)
        for k in range(d):
            v += hb[k] * U[k, j]
        bj.append(v)
    u = [s[j] for j in range(d)]
    return ni, aj, bj, u


def test_system(n, bmin, umin, stats, npairs=40):
    S = make_system(n, bmin, umin)
    d = S['d']
    kappa, nu, L, N0, B = S['kappa'], S['nu'], S['L'], S['N0'], S['B']
    assert norm(nu) <= 2 * mp.sqrt(n)
    i = rnd.randrange(n)
    ni, aj, bj, u = wave_geometry(S, i)
    ei = mp.matrix([1 if k == i else 0 for k in range(n)])
    beta = S['betas'][i]
    gstar = (ni - ei / beta) / 2
    assert abs(dot(ni, nu) - 1) < mp.mpf(10) ** -30
    a0 = S['cent'][i]
    stats['umax'] = max(stats['umax'], max(u))
    stats['umin'] = min(stats['umin'], min(u))

    def Uap(x):
        v = mp.matrix(n, 1)
        for j in range(d):
            v += bj[j] * (u[j] * dot(x, aj[j]))
        return v

    # w(z) = |L^T z + a0|^2 - |a0|^2 + N0.z   (w(0)=0)
    def w(z):
        a = L.T * z + a0
        return dot(a, a) - dot(a0, a0) + dot(N0, z)

    def g(z):
        return B * z + S['gi'][i]

    def z_of(a, w0):
        x = a - a0
        z = Uap(x)
        t = w0 - w(z)
        return z + t * nu

    s = logu(-18, -7)
    lam = mp.mpf(1) / 4
    d_ = d
    C5 = mp.mpf(d_) ** mp.mpf(1.5) + 5 * mp.sqrt(d_)       # generous, depends on d only
    C6 = C5 + d_ + 2 * d_ * C5
    C4 = max(C6, 2 * C5)
    eps = 1 / (mp.mpf(400) * mp.sqrt(n) * C4)
    # choose r_+ dyadic in [2s, kappa*...]
    rmax = kappa / 4
    lo, hi = float(mp.log10(2 * s)), float(mp.log10(rmax * 50))
    for _ in range(npairs):
        rp = logu(lo, hi)
        if rp < 2 * s or rp > 1:
            continue
        R = rp / C4
        ell = [max(R / u[j], s) for j in range(d)]
        # ---- pair in the same cell: choose cell index at random inside the wave
        cQ = a0.copy()
        for j in range(d):
            ext = kappa / (8 * mp.sqrt(d) * u[j])
            kj = mp.nint(mp.mpf(rnd.uniform(-1, 1)) * ext / ell[j])
            cQ += aj[j] * (ell[j] * kj)
        cen = [dot(cQ - a0, aj[j]) for j in range(d)]

        def ptcell():
            v = a0.copy()
            for j in range(d):
                v += aj[j] * (cen[j] + ell[j] * mp.mpf(rnd.uniform(-0.5, 0.5)))
            return v
        for _t in range(6):
            c1 = ptcell()
            # second point: want |U Delta| <= R/100 roughly, and |Delta| >= 2s
            dv = rv(d)
            dd = mp.matrix(d, 1)
            sc = R / 90 * mp.mpf(rnd.random())
            for j in range(d):
                dd += aj[j] * (dv[j] / u[j])
            dd = dd * (sc / norm(Uap(dd)))
            c2 = c1 + dd
            if norm(dd) < 2 * s:
                continue
            inside = all(abs(dot(c2 - a0, aj[j]) - cen[j]) <= ell[j] / 2 for j in range(d))
            if not inside:
                continue
            off1, off2 = rv(d), rv(d)
            a1 = c1 + off1 * (lam * s * mp.mpf(rnd.random()) / norm(off1))
            a2 = c2 + off2 * (lam * s * mp.mpf(rnd.random()) / norm(off2))
            w1 = eps * s * s * mp.mpf(rnd.uniform(-1, 1))
            w2 = eps * s * s * mp.mpf(rnd.uniform(-1, 1))
            z1, z2 = z_of(a1, w1), z_of(a2, w2)
            assert abs(w(z1) - w1) < mp.mpf(10) ** -35
            assert norm(L.T * z1 + a0 - a1) < mp.mpf(10) ** -35
            assert norm(g(z1)) <= kappa and norm(g(z2)) <= kappa
            # (3.2)
            assert norm(ei / beta + 2 * g(z1) - 2 * L * a1 - N0) < mp.mpf(10) ** -25
            zeta = z1 - z2
            azeta = L.T * zeta
            # (3.5)
            tau = (w1 - w2) - dot(g(z1) + g(z2) - 2 * gstar, zeta)
            assert norm(zeta - Uap(azeta) - tau * nu) < mp.mpf(10) ** -30
            # (3.6)
            Ua = norm(Uap(azeta))
            dw = abs(w1 - w2)
            assert mp.mpf(3) / 4 * norm(zeta) <= Ua + 2 * mp.sqrt(n) * dw
            assert Ua <= mp.mpf(5) / 4 * norm(zeta) + 2 * mp.sqrt(n) * dw
            if norm(zeta) > R / 100:
                continue
            stats['pairs'] += 1
            Az = mp.sqrt(mp.fsum((dot(azeta, aj[j]) / u[j]) ** 2 for j in range(d)))
            gQ = gstar + L * (cQ - a0)
            nQ = ei / beta + 2 * gQ
            r1 = abs(dot(nQ, zeta)) / (R * Az)
            r2 = s * norm(azeta) / (R * Az)
            r3 = mp.fsum(ell[j] * abs(dot(azeta, aj[j])) for j in range(d)) / (R * Az)
            # sharper second derivation: |a|^2 <= |U a| |A zeta|
            assert norm(azeta) ** 2 <= Ua * Az * (1 + mp.mpf(10) ** -40)
            assert r2 <= mp.mpf(1) / 40
            stats['r1'] = max(stats['r1'], r1)
            stats['r2'] = max(stats['r2'], r2)
            stats['r3'] = max(stats['r3'], r3)
            assert r1 <= C5 and r2 <= C5
            # Step 4 for this zeta: random other cells with sigma_Q' != 0
            Dp = mp.matrix(n, 1)
            for j in range(d):
                Dp += bj[j] * (dot(azeta, aj[j]) / u[j])
            Dp = Dp / Az
            assert abs(dot(Dp, ni)) < mp.mpf(10) ** -25
            UTD = mp.matrix(d, 1)
            for j in range(d):
                UTD += aj[j] * (u[j] * dot(Dp, bj[j]))
            assert norm(UTD - azeta / Az) < mp.mpf(10) ** -25
            assert s * norm(UTD) <= rp           # admissible at scale r_+
            b = -(dot(ni, zeta) - 2 * dot(a0, azeta)) / (2 * Az)
            for _u in range(12):
                c3 = a0.copy()
                # cell centre: go along directions, biased to the slab
                for j in range(d):
                    ext = kappa / (8 * mp.sqrt(d) * u[j])
                    kj = mp.nint(mp.mpf(rnd.uniform(-1, 1)) * mp.mpf(10) ** mp.mpf(rnd.uniform(-4, 0)) * ext / ell[j])
                    c3 += aj[j] * (cen[j] + ell[j] * kj)
                nQ3 = ni + 2 * L * (c3 - a0)
                lhs = abs(dot(nQ3, zeta)) / (C5 * R * Az)
                if lhs < 2:
                    stats['cells'] += 1
                    # all c_theta in the cell lie in the slab |D'.Uc-b| <= C6 R <= r_+
                    for _v in range(4):
                        pt = c3.copy()
                        for j in range(d):
                            pt += aj[j] * (ell[j] * mp.mpf(rnd.choice([-0.5, 0.5])))
                        val = abs(dot(Dp, Uap(pt)) - b)
                        stats['slab'] = max(stats['slab'], val / (C6 * R))
                        assert val <= C6 * R * (1 + mp.mpf(10) ** -20) and C6 * R <= rp * (1 + mp.mpf(10) ** -20)
                else:
                    stats['cells_out'] += 1
        # ---- non-neighbouring cells => |Delta z| >= R/5
        c1 = ptcell()
        j0 = rnd.randrange(d)
        c2 = c1.copy()
        for j in range(d):
            if j == j0:
                c2 += aj[j] * (rnd.choice([-1, 1]) * ell[j] * (1 + mp.mpf(rnd.random()) * 0.2))
            else:
                c2 += aj[j] * (ell[j] * mp.mpf(rnd.uniform(-0.5, 0.5)))
        if norm(c1 - c2) >= 2 * s:
            off1, off2 = rv(d), rv(d)
            a1 = c1 + off1 * (lam * s / norm(off1))
            a2 = c2 + off2 * (lam * s / norm(off2))
            z1 = z_of(a1, eps * s * s)
            z2 = z_of(a2, -eps * s * s)
            if norm(g(z1)) <= kappa and norm(g(z2)) <= kappa:
                stats['nonnb'] += 1
                stats['nonnbmin'] = min(stats['nonnbmin'], norm(z1 - z2) / R)
                assert norm(z1 - z2) >= R / 5


if __name__ == '__main__':
    for n in (3, 4, 5):
        for (bmin, umin) in ((-0.5, -0.5), (-3, -1), (-6, -3), (-8, -6)):
            st = dict(umax=mp.mpf(0), umin=mp.inf, pairs=0, r1=mp.mpf(0), r2=mp.mpf(0), r3=mp.mpf(0), cells=0,
                      cells_out=0, slab=mp.mpf(0), nonnb=0, nonnbmin=mp.inf)
            for _ in range(12):
                test_system(n, bmin, umin, st)
            print(n, (bmin, umin), {k: (int(v) if isinstance(v, int) else float(mp.nstr(v, 6))) for k, v in st.items()})
            sys.stdout.flush()

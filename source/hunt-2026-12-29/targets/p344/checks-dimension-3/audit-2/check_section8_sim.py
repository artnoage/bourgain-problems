"""Simulation of the classification of Section 8 (referee): heavy slabs, doubly heavy caps, I-blocks, side events, B-blocks.

Finite model: labels g_theta in the plane range(L), random multi-scale masses, both tight indices i = 1, 3, thresholds beta, eps_I, eps_B, tiny
chosen as plain numbers (the text has powers of alpha).  Slab directions: a finite sample of {|D-e_j| <= kappa_1}.
Checked exactly (as identities between index sets or inequalities between finite sums):
  (8.4) lightness of {r_ij > r} up to scale r;
  number of dyadic r-cubes met by Theta^dh(r);  monotonicity of Theta^dh;
  F^{st,tau,r} = F^{st,tau,I} + F^{ch,tau,r} on every I-block, mass of Ch <= eps_I, chains, number of I-blocks <= 8/eps_I + 1,
  each theta in at most two sets Ch_{i,I};
  M_{r/2} <= M_r/2 at side events, number of proper side events <= log2(1/tiny)+1;
  partition (8.6) for every r in every B-block, sd part inside Ps u Ti, mass of Ti <= (#cubes) * tiny,
  number of B-blocks, sum over b of mass(Ps_b).
Only a sanity check of the bookkeeping, not a proof.
"""
import numpy as np

KAPPA1 = 0.05
B_STAR = 0.3


def cascade(rng, n, depth):
    """n points in [0,1)^2 from a random multiplicative cascade, so that many scales are active."""
    pts = np.zeros((n, 2))
    probs = {}
    for a in range(n):
        x = y = 0.0
        key = ()
        for d in range(depth):
            if key not in probs:
                w = rng.dirichlet(np.full(4, rng.choice([0.15, 0.5, 2.0])))
                probs[key] = w
            c = rng.choice(4, p=probs[key])
            x += (c & 1) * 2.0**-(d + 1)
            y += (c >> 1) * 2.0**-(d + 1)
            key = key + (int(c),)
        pts[a] = x, y
    return pts + rng.random((n, 2)) * 2.0**-depth


def max_slab(proj, mass, r):
    """largest mass of {|proj - b| <= r}, with the members"""
    o = np.argsort(proj)
    p, m = proj[o], mass[o]
    cs = np.concatenate([[0], np.cumsum(m)])
    hi = np.searchsorted(p, p + 2 * r, side='right')
    val = cs[hi] - cs[np.arange(len(p))]
    k = int(np.argmax(val))
    return float(val[k]), o[k:hi[k]]


def heavy(g, mass, j, dirs, scales, beta):
    n = len(mass)
    rij = np.full(n, np.inf)
    alive = np.ones(n, bool)
    nslab = 0
    for r in scales:
        for D in dirs[j]:
            while alive.any():
                idx = np.flatnonzero(alive)
                v, mem = max_slab(g[idx] @ D, mass[idx], r)
                if v < beta:
                    break
                rij[idx[mem]] = r
                alive[idx[mem]] = False
                nslab += 1
        # a slab in an earlier direction cannot become heavy again: masses only decrease
    return rij, nslab


def main():
    rng = np.random.default_rng(3)
    worst = dict(cubes=0.0, Iblocks=0.0, Bblocks=0.0, proper=0, ti=0.0, ps=0.0)
    ntests = 0
    for trial in range(30):
        n = 1500
        s = 2.0**-14
        L1 = np.array([[1.0, 0.2], [0.3, 0.9], [0.1, -0.8]]) + 0.1 * rng.standard_normal((3, 2))
        scales_all = 2.0**np.arange(-17, 1)                      # S = {s/8 <= r <= 1}
        r0 = 2.0**rng.integers(-9, -3)
        S0 = scales_all[scales_all <= r0]
        beta = rng.choice([0.01, 0.03, 0.08])
        epsI, epsB = rng.choice([0.1, 0.25]), rng.choice([0.1, 0.25])
        tiny = 1e-4
        dirs = {}
        for j in range(3):
            e = np.eye(3)[j]
            dirs[j] = [e] + [e + KAPPA1 * (v / np.linalg.norm(v)) * rng.random() for v in rng.standard_normal((4, 3))]
        data = {}
        for i in (0, 2):
            u = cascade(rng, n, 13) - 0.5
            g = 0.25 * u @ L1.T
            mass = rng.pareto(1.5, n) + 0.05
            mass /= mass.sum()
            j, k = [q for q in range(3) if q != i]
            rj, nj = heavy(g, mass, j, dirs, S0, beta)
            rk, nk = heavy(g, mass, k, dirs, S0, beta)
            assert nj <= 1 / beta + 1e-9 and nk <= 1 / beta + 1e-9
            data[i] = dict(g=g, mass=mass, rj=rj, rk=rk)
            # (8.4)
            for r in S0:
                for jj, rr in ((j, rj), (k, rk)):
                    sel = rr > r
                    if sel.any():
                        for rp in S0[S0 <= r]:
                            for D in dirs[jj]:
                                assert max_slab(g[sel] @ D, mass[sel], rp)[0] < beta
            # doubly heavy caps
            prev = np.zeros(n, bool)
            for r in scales_all:
                dh = np.maximum(rj, rk) <= r if r <= r0 else np.ones(n, bool)
                assert not (prev & ~dh).any()
                prev = dh
                if r <= r0 and dh.any():
                    worst['cubes'] = max(worst['cubes'], len({tuple(c) for c in np.floor(g[dh] / r).astype(int)}) * beta**2)
        # I-blocks
        blocks, lo = [], 0
        while lo < len(S0):
            hi = lo
            while hi + 1 < len(S0):
                bad = False
                for i in (0, 2):
                    d = data[i]
                    ch = ((d['rj'] > S0[lo]) & (d['rj'] <= S0[hi + 1])) | ((d['rk'] > S0[lo]) & (d['rk'] <= S0[hi + 1]))
                    bad |= d['mass'][ch].sum() > epsI
                if bad:
                    break
                hi += 1
            blocks.append((lo, hi))
            lo = hi + 1
        assert len(blocks) <= 8 / epsI + 1
        worst['Iblocks'] = max(worst['Iblocks'], len(blocks) * epsI)
        for i in (0, 2):
            d = data[i]
            count = np.zeros(n, int)
            for lo, hi in blocks:
                rm, rp = S0[lo], S0[hi]
                rj, rk = d['rj'], d['rk']
                Ch = ((rj > rm) & (rj <= rp)) | ((rk > rm) & (rk <= rp))
                count += Ch
                assert d['mass'][Ch].sum() <= epsI + 1e-12
                p1 = p2a = p2b = None
                for r in S0[lo:hi + 1]:
                    st1, st2 = rj > r, (rj <= r) & (rk > r)
                    stI1, stI2 = rj > rp, (rj <= rm) & (rk > rp)
                    ch1 = Ch & (rj > r) & (rj <= rp)
                    A, B = Ch & (rj <= r), Ch & (np.maximum(rj, rk) <= r)
                    assert not (B & ~A).any()
                    ch2 = A & ~B
                    assert (st1 == (stI1 ^ ch1)).all() and not (stI1 & ch1).any()
                    assert (st2 == (stI2 ^ ch2)).all() and not (stI2 & ch2).any()
                    if p1 is not None:
                        assert not (ch1 & ~p1).any() and not (p2a & ~A).any() and not (p2b & ~B).any()
                    p1, p2a, p2b = ch1, A, B
                    ntests += 1
            assert count.max() <= 2
        # B-blocks
        info = {}
        for i in (0, 2):
            d = data[i]
            g, mass, mx = d['g'], d['mass'], np.maximum(d['rj'], d['rk'])
            dh = {r: (mx <= r if r <= r0 else np.ones(n, bool)) for r in scales_all}
            cube = {r: [tuple(c) for c in np.floor(g / r).astype(int)] for r in scales_all}
            M, chsel, side, proper = {}, {}, {}, {}
            for r in scales_all:
                acc = {}
                for a in np.flatnonzero(dh[r]):
                    acc[cube[r][a]] = acc.get(cube[r][a], 0) + mass[a]
                M[r] = np.array([acc.get(cube[r][a], 0.0) if dh[r][a] else np.nan for a in range(n)])
            for r in scales_all[1:]:
                h = r / 2
                acc = {}
                for a in np.flatnonzero(dh[h]):
                    acc.setdefault(cube[r][a], {}).setdefault(cube[h][a], 0.0)
                    acc[cube[r][a]][cube[h][a]] += mass[a]
                chsel[r] = {Q: max(sorted(v), key=lambda q: v[q]) for Q, v in acc.items()}
                side[r] = np.array([dh[h][a] and cube[h][a] != chsel[r][cube[r][a]] for a in range(n)])
                assert (M[h][side[r]] <= 0.5 * M[r][side[r]] + 1e-12).all()
                proper[r] = side[r] & (np.nan_to_num(M[h]) >= tiny)
            npro = sum(proper[r].astype(int) for r in scales_all[1:])
            assert npro.max() <= np.log2(1 / tiny) + 1
            worst['proper'] = max(worst['proper'], int(npro.max()))
            info[i] = (dh, cube, M, chsel, side, proper, mx)
        for part in (scales_all[scales_all <= r0], scales_all[scales_all > r0]):
            lo = 0
            nb = 0
            pssum = 0.0
            while lo < len(part):
                hi = lo

                def sets(i, lo, hi):
                    dh, cube, M, chsel, side, proper, mx = info[i]
                    Ps = np.zeros(n, bool)
                    for r in part[lo + 1:hi + 1]:
                        Ps |= proper[r]
                    Chb = (mx > part[lo]) & (mx <= part[hi]) if part[hi] <= r0 else np.zeros(n, bool)
                    return Ps, Chb

                while hi + 1 < len(part) and all(max(data[i]['mass'][X].sum() for X in sets(i, lo, hi + 1)) <= epsB for i in (0, 2)):
                    hi += 1
                nb += 1
                for i in (0, 2):
                    dh, cube, M, chsel, side, proper, mx = info[i]
                    mass = data[i]['mass']
                    Ps, Chb = sets(i, lo, hi)
                    pssum += mass[Ps].sum()
                    rm, rp = part[lo], part[hi]
                    base = dh[rm]
                    main_ = np.zeros(n, bool)
                    for a in np.flatnonzero(base):
                        Q = cube[rp][a]
                        ok = True
                        for r in part[lo + 1:hi + 1][::-1]:
                            Q = chsel[r].get(Q)
                            if Q is None:
                                ok = False
                                break
                        main_[a] = ok and Q == cube[rm][a]
                    Ti = base & (np.nan_to_num(M[rm]) < tiny)
                    ncub = len({cube[rm][a] for a in np.flatnonzero(base)})
                    assert mass[Ti].sum() <= ncub * tiny + 1e-12
                    sd = base & ~main_
                    assert not (sd & ~(Ps | Ti)).any()
                    for r in part[lo:hi + 1]:
                        chr_ = Chb & (mx <= r)
                        st = ~dh[r]
                        tot = main_.astype(int) + sd + chr_ + st
                        assert (tot == 1).all()
                        ntests += 1
                lo = hi + 1
            worst['Bblocks'] = max(worst['Bblocks'], nb * epsB)
            worst['ps'] = max(worst['ps'], pssum)
    print("all assertions hold;", ntests, "block/scale pairs tested")
    print("max #cubes(Theta^dh(r)) * beta^2      =", round(worst['cubes'], 3))
    print("max #(I-blocks) * eps_I               =", round(worst['Iblocks'], 3))
    print("max #(B-blocks) * eps_B               =", round(worst['Bblocks'], 3))
    print("max number of proper side events      =", worst['proper'], " (bound log2(1/tiny)+1 =", round(np.log2(1e4) + 1, 1), ")")
    print("max sum_b mass(Ps_b), both i together =", round(worst['ps'], 3))


main()

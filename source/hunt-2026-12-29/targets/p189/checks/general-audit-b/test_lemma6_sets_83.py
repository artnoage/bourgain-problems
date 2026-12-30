"""(a) Lemma 6 with real boxes (D = 1, 2, 3): map i -> j(i), injectivity, shift of centres, eigenvalue error, final inequality.
(b) (6.8): sums of absolute values of the non-local terms, by complete enumeration (D = 1, p = 1).
(c) Section 5.3: outer *-boundary of I(x0, s0) consists of good points (random bad points, D = 1, 2, 3), and Lemma 7's path points.
(d) (8.3) with real modes, for random and for adversarial w.
"""
import itertools, math
import numpy as np

rng = np.random.default_rng(12345)


def box(D, s, c=None):
    P = np.array(list(itertools.product(range(-s, s + 1), repeat=D)))
    return P if c is None else P + np.array(c)


def ham(P, Vf):
    ind = {tuple(x): i for i, x in enumerate(P.tolist())}
    H = np.diag([Vf[tuple(x)] for x in P.tolist()])
    D = P.shape[1]
    for x, i in ind.items():
        for k in range(D):
            y = x[:k] + (x[k] + 1,) + x[k + 1:]
            if y in ind:
                H[i, ind[y]] = H[ind[y], i] = 1.0
    return H


def modes(P, Vf):
    E, F = np.linalg.eigh(ham(P, Vf))
    A = np.abs(F)
    cen = np.array([P[np.where(A[:, i] >= A[:, i].max() * (1 - 1e-13))[0][0]] for i in range(len(E))])
    return E, F, cen


def potential(P, W, gap):
    Vf = {}
    D = P.shape[1]
    off = [o for o in itertools.product(range(-2, 3), repeat=D) if 0 < sum(map(abs, o)) <= 2]
    for x in P.tolist():
        x = tuple(x)
        nb = [Vf[y] for y in (tuple(np.add(x, o)) for o in off) if y in Vf]
        while True:
            v = rng.uniform(-W, W)
            if all(abs(v - z) >= gap for z in nb):
                break
        Vf[x] = v
    return Vf


def lemma6(D, s, Kr, r, R, W, gap, trials):
    """the statements in the proof of Lemma 6 for b = 0, with the actual theta, gamma_0; K only enters through 2Kr and m."""
    worst = dict(E=0, r=0, shift=0, inj=True, n_theta=0)
    used = 0
    for _ in range(trials):
        P = box(D, s)
        Vf = potential(P, W, gap)
        E, F, cen = modes(P, Vf)
        n = len(E)
        dist = np.abs(P[:, None, :] - cen[None, :, :]).max(axis=2)
        theta = np.abs(F)[dist >= r].max()
        PR = box(D, R)
        Eb, Fb, cb = modes(PR, Vf)
        g0 = np.diff(Eb).min()
        ind = {tuple(x): i for i, x in enumerate(P.tolist())}
        rows = [ind[tuple(x)] for x in PR.tolist()]
        S = np.where(np.abs(cen).max(axis=1) <= 2 * Kr)[0]
        hyp = 12 * D * n * theta <= g0
        js = []
        for i in S:
            d = np.abs(Eb - E[i])
            j = int(d.argmin())
            js.append(j)
            fo = F[rows, i]
            alpha = fo @ Fb[:, j]
            res = np.linalg.norm(fo - alpha * Fb[:, j])
            worst['E'] = max(worst['E'], d[j] / (3 * D * math.sqrt(n) * theta))
            worst['r'] = max(worst['r'], res / (3 * D * math.sqrt(n) * theta / g0))
            if hyp:
                worst['shift'] = max(worst['shift'], np.abs(cb[j] - cen[i]).max() / r)
        if hyp:
            used += 1
            worst['inj'] &= len(set(js)) == len(js)
    print(f"Lemma 6: D={D} box s={s} R={R} r={r} 2Kr={2*Kr}: trials {trials}, hypothesis 12Dn theta<=gamma_0 true in {used}; "
          f"max |E_i-E_j|/(3D n^1/2 theta)={worst['E']:.3g}, max |r_i|/delta_0={worst['r']:.3g}, max |x_j-x_i|/r={worst['shift']:.3g} (<1), injective={worst['inj']}")


def nonlocal_terms(s, r, W, gap):
    """(6.8) by enumeration, D=1, p=1."""
    P = box(1, s)
    Vf = potential(P, W, gap)
    E, F, cen = modes(P, Vf)
    cen = cen[:, 0]
    n = len(E)
    A = np.abs(F)
    dist = np.abs(P[:, 0][:, None] - cen[None, :])
    theta = A[dist >= r].max()
    inner = np.array([abs(c) <= 1 for c in cen])
    bd = [-2, 2]
    near = np.array([np.abs(cen - b) < 2 * r for b in bd])          # b, i
    # sum over x and (i1,i2,i3 in I, i4 not in I) of |phi phi phi phi| for non-1-local quadruples, times 2 (two products), lambda = 1
    tot = 0.0
    tI, tO = np.where(inner)[0], np.where(~inner)[0]
    for x in range(n):
        w = A[x]
        full = w.sum() ** 2 * w[tI].sum() * w[tO].sum()
        # local ones: union over the two boundary points
        def loc(mask):
            return w[mask].sum() ** 2 * w[mask & inner].sum() * w[mask & ~inner].sum()
        l = loc(near[0]) + loc(near[1]) - loc(near[0] & near[1])
        tot += full - l
    b1 = 4 * 2 * n ** 4 * theta
    r1 = 2 * tot / b1
    worst = 0
    for i in range(n):
        m = np.abs(cen - cen[i]) < 2 * r
        full = (A[:, i] * A.sum(axis=1) ** 3).sum()
        l = (A[:, i] * A[:, m].sum(axis=1) ** 3).sum()
        worst = max(worst, (full - l) / (4 * n ** 3 * theta))
        assert (A[:, i] * A.sum(axis=1) ** 3).sum() <= n ** 2
    print(f"(6.8): D=1 p=1 n={n} r={r} theta={theta:.2e}: sum|J-J_1 terms|/bound={r1:.3g}, max_i sum|h_i-h_i^o terms|/bound={worst:.3g}")


def clusters(bad, D):
    """*-components of the bad set (set of tuples)."""
    comp = {}
    cid = 0
    off = [o for o in itertools.product((-1, 0, 1), repeat=D) if any(o)]
    for x in bad:
        if x in comp:
            continue
        st = [x]
        comp[x] = cid
        while st:
            y = st.pop()
            for o in off:
                z = tuple(a + b for a, b in zip(y, o))
                if z in bad and z not in comp:
                    comp[z] = cid
                    st.append(z)
        cid += 1
    return comp


def inner_sets(D, size, p0, trials):
    off = [o for o in itertools.product((-1, 0, 1), repeat=D) if any(o)]
    P = [tuple(x) for x in box(D, size).tolist()]
    n_ok = n_skip = 0
    holes = 0
    maxd = 0
    for _ in range(trials):
        bad = {x for x in P if rng.random() < p0}
        comp = clusters(bad, D)
        x0 = tuple(int(v) for v in rng.integers(-1, 2, size=D))
        s0 = int(rng.integers(0, 4))
        touch = {comp[x] for x in bad if max(abs(a - b) for a, b in zip(x, x0)) <= s0 + 1}
        I = {x for x in P if max(abs(a - b) for a, b in zip(x, x0)) <= s0} | {x for x in bad if comp[x] in touch}
        if max(max(map(abs, x)) for x in I) >= size:
            n_skip += 1
            continue
        bd = {tuple(a + b for a, b in zip(x, o)) for x in I for o in off} - I
        assert not (bd & bad)
        n_ok += 1
        # number of components of the complement (holes)
        comp2 = clusters(set(P) - I, D)
        holes += (len(set(comp2.values())) > 1)
        maxd = max(maxd, max(max(abs(a - b) for a, b in zip(x, x0)) for x in I) - s0)
        # a *-path that leaves I meets the boundary, also the l1 paths
    print(f"5.3: D={D} p0={p0}: {n_ok} inner sets, all outer *-boundaries good; skipped (cluster reaches the edge) {n_skip}; with holes {holes}; max excess radius {maxd}")


def ineq83(D, X0, r, ell8, s, W, gap, trials):
    P = box(D, s)
    Vf = potential(P, W, gap)
    E, F, cen = modes(P, Vf)
    n = len(E)
    dist = np.abs(P[:, None, :] - cen[None, :, :]).max(axis=2)
    theta = np.abs(F)[dist >= r].max()
    worst1 = worst2 = -1e9
    ab = np.abs(P).max(axis=1)
    Wp = ell8 + 2 * r + 1
    d0 = theta * math.sqrt(n)
    for t in range(trials):
        # inner set: ball of radius X0 + r plus some clusters inside radius X0+r+1+ell8
        Iset = {tuple(x) for x in P.tolist() if max(map(abs, x)) <= X0 + r}
        for _ in range(3):
            y = np.array([int(v) for v in rng.integers(-(X0 + r + 1), X0 + r + 2, size=D)])
            for k in range(ell8):
                Iset.add(tuple(int(v) for v in np.clip(y + rng.integers(-ell8, ell8 + 1, size=D), -(X0 + r + 1 + ell8), X0 + r + 1 + ell8)))
        isI = np.array([tuple(c) in Iset for c in cen.tolist()])
        if t % 3 == 0:
            w = rng.normal(size=n) + 1j * rng.normal(size=n)
        elif t % 3 == 1:      # adversarial for the first inequality: top eigenvector of 1_{|x|<=X0} - Pi_I
            M = np.diag((ab <= X0).astype(float)) - F[:, isI] @ F[:, isI].T
            w = np.linalg.eigh(M)[1][:, -1].astype(complex)
        else:                 # adversarial for the second one
            M = F[:, isI] @ F[:, isI].T - np.diag((ab <= X0 + Wp).astype(float))
            w = np.linalg.eigh(M)[1][:, -1].astype(complex)
        w = w / np.linalg.norm(w)
        N = np.sum(np.abs(F[:, isI].T @ w) ** 2)
        lo = np.sum(np.abs(w[ab <= X0]) ** 2) - N
        hi = N - np.sum(np.abs(w[ab <= X0 + Wp]) ** 2)
        worst1 = max(worst1, lo / (3 * n * d0))
        worst2 = max(worst2, hi / (3 * n * d0))
    print(f"(8.3): D={D} n={n} theta={theta:.2e}: max of (left - N)/(3 n delta_0) = {worst1:.3g}, (N - right)/(3 n delta_0) = {worst2:.3g}  (must be <= 1)")


if __name__ == '__main__':
    lemma6(1, 40, 6, 2, 26, 1e4, 1e2, 40)
    lemma6(1, 60, 9, 3, 36, 2e3, 60, 40)
    lemma6(2, 12, 2, 1, 8, 1e6, 1e4, 6)
    lemma6(2, 14, 2, 2, 10, 1e4, 3e2, 6)
    lemma6(3, 6, 1, 1, 4, 1e8, 1e6, 3)
    nonlocal_terms(20, 1, 60, 15)
    nonlocal_terms(20, 2, 60, 15)
    nonlocal_terms(30, 3, 20, 4)
    inner_sets(1, 40, 0.3, 300)
    inner_sets(2, 25, 0.1, 300)
    inner_sets(2, 25, 0.25, 300)
    inner_sets(3, 9, 0.05, 60)
    ineq83(1, 5, 2, 6, 30, 60, 10, 60)
    ineq83(2, 2, 1, 3, 11, 400, 15, 30)

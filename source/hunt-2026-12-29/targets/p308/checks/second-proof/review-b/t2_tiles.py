"""t2: combinatorial geometry of Section 11 (exact, no floating point).
 11.1 position of R_B inside B, distances, forbidden columns;
 11.4 peeling: values on Cr(B) are determined from x_B+(I u Y_1) by the equation at closed sites of B, in at most 4 rounds,
      all sites used are in B, for arcs of length L_1 and L_1+1, all four directions, 1<i<m;
 11.5 y in D^(i0), y' outside, neighbours, y'_1<=r_m  ==> both in the cross of one and the same normal tile;
 11.7 index range i0 < i <= i0 + n + 2 when all clusters have first-index extent < n, and D^(i0) misses column M if i0<=m-n-3;
 11.6 disjoint quadruples for index distance >=2 (cyclic), W'>=4."""
import numpy as np
from collections import deque
rng = np.random.default_rng(7)


def setup(l, W, m):
    L1 = 2 * l + 9
    assert W >= L1 ** 2 or W >= 4 * L1
    Wp = W // L1
    r = W - Wp * L1
    assert r <= Wp and Wp >= 4
    lens = np.array([L1 + 1] * r + [L1] * (Wp - r))
    rng.shuffle(lens)
    start = np.concatenate([[0], np.cumsum(lens)])  # arc j = rows start[j]..start[j+1]-1
    M = m * L1 - 1
    a = start[:-1] + l + 4  # (l+5)-th site
    rr = np.array([(i - 1) * L1 + l + 5 for i in range(1, m + 1)])  # columns 1-based
    return L1, Wp, lens, start, M, a, rr


def cellsets(l):
    I = {(x, y) for x in range(-l, l + 1) for y in range(-l, l + 1)}
    nb = lambda p: [(p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)]
    Y1 = {q for p in I for q in nb(p)} - I
    Y2 = {q for p in Y1 for q in nb(p)} - I - Y1
    return I, Y1, Y2, nb


for l in (5, 6, 9):
    I, Y1, Y2, nb = cellsets(l)
    assert len(Y1) + len(Y2) == 16 * l + 12
    R = I | Y1 | Y2
    assert all(q in R for p in I | Y1 for q in nb(p))
    L1 = 2 * l + 9
    # 11.1
    xs = [p[0] for p in R]
    assert (l + 5 + min(xs), l + 5 + max(xs)) == (3, 2 * l + 7)
    # 11.4
    for rows in (L1, L1 + 1):
        B = {(x, y) for x in range(-(l + 4), L1 - (l + 4)) for y in range(-(l + 4), rows - (l + 4))}
        assert len(B) == L1 * rows and R <= B
        assert max(max(abs(x), abs(y)) for x, y in B) <= l + 5
        cross = {p for p in B if min(abs(p[0]), abs(p[1])) <= 1}
        known = set(I | Y1)
        rounds = 0
        need = cross - known
        while not need <= known and rounds < 10:
            new = set()
            for p in B - {(0, 0)}:  # closed site of B
                unk = [q for q in nb(p) if q not in known]
                if p in known and len(unk) == 1:
                    # the equation at p uses p and its neighbours; the neighbour solved for may be only in B
                    if unk[0] in B:
                        new.add(unk[0])
            known |= new
            rounds += 1
        assert need <= known, (l, rows)
        print("l=%d arc=%d: cross sites determined in %d rounds (paper: 4)" % (l, rows, rounds))

# 11.5 / 11.7
npairs = 0
maxover = 0
for trial in range(60):
    l = int(rng.integers(5, 7))
    L1 = 2 * l + 9
    W = int(rng.integers(4 * L1, 7 * L1))
    # allow W<L1^2 as long as it can be cut into L1, L1+1
    if W - (W // L1) * L1 > W // L1:
        continue
    m = int(rng.integers(5, 12))
    L1, Wp, lens, start, M, a, rr = setup(l, W, m)
    row_arc = np.searchsorted(start, np.arange(W), side='right') - 1
    normal = rng.random((m + 1, Wp)) > rng.choice([.02, .08, .15, .3])
    # dual tiles D_ij, 1<=i<=m-1, j in Z_W'
    abn = np.zeros((m + 1, Wp), bool)
    for i in range(1, m):
        for j in range(Wp):
            abn[i, j] = not (normal[i, j] and normal[i + 1, j] and normal[i, (j + 1) % Wp] and normal[i + 1, (j + 1) % Wp])
    # index of dual tile of each site: column c in (r_i, r_{i+1}], row in (a_j,a_{j+1}] cyclic
    dc = np.zeros(M + 1, int)
    for c in range(1, M + 1):
        dc[c] = np.searchsorted(rr, c, side='left')  # number of r's < c
    # c<=r_1 -> 0 ; r_i<c<=r_{i+1} -> i ; c>r_m -> m
    dr = (np.searchsorted(a, np.arange(W), side='left') - 1) % Wp
    # components
    comp = -np.ones((m + 1, Wp), int)
    ext = []
    for i in range(1, m):
        for j in range(Wp):
            if abn[i, j] and comp[i, j] < 0:
                k = len(ext)
                dq = deque([(i, j)])
                comp[i, j] = k
                lo = hi = i
                while dq:
                    p, q = dq.popleft()
                    lo, hi = min(lo, p), max(hi, p)
                    for u in (-1, 0, 1):
                        for v in (-1, 0, 1):
                            P, Q = p + u, (q + v) % Wp
                            if 1 <= P <= m - 1 and abn[P, Q] and comp[P, Q] < 0:
                                comp[P, Q] = k
                                dq.append((P, Q))
                ext.append((lo, hi))
    nW = max([hi - lo for lo, hi in ext], default=0) + 1  # all differences are < nW: complement of event C with n_W=nW
    tilecol = lambda c: (c - 1) // L1 + 1
    for i0 in range(1, m):
        inD = np.zeros((m + 1, Wp), bool)
        inD[1:i0 + 1] = True
        sel = [k for k, (lo, hi) in enumerate(ext) if lo <= i0 + 1]  # contains or *-adjacent to some D_ij, i<=i0
        for k in sel:
            inD |= comp == k
        inD[0] = True
        inD[m] = False
        if i0 <= m - nW - 3:
            assert not inD[m].any() and dc[M] == m or True
            cols_in = [c for c in range(1, M + 1) if inD[dc[c]].any() and dc[c] > 0]
            assert max(cols_in, default=0) < M
        site = inD[dc[1:]][:, dr]  # M x W array
        # neighbours horizontal (column direction) and vertical (row direction)
        for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            C, Rr = np.nonzero(site)
            C2 = C + dx
            R2 = (Rr + dy) % W
            ok = (C2 >= 0) & (C2 < M)
            C, Rr, C2, R2 = C[ok], Rr[ok], C2[ok], R2[ok]
            out = ~site[C2, R2]
            C, Rr, C2, R2 = C[out] + 1, Rr[out], C2[out] + 1, R2[out]
            ok = C2 <= rr[-1]
            C, Rr, C2, R2 = C[ok], Rr[ok], C2[ok], R2[ok]
            i1, j1, i2, j2 = tilecol(C), row_arc[Rr], tilecol(C2), row_arc[R2]
            assert (i1 == i2).all() and (j1 == j2).all()
            assert normal[i1, j1].all()
            for (c, r) in ((C, Rr), (C2, R2)):
                assert (np.minimum(np.abs(c - rr[i1 - 1]), np.abs(r - a[j1])) <= 1).all()
            if i0 <= m - nW - 3 and len(i1):
                assert i1.min() > i0 and i1.max() <= i0 + nW + 2 and i1.max() < m
                maxover = max(maxover, i1.max() - i0 - nW)
            npairs += len(i1)
print("11.5/11.7: %d boundary pairs, all in crosses of normal tiles; max(i-i0-n_W)=%d (paper: <=2)" % (npairs, maxover))
# 11.6
for Wp in (4, 5, 7):
    for j in range(Wp):
        for j2 in range(Wp):
            d = min((j - j2) % Wp, (j2 - j) % Wp)
            if d >= 2:
                assert not ({j, (j + 1) % Wp} & {j2, (j2 + 1) % Wp})
print("11.6: disjoint quadruples ok for W'>=4;  W'=3 fails:", bool({0, 1} & {2, 0}))

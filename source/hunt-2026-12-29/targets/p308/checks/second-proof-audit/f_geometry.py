"""Brute force check of the combinatorial geometry of 11.1, 11.4-11.7 (integer arithmetic)."""
import numpy as np, itertools, sys
rng = np.random.default_rng(3)

def ringset(ell):
    I = {(a, b) for a in range(-ell, ell+1) for b in range(-ell, ell+1)}
    nb = lambda s: [(s[0]+1, s[1]), (s[0]-1, s[1]), (s[0], s[1]+1), (s[0], s[1]-1)]
    Y1 = {t for s in I for t in nb(s)}-I
    Y2 = {t for s in Y1 for t in nb(s)}-I-Y1
    return I, Y1, Y2

for ell in range(2, 12):
    I, Y1, Y2 = ringset(ell)
    assert len(Y1)+len(Y2) == 16*ell+12
    R = I | Y1 | Y2
    for s in I | Y1:
        for t in [(s[0]+1, s[1]), (s[0]-1, s[1]), (s[0], s[1]+1), (s[0], s[1]-1)]: assert t in R

def run(ell, W, m, pab, trials):
    L1 = 2*ell+9
    Wp = W//L1; extra = W-Wp*L1
    assert Wp >= 4 and extra <= Wp
    lens = [L1+1 if j < extra else L1 for j in range(Wp)]
    rng.shuffle(lens)
    starts = np.concatenate([[0], np.cumsum(lens)])        # arcs: rows starts[j]..starts[j+1]-1
    a = np.array([starts[j]+ell+4 for j in range(Wp)])      # (ell+5)-th site
    M = m*L1-1
    I, Y1, Y2 = ringset(ell); R = I | Y1 | Y2
    r = [None]+[(i-1)*L1+ell+5 for i in range(1, m+1)]
    tile_row = np.zeros(W, int)
    for j in range(Wp): tile_row[starts[j]:starts[j+1]] = j
    # 11.1
    occ = set()
    for i in range(1, m+1):
        for j in range(Wp):
            for (p, q) in R:
                c = r[i]+p; rr = a[j]+q
                assert 1 <= c <= M and (i-1)*L1+3 <= c <= (i-1)*L1+2*ell+7
                assert starts[j]+2 <= rr <= starts[j]+2*ell+6
                assert (c, rr) not in occ; occ.add((c, rr))
    cols = {c for c, _ in occ}
    assert 1 not in cols and M not in cols
    for i in range(1, m): assert not ({i*L1-1, i*L1, i*L1+1} & cols)
    # dual row index of each row: j with row in (a_j, a_{j+1}] cyclic
    drow = np.zeros(W, int)
    for j in range(Wp):
        k = (a[j]+1) % W
        while True:
            drow[k] = j
            if k == a[(j+1) % Wp]: break
            k = (k+1) % W
    dcol = np.zeros(M+2, int)                                # dual col index i with r_i<c<=r_{i+1}; 0 if c<=r_1 ; m if c>r_m
    for c in range(1, M+1): dcol[c] = sum(1 for i in range(1, m+1) if r[i] < c)
    stats = 0; maxn = 0
    for _ in range(trials):
        normal = rng.random((m+1, Wp)) > pab                 # tile (i,j), i=1..m
        ab = np.zeros((m+1, Wp), bool)                       # dual tiles i=1..m-1
        for i in range(1, m):
            for j in range(Wp): ab[i, j] = not (normal[i, j] and normal[i+1, j] and normal[i, (j+1) % Wp] and normal[i+1, (j+1) % Wp])
        comp = -np.ones((m+1, Wp), int); nc = 0; spans = []
        for i in range(1, m):
            for j in range(Wp):
                if ab[i, j] and comp[i, j] < 0:
                    st = [(i, j)]; comp[i, j] = nc; mem = []
                    while st:
                        x = st.pop(); mem.append(x)
                        for di in (-1, 0, 1):
                            for dj in (-1, 0, 1):
                                y = (x[0]+di, (x[1]+dj) % Wp)
                                if 1 <= y[0] <= m-1 and ab[y] and comp[y] < 0: comp[y] = nc; st.append(y)
                    ii = [x[0] for x in mem]; spans.append((min(ii), max(ii), mem)); nc += 1
        spread = max([s[1]-s[0] for s in spans], default=0)
        nW = spread+1                                        # outside C: differ by at most n_W-1
        maxn = max(maxn, nW)
        for i0 in range(1, m-nW-3+1):
            D = np.zeros((m+1, Wp), bool); D[1:i0+1] = True
            for lo, hi, mem in spans:
                if lo <= i0+1:
                    ok = any(x[0] <= i0 for x in mem) or any((x[0] == i0+1) for x in mem)   # contains or *-adjacent to index<=i0
                    if ok:
                        for x in mem: D[x] = True
            assert D[i0+nW+1:].sum() == 0
            inD = lambda c, rr: (dcol[c] == 0) or (dcol[c] <= m-1 and D[dcol[c], drow[rr]])
            # boundary pairs
            for c in range(1, M+1):
                for rr in range(W):
                    if not inD(c, rr): continue
                    for (c2, r2) in ((c+1, rr), (c-1, rr), (c, (rr+1) % W), (c, (rr-1) % W)):
                        if not (1 <= c2 <= M) or inD(c2, r2): continue
                        assert c2 <= r[m]
                        ti, tj = (c-1)//L1+1, tile_row[rr]; ti2, tj2 = (c2-1)//L1+1, tile_row[r2]
                        assert (ti, tj) == (ti2, tj2), 'same tile'
                        assert normal[ti, tj], 'normal'
                        for (x, y) in ((c, rr), (c2, r2)):
                            da = x-r[ti]; db = y-a[tj]
                            assert min(abs(da), abs(db)) <= 1 and max(abs(da), abs(db)) <= ell+5
                        assert i0 < ti <= i0+nW+1 < m
                        stats += 1
    return stats, maxn

print('ell=5 W=78 m=12:', run(5, 78, 12, 0.03, 25))
print('ell=5 W=97 m=14:', run(5, 97, 14, 0.06, 15))
print('ell=6 W=86 m=12:', run(6, 86, 12, 0.02, 15))

# 11.4: propagation through the equation, offsets
for ell in (5, 6, 9):
    I, Y1, Y2 = ringset(ell)
    for maxoff in (ell+4, ell+5):
        known = set(I | Y1)
        for ip in range(1, 5):
            new = set()
            for ap in range(-(ell-ip), ell-ip+1):
                tgt = (ell+1+ip, ap); eq = (ell+ip, ap)
                need = [eq, (ell+ip-1, ap), (ell+ip, ap+1), (ell+ip, ap-1)]
                if tgt[0] > maxoff: continue
                assert all(x in known for x in need), (ell, ip, ap)
                assert eq[0] <= maxoff and eq != (0, 0)
                new.add(tgt)
            known |= new
        for ap in (-1, 0, 1):
            for x in range(0, maxoff+1): assert (x, ap) in known
print('propagation ok')

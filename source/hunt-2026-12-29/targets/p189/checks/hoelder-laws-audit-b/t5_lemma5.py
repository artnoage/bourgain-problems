"""Test 5: the steps of [G, Lemma 5] (= Lemma 5 of the object) in boxes with R >= 8d+6, for unbounded and singular laws.
Double precision, no proof.  For every mode i1 with |x_{i1}| <= R/2: S = all modes with |x_i| <= R/2 whose centre has first
coordinate <= first coordinate of x_{i1}.  The site z is found by the path of the proof.  Checked, with measured numbers
eta (max of |phi_i| in |x-z|<=d+1, i in S) and local gaps gam_i:
  path:   |phi(next)| >= |phi(y)|/D_0, D_0 = 2 max|V| + 4D;  z in Lambda^0;  |phi_{i1}(z)| >= D_0^(-3d) N^(-1/2)   (4.8)
  (a1)    |E_i - lambda_{j(i)}| <= 2 sqrt(D) eta ;  the map i -> j(i) is injective on the tested modes
  (a2)    c_j <= (12 D eta/gam_i)^2
  (a3)    E_i = lambda_j + e_j(V_z): residual of (4.3), relative to c_j (only if c_j > 1e-22)
  (c)     c_j >= (9/16) |V_z - v_j|^2 phi_i(z)^2
  (b1)    |lambda_j - lambda~_j| <= 4 D N^(1/2) eta
  (b2)    |v_j - Phi_z(lambda~_j)| / (N^(1/2) eta'/gam_i^2), eta' = max(eta, Q_{B'}(y,w), y~z, |w-z|=d) as in (E4), (E5)
          (the proof gives a constant: sqrt(2D) 4D + 24 D sqrt(2D) + (1+8D) 4D for gam_i <= 1)
Path ratios are only recorded for |phi(y)| > 1e-13 (rounding).
Modes with 2 sqrt(D) eta >= gam_i/4 or 8 D eta^2/gam_i^2 > 1/4 are skipped (the hypotheses of the steps fail)."""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 11)


def sample(law, n):
    if law == 'gauss':
        return 12 * rng.standard_normal(n)
    if law == 'cauchy':
        return 6 * np.tan(np.pi * (rng.random(n) - .5))
    if law == 'cantor':
        return 40 * sum(2 * rng.integers(0, 2, n) * 3.0 ** (-k) for k in range(1, 34))
    raise ValueError


def run(D, R, d, law, nsites=40):
    assert R >= 8 * d + 6
    P = np.array(list(itertools.product(range(-R, R + 1), repeat=D)))
    N = len(P)
    idx = {tuple(p): i for i, p in enumerate(P)}
    V = sample(law, N)
    A = np.zeros((N, N))
    for i, p in enumerate(P):
        for k in range(D):
            q = p.copy()
            q[k] += 1
            j = idx.get(tuple(q))
            if j is not None:
                A[i, j] = A[j, i] = 1
    H = A + np.diag(V)
    E, Q = np.linalg.eigh(H)
    cen = P[np.abs(Q).argmax(0)]
    inner = np.abs(cen).max(1) <= R / 2
    D0 = 2 * np.abs(V).max() + 4 * D
    cand = [i for i in range(N) if inner[i]]
    rng.shuffle(cand)
    res = dict(path=np.inf, r48=np.inf, a1=0., a2=0., a3=0., c=0., b1=0., b2=0.)
    small = 0
    tested = skipped = 0
    inj = True
    for i1 in cand[:nsites]:
        phi = Q[:, i1]
        a = cen[i1][0]
        y = cen[i1].copy()
        while y[0] < a + 3 * d:
            yp = y.copy()
            yp[0] += 1
            opts = [yp]
            for k in range(D):
                for e in (1, -1):
                    w = yp.copy()
                    w[k] += e
                    if tuple(w) != tuple(y) and tuple(w) in idx:
                        opts.append(w)
            nxt = max(opts, key=lambda w: abs(phi[idx[tuple(w)]]))
            if abs(phi[idx[tuple(y)]]) > 1e-13:
                res['path'] = min(res['path'], D0 * abs(phi[idx[tuple(nxt)]]) / abs(phi[idx[tuple(y)]]))
            else:
                small += 1
            y = nxt
        z = y
        assert np.abs(z).max() + d + 1 <= R
        iz = idx[tuple(z)]
        if abs(phi[iz]) > 1e-13:
            res['r48'] = min(res['r48'], np.log10(abs(phi[iz])) - (-3 * d * np.log10(D0) - .5 * np.log10(N)))
        dist = np.abs(P - z).max(1)
        S = [i for i in range(N) if inner[i] and cen[i][0] <= a]
        eta = np.abs(Q[np.ix_(dist <= d + 1, S)]).max()
        keep = np.arange(N) != iz
        H1 = H[np.ix_(keep, keep)]
        L, Psi = np.linalg.eigh(H1)
        Gam = A[keep, iz]
        cpl = (Gam @ Psi) ** 2
        out = dist > d
        Lt = np.linalg.eigvalsh(H[np.ix_(out, out)])
        bb = (dist <= d) & keep
        Hb = H[np.ix_(bb, bb)]
        Eb, Qb = np.linalg.eigh(Hb)
        gb = (A[bb, iz] @ Qb) ** 2
        ww = dist[bb] == d
        etaq = (np.abs(Qb[A[bb, iz] == 1]) @ np.abs(Qb[ww]).T).max()
        Phi = lambda x: x - np.sum(gb / (x - Eb))
        js = []
        for i in S:
            j = np.abs(L - E[i]).argmin()
            lt = Lt[np.abs(Lt - L[j]).argmin()]
            g1 = np.abs(np.delete(L, j) - L[j]).min()
            g2 = np.abs(np.delete(E, i) - E[i]).min()
            g3 = np.abs(Eb - lt).min()
            gam = min(1., g1, g2, g3)
            if 2 * np.sqrt(D) * eta >= gam / 4 or 8 * D * eta ** 2 / gam ** 2 > .25:
                skipped += 1
                continue
            tested += 1
            js.append(j)
            oth = np.arange(len(L)) != j
            vj = L[j] - np.sum(cpl[oth] / (L[j] - L[oth]))
            sg = abs(V[iz] - vj)
            res['a1'] = max(res['a1'], abs(E[i] - L[j]) / (2 * np.sqrt(D) * eta))
            res['a2'] = max(res['a2'], cpl[j] / (12 * D * eta / gam) ** 2)
            if cpl[j] <= sg ** 2 * gam ** 2 / (40 * D):
                e = cpl[j] / (vj - V[iz])
                for _ in range(50):
                    tau = e + np.sum(cpl[oth] * e / ((L[j] - L[oth]) * (L[j] - L[oth] + e)))
                    e = cpl[j] / (vj - V[iz] + tau)
                res['a3'] = max(res['a3'], abs(E[i] - L[j] - e))
                if cpl[j] > 1e-22:
                    res['c'] = max(res['c'], 9 / 16 * sg ** 2 * Q[iz, i] ** 2 / cpl[j])
            res['b1'] = max(res['b1'], (abs(L[j] - lt) - 1e-12) / (4 * D * np.sqrt(N) * eta))
            if abs(L[j] - lt) <= gam / 4:
                res['b2'] = max(res['b2'], (abs(vj - Phi(lt)) - 1e-11) / (np.sqrt(N) * max(eta, etaq) / gam ** 2))
        inj = inj and len(set(js)) == len(js)
    print("D=%d R=%d d=%d N=%d %-7s max|V|=%.1e modes tested %6d skipped %6d | path ratio >= %.2f (>=1)  (4.8): log10 lhs/rhs >= %.1f (>=0)"
          "  (a1) %.3f  (a2) %.1e  (a3) max |E_i-lambda_j-e_j| %.1e  (c) %.4f  injective %s  (b1) %.1e  (b2) %.1e (<= %.0f)"
          % (D, R, d, N, law, np.abs(V).max(), tested, skipped, res['path'], res['r48'], res['a1'], res['a2'], res['a3'], res['c'], inj, res['b1'], res['b2'], np.sqrt(2 * D) * 4 * D + 24 * D * np.sqrt(2 * D) + (1 + 8 * D) * 4 * D), flush=True)


if __name__ == '__main__':
    for law in ('gauss', 'cauchy', 'cantor'):
        for (R, d) in ((14, 1), (22, 2), (30, 3), (60, 3)):
            run(1, R, d, law)
        run(2, 14, 1, law, nsites=12)
        run(2, 22, 2, law, nsites=4)

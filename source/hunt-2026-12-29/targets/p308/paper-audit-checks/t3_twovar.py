"""Two-variable lemma (Lemma 21): how large can  R(lambda) = int_{|Z_x|>lambda} n dt / int n dt  be?

Environments: all symmetric unitary matrices S on the ports U + Y + P' (extra unit ports at y1, y2) with S xi = conj(xi),
xi = e_{x'} + e_{x''} + e_{y1} + e_{y2} - (E+i) e_x.   This is exactly the information that the equation at x gives.
Closing y_i with t_i gives the system of the lemma.  t_1-integrals are exact, t_2-integrals are adaptive (Gauss 10/20)."""
import sys
import numpy as np

GL1 = np.polynomial.legendre.leggauss(8)
GL2 = np.polynomial.legendre.leggauss(16)
# index convention: 0=x, 1=x', 2=x'', 3=x''', 4=y1, 5=y2, 6..=P'; the port j is index 6


def make_S(Q):
    return Q.conj() @ Q.conj().T


def xi_vec(M, E):
    xi = np.zeros(M, complex)
    xi[[1, 2, 4, 5]] = 1
    xi[0] = -(E + 1j)
    return xi


def complete(xi, rng):
    M = len(xi)
    X = rng.normal(size=(M, M)) + 1j * rng.normal(size=(M, M))
    X[:, 0] = xi / np.linalg.norm(xi)
    Q, R = np.linalg.qr(X)
    Q[:, 0] *= R[0, 0] / abs(R[0, 0])
    return Q


def reduced(S, j=6):
    G = (S - np.eye(len(S))) / 2j
    Y = [4, 5]
    U = [0, 1, 2, 3]
    GYi = np.linalg.inv(G[np.ix_(Y, Y)])
    B0 = GYi + 1j * np.eye(2)
    c = GYi @ G[Y, j]
    b = G[np.ix_(U, Y)] @ GYi
    a = G[U, j] - G[np.ix_(U, Y)] @ GYi @ G[Y, j]
    v0 = G[0, 0] - G[0, Y] @ GYi @ G[Y, 0]       # = -1/nu_0
    return B0, c, b, a, v0


def inner(t2, red, lam):
    """exact t_1 integrals over [-1,1]: total and over {|Z_x|>lam}; t2 array"""
    B0, c, b, a, v0 = red
    B22 = t2 + B0[1, 1]
    B12 = B0[0, 1]
    b11 = B0[0, 0]
    z1 = -b11 + B12 ** 2 / B22
    p, q = z1.real, np.maximum(z1.imag, 1e-300)

    def moebius(a_, b1, b2, c1, c2):
        A = a_ + b2 * c2 / B22
        # value * (t1 - z1) at t1 = z1:  C = residue
        C = (b1 - b2 * B12 / B22) * (c1 - c2 * B12 / B22)
        return A, C

    As, Cs = [], []
    for u in range(4):
        A, C = moebius(a[u], b[u, 0], b[u, 1], c[0], c[1])
        As.append(A)
        Cs.append(C)
    As, Cs = np.array(As), np.array(Cs)
    A2 = np.sum(np.abs(As) ** 2, axis=0)
    C2 = np.sum(np.abs(Cs) ** 2, axis=0)
    X = np.sum(As.conj() * Cs, axis=0)

    def I(lo, hi):
        l = np.log((hi - z1) / (lo - z1) + 0j)
        # continuous branch: arg(hi-z1)-arg(lo-z1) in [0, pi)
        im = np.angle(hi - z1) - np.angle(lo - z1)
        im = np.where(im < -1e-9, im + 2 * np.pi, im)
        L = l.real + 1j * im
        at = np.arctan2((hi - lo) * q, q ** 2 + (hi - p) * (lo - p))
        at = np.where(at < 0, at + np.pi, at)
        return A2 * (hi - lo) + 2 * np.real(X * L) + C2 * at / q

    one = np.ones_like(t2)
    tot = I(-one, one)
    Ax, Cx = moebius(v0, b[0, 0], b[0, 1], b[0, 0], b[0, 1])
    Dx = Cx - Ax * z1                      # V = (Ax t + Dx)/(t - z1)
    # |(t - z1) + i (Ax t + Dx)|^2 - lam^2 |Ax t + Dx|^2 > 0
    u1, u0 = 1 + 1j * Ax, -z1 + 1j * Dx
    q2 = np.abs(u1) ** 2 - lam ** 2 * np.abs(Ax) ** 2
    q1 = 2 * np.real(u1.conj() * u0) - 2 * lam ** 2 * np.real(Ax.conj() * Dx)
    q0 = np.abs(u0) ** 2 - lam ** 2 * np.abs(Dx) ** 2
    disc = q1 ** 2 - 4 * q2 * q0
    res = np.zeros_like(t2)
    pos = disc > 0
    sq = np.sqrt(np.where(pos, disc, 0))
    qq = -0.5 * (q1 + np.where(q1 >= 0, sq, -sq))
    with np.errstate(all='ignore'):
        r1 = qq / q2
        r2 = q0 / qq
    lo, hi = np.fmin(r1, r2), np.fmax(r1, r2)
    # q2<0 : positive between the roots; q2>0 : positive outside
    lo_c, hi_c = np.clip(np.nan_to_num(lo, nan=-1), -1, 1), np.clip(np.nan_to_num(hi, nan=-1), -1, 1)
    btw = I(lo_c, np.maximum(hi_c, lo_c)) * (hi_c > lo_c)
    res = np.where(q2 < 0, np.where(pos, btw, 0), np.where(pos, tot - btw, np.where(q0 > 0, tot, 0)))
    return tot, res


def ratio(S, lam, j=6, tol=1e-6, full=False):
    red = reduced(S, j)
    lo = np.linspace(-1, 1, 17)[:-1]
    hi = np.linspace(-1, 1, 17)[1:]
    T = R = 0.0
    err = 0.0
    for depth in range(60):
        if len(lo) == 0:
            break
        mid, half = (lo + hi) / 2, (hi - lo) / 2
        out = []
        for x, w in (GL1, GL2):
            t = (mid[:, None] + half[:, None] * x[None, :])
            a, b_ = inner(t.ravel(), red, lam)
            out.append(((a.reshape(t.shape) * w).sum(1) * half, (b_.reshape(t.shape) * w).sum(1) * half))
        (a1, r1), (a2, r2) = out
        totest = T + a2.sum()
        resest = R + r2.sum()
        e = np.abs(a1 - a2) / max(totest, 1e-300) + np.abs(r1 - r2) / max(resest, 1e-9 * totest, 1e-300)
        ok = (e < tol * 10) | (half < 1e-15)
        T += a2[ok].sum()
        R += r2[ok].sum()
        lo2, hi2, m2 = lo[~ok], hi[~ok], mid[~ok]
        lo, hi = np.concatenate([lo2, m2]), np.concatenate([m2, hi2])
        if len(lo) > 4000:
            break
    return R / T


def brute(S, lam, n=1500, j=6):
    red = reduced(S, j)
    B0, c, b, a, v0 = red
    t = (np.arange(n) + 0.5) / n * 2 - 1
    t1, t2 = np.meshgrid(t, t, indexing='ij')
    B11, B22, B12 = t1 + B0[0, 0], t2 + B0[1, 1], B0[0, 1]
    det = B11 * B22 - B12 ** 2
    r1, r2 = (B22 * c[0] - B12 * c[1]) / det, (-B12 * c[0] + B11 * c[1]) / det
    nn = sum(np.abs(a[u] + b[u, 0] * r1 + b[u, 1] * r2) ** 2 for u in range(4))
    V = v0 + (b[0, 0] ** 2 * B22 - 2 * b[0, 0] * b[0, 1] * B12 + b[0, 1] ** 2 * B11) / det
    Z = np.abs(-1 / V - 1j)
    return nn[Z > lam].sum() / nn.sum()


if __name__ == '__main__':
    seed = int(sys.argv[1])
    rng = np.random.default_rng(seed)
    if len(sys.argv) > 2 and sys.argv[2] == 'check':
        w = 0
        for _ in range(30):
            M = 6 + rng.integers(1, 4)
            E = rng.uniform(-1, 1)
            Q = complete(xi_vec(M, E), rng)
            S = make_S(Q)
            xi = xi_vec(M, E)
            assert np.abs(S @ xi - xi.conj()).max() < 1e-10 and np.abs(S - S.T).max() < 1e-10
            lam = rng.choice([1.5, 3, 6])
            x, y = ratio(S, lam), brute(S, lam)
            w = max(w, abs(x - y))
        print('check of the quadrature against a 1500^2 grid, largest difference of the ratios:', w)
        sys.exit()
    # maximisation by a multi-scale random local search on the unitary group (first column fixed)
    lams = [10, 30, 100, 300, 1000, 3000, 10000]
    for lam in lams:
        bestall = (0, None)
        for start in range(6):
            M = 6 + int(rng.integers(1, 4))
            E = rng.uniform(-1, 1)
            Q = complete(xi_vec(M, E), rng)
            best = ratio(make_S(Q), lam)
            for _ in range(60):
                E2 = rng.uniform(-1, 1)
                Q2 = complete(xi_vec(M, E2), rng)
                r = ratio(make_S(Q2), lam)
                if r > best:
                    best, Q, E = r, Q2, E2
            fail = 0
            for it in range(2500):
                eps = 10 ** rng.uniform(-5, 0.3)
                K = rng.normal(size=(M, M)) + 1j * rng.normal(size=(M, M))
                if rng.random() < 0.5:
                    mask = rng.random((M, M)) < 0.2
                    K = K * mask
                K = (K - K.conj().T) / 2
                E2 = np.clip(E + (rng.normal() * eps if rng.random() < 0.3 else 0), -1, 1)
                # rotate inside, then restore the first column by a Householder type completion
                w_, U_ = np.linalg.eigh(1j * K)
                Q2 = Q @ (U_ * np.exp(-1j * eps * w_)) @ U_.conj().T
                X = Q2.copy()
                xi = xi_vec(M, E2)
                X[:, 0] = xi / np.linalg.norm(xi)
                try:
                    QQ, RR = np.linalg.qr(X)
                    QQ = QQ * (np.diag(RR) / np.abs(np.diag(RR)))
                    r = ratio(make_S(QQ), lam)
                except Exception:
                    continue
                if np.isfinite(r) and r > best:
                    best, Q, E = r, QQ, E2
                    fail = 0
                else:
                    fail += 1
                    if fail > 700:
                        break
            if best > bestall[0]:
                bestall = (best, make_S(Q), M, E)
        print(f'seed {seed} lambda={lam:6d}  sup R found = {bestall[0]:.4e}   lambda*R = {lam * bestall[0]:.3f}  lambda^(1/2)*R = {lam ** 0.5 * bestall[0]:.3f}  (M={bestall[2]}, E={bestall[3]:.2f})', flush=True)
        np.save(f'worst_{seed}_{lam}.npy', bestall[1])

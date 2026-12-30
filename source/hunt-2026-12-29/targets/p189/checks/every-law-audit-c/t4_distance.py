"""T4: Section 8.1, 8.2 and Section 7.2(c) by simulation.
(i) (8.2), 'at most two active points', (8.3) for all x,y in a window, random selected sets;
(ii) Lemma 12: empirical P(X_*>kW) against 4 e^{-k};
(iii) the identity (8.4) for a random F and random u (derivative computed from the equation);
(iv) the pigeonhole step (7.5),(7.6) and the weighted version of the audit for random and for exponential profiles."""
import numpy as np, math, random
rng = np.random.default_rng(12345)


def build(R, varpi, blocks, d0):
    n = 2 * R + 1
    m = math.ceil(8 / varpi)
    W = n * m
    L = W * blocks
    sel = []
    for side in (1, -1):
        for l in range(blocks):
            tests = [side * (l * W + 1 + i * n) for i in range(m)]
            good = rng.random(m) < varpi
            idx = np.flatnonzero(good)
            if len(idx):
                sel.append(tests[idx[0]])
    sel = np.array(sorted(sel))
    act = sel[np.abs(sel) >= d0 + R + 1]
    xs = np.arange(-L, L + 1)
    def T(points):
        c = np.zeros(2 * L + 1)
        ind = np.zeros(2 * L + 1); ind[points + L] = 1
        pos = np.cumsum(ind[L + 1:]); neg = np.cumsum(ind[:L][::-1])
        c[L + 1:] = pos; c[:L] = neg[::-1]
        return W * c
    return n, W, L, sel, act, xs, T(sel), T(act)


def test_i():
    bad = 0; cnt = 0
    for R in (1, 2, 5):
        for varpi in (0.5, 0.2, 0.05):
            for rep in range(12):
                d0 = float(rng.choice([0, 0.5, R, 3.7 * R, 100, 777.3]))
                n, W, L, sel, act, xs, T0, T = build(R, varpi, 12, d0)
                assert 16 * n <= W <= 9 * n / varpi
                # first inequality of (8.2): sup of T(x)-|x| type quantities over all pairs on a grid of x containing all jumps
                pts = np.unique(np.concatenate([xs[::max(1, W // 7)], act, act - 1, act + 1, [-1, 0, 1]]))
                pts = pts[np.abs(pts) <= L]
                Tx = T[pts + L]
                D = np.abs(Tx[:, None] - Tx[None, :]) - np.abs(pts[:, None] - pts[None, :])
                bad += (D > 2 * W).sum(); cnt += D.size
                bad += (T > T0).sum() + (T0 > np.abs(xs) + W).sum() + (T0 > T + d0 + 2 * W).sum()
                # neighbours with different T
                ch = np.flatnonzero(T[1:] != T[:-1])
                for c in ch:
                    x, y = xs[c], xs[c + 1]
                    b = y if abs(y) > abs(x) else x
                    bad += (b not in act) or (T[b + L] != T[(b - np.sign(b)) + L] + W)
                bad += (len(ch) != len(act))
                # at most two active points in every interval of radius R+1
                ind = np.zeros(2 * L + 1); ind[act + L] = 1
                w = np.convolve(ind, np.ones(2 * R + 3), 'same')
                bad += (w > 2).sum()
                # (8.3) with X_* of the window
                Xs = max(0, (np.abs(xs) - 2 * T0).max())
                bad += (np.abs(xs) > 2 * T + 2 * (d0 + 2 * W) + Xs).sum()
    print('(i) (8.2), (8.3), jumps, at most two active points: number of pairs', cnt, ' violations', bad)


def test_ii():
    # work with the block structure only (a block is empty with probability (1-varpi)^m <= e^-8) and also with an
    # artificially large probability of empty blocks e^-8 replaced by 1/4 to see events at all: then 2^h (1/4)^{h/2}=1 is useless;
    # so we report only the true model.
    R, varpi = 1, 0.5
    n = 3; m = math.ceil(8 / varpi); W = n * m
    N = 4_000_00; H = 12
    tests_good = rng.random((N, 2, H, m)) < varpi
    first = np.where(tests_good.any(-1), tests_good.argmax(-1), -1)  # index of the selected test point
    X = np.zeros(N)
    for side in range(2):
        cum = np.zeros(N)
        for h in range(H):
            f = first[:, side, h]
            pos = np.where(f >= 0, h * W + 1 + f * n, (h + 1) * W + 1)  # the jump position
            # sup of |x|-2T0 before the jump inside this block is at x=pos-1
            X = np.maximum(X, np.minimum(pos - 1, (h + 1) * W) - 2 * W * cum)
            cum += (f >= 0)
    print('(ii) Lemma 12, W=%d: ' % W + '; '.join(f'k={k}: P(X_*>kW)={np.mean(X > k * W):.2e} <= {4 * math.exp(-k):.2e}' for k in range(4)))


def test_iii():
    worst = 0
    for rep in range(200):
        R = int(rng.choice([1, 2]))
        n, W, L, sel, act, xs, T0, T = build(R, 0.5, 3, float(rng.choice([0, 5, 30])))
        N = len(xs)
        u = (rng.normal(size=N) + 1j * rng.normal(size=N)) * (np.abs(xs) < L - 3)
        V = rng.choice([-1.0, 1.0], size=N); lam = 0.7; p = 1
        Hu = V * u; Hu[1:] += u[:-1]; Hu[:-1] += u[1:]
        du = -1j * (Hu + lam * np.abs(u) ** (2 * p) * u)
        coef = rng.normal(size=5)
        F = lambda z: sum(c * np.sin((k + 1) * z / (3.0 * W) + k) for k, c in enumerate(coef))
        lhs = np.sum(F(T) * 2 * (np.conj(u) * du).real)
        rhs = 0.0
        for b in act:
            bp = b - int(np.sign(b))
            j = 2 * (np.conj(u[b + L]) * u[bp + L]).imag
            rhs += (F(T[b + L]) - F(T[b + L] - W)) * j
        worst = max(worst, abs(lhs - rhs) / np.sum(np.abs(u) ** 2))
    print('(iii) identity (8.4): largest defect', f'{worst:.1e}')


def test_iv():
    # profile rho on [x*-ell, x*+ell], rho<=mu, rho(x*)=mu; good points random with gaps < W
    fails = 0; failw = 0; tot = 0
    for rep in range(3000):
        R = int(rng.integers(1, 4)); W = int(rng.integers(2 * R + 3, 40)); Wp = W + 2 * R + 2
        CU = float(rng.choice([1.0, 2.0, 5.0, 20.0]))
        L = float(rng.uniform(5, 14)); mu = math.exp(-L)
        k0 = 2 * math.ceil(8 * CU * L); ell = (k0 + 2) * Wp
        if 2 * ell * mu > 1 / mu * 0.999:
            continue
        xs = np.arange(-ell, ell + 1)
        kind = rep % 4
        if kind == 0:
            rho = mu * rng.random(len(xs))
        elif kind == 1:
            rho = mu * np.exp(-np.abs(xs) * rng.uniform(0, 0.2))
        elif kind == 2:
            rho = mu * rng.random(len(xs)) ** 20
        else:
            rho = mu * np.minimum(1, np.exp(-(ell - np.abs(xs)) / (Wp * CU)))   # growing away from x*
        rho[ell] = mu
        def good(target, sgn):
            return target + sgn * int(rng.integers(0, W))
        bp = [good(k * Wp, 1) for k in range(1, k0 + 2)]
        bm = [good(-k * Wp, -1) for k in range(1, k0 + 2)]
        c = np.concatenate([[0], np.cumsum(rho)])
        S = [c[bp[k] + ell] - c[bm[k] + ell] for k in range(k0 + 1)]
        mp_ = [c[bp[k] + R + 1 + ell + 1] - c[bp[k] - R - 1 + ell] for k in range(k0 + 1)]
        mm_ = [c[bm[k] + R + 1 + ell + 1] - c[bm[k] - R - 1 + ell] for k in range(k0 + 1)]
        for k in range(1, k0):
            assert S[k + 1] >= S[k - 1] + mp_[k] + mm_[k] - 1e-12 * S[k + 1]
        ok = any(CU * (mp_[k] + mm_[k]) <= 0.5 * S[k] for k in range(1, k0))
        fails += (not ok)
        # weighted version of the audit
        q = 1 / (1 + 1 / (4 * CU))
        w = np.zeros(len(xs))
        w[bm[0] + ell:bp[0] + ell] = 1
        for k in range(1, k0 + 1):
            w[bp[k - 1] + ell:bp[k] + ell] = q ** k
            w[bm[k] + ell:bm[k - 1] + ell] = q ** k
        Sw = np.sum(w * rho)
        jumps = [1 - q] + [q ** k * (1 - q) for k in range(1, k0)] + [q ** k0]
        lhs = CU * sum(jumps[k] * (mp_[k] + mm_[k]) for k in range(k0))
        failw += (lhs > 0.25 * Sw * (1 + 1e-12)) or (q ** k0 > mu ** 2) or abs(sum(jumps) - 1) > 1e-9
        tot += 1
    print(f'(iv) pigeonhole (7.6): {tot} profiles, no k found in {fails} cases; weighted version violated in {failw} cases')


if __name__ == '__main__':
    test_i(); test_ii(); test_iii(); test_iv()

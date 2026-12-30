"""(E3) check of the second derivation of Lemma 8.1 on random finite configurations:
zeros of f, zeros of g in [-1,1] with #f(J) >= #g(J) - n for all compact J; D = N_f - N_g, D1 = running maximum, D2 = D1 - D.
(i) dD1 <= mu_f, 0 <= D2 <= n;  (ii) nu(R) = int D2 / n;  (iii) weak type bound for H(u) = p.v. int D2(x)/(u-x) dx."""
import numpy as np
rng = np.random.default_rng(0)


def random_config(P, n):
    """g: P sorted zeros; f: zeros obtained from g by a random interlacing with defect <= n, plus additional zeros"""
    while True:
        g = np.sort(rng.uniform(-1, 1, P))
        if rng.random() < 0.3:
            g = np.sort(np.concatenate([rng.normal(rng.uniform(-.8, .8), 10 ** rng.uniform(-6, -1), P // 2), g[:P - P // 2]]))
            g = np.clip(g, -1, 1)
        f = []
        for i in range(P - n):
            f.append(rng.uniform(g[i], g[i + n]))
        extra = rng.integers(0, 5)
        f = np.sort(np.concatenate([f, rng.uniform(-1, 1, extra)]))
        # check (8.1)
        pts = np.sort(np.concatenate([f, g]))
        Nf = lambda x: np.searchsorted(f, x, side='right'); Ng = lambda x: np.searchsorted(g, x, side='right')
        ok = True
        # compact J=[a,b], a,b in zeros of g
        for i in range(P):
            c = (np.searchsorted(f, g[i:], side='right') - np.searchsorted(f, g[i], side='left')) - np.arange(1, P - i + 1)
            if c.min() < -n: ok = False; break
        if ok: return f, g


for trial in range(12):
    n = int(rng.integers(1, 5)); P = int(rng.integers(n + 3, 400))
    f, g = random_config(P, n)
    x = np.unique(np.concatenate([[-1.0], f, g, [1.0]]))
    D = np.searchsorted(f, x, side='right') - np.searchsorted(g, x, side='right')
    D1 = np.maximum.accumulate(np.maximum(D, 0))
    D2 = D1 - D
    jump1 = np.diff(np.concatenate([[0], D1]))
    muf = np.searchsorted(f, x, side='right') - np.searchsorted(f, x, side='left')
    assert D2.min() >= 0 and D2.max() <= n and np.all(jump1 <= muf) and np.all(jump1 >= 0)
    # H(u) = sum_i D2_i * log|(u-x_i)/(u-x_{i+1})|
    u = rng.uniform(-1, 1, 400000)
    H = np.zeros_like(u)
    for i in range(len(x) - 1):
        if D2[i]: H += D2[i] * np.log(np.abs((u - x[i]) / (u - x[i + 1])))
    # identity F = F1/Theta : log|F| = sum log|u-zeta in Z| - int log|u-x| dD2
    lF = sum(np.log(np.abs(u - z)) for z in f) - sum(np.log(np.abs(u - z)) for z in g)
    Z = np.repeat(x, jump1)
    dD2 = np.diff(np.concatenate([[0], D2]))
    lF1 = sum(np.log(np.abs(u - z)) for z in Z) if len(Z) else 0 * u
    lTh = sum(d * np.log(np.abs(u - xx)) for d, xx in zip(dD2, x) if d)
    err = np.max(np.abs(lF - (lF1 - lTh)))
    err2 = np.max(np.abs(lTh - (D2[-1] * np.log(np.abs(u - 1.0)) + H)))
    out = []
    for K in (1.0, 2.0, 3.0, 5.0):
        frac = 2.0 * np.mean(H > n * np.log(1 + np.exp(K)))
        out.append('%.3g (bound %.3g)' % (frac, 8 * np.exp(-K)))
    print('n=%d P=%d #Z=%d errors %.1e %.1e  measure{H>n log(1+e^K)}: %s' % (n, P, len(Z), err, err2, ' '.join(out)))

"""Section 1: numerical test of the reduction (Theorem 1.2, addendum, Step 4) and of Section 8 (Prop. 8.1).

(q,h) is a random continuous pair that satisfies (2),(3),(4) of (RR) but of course not (1).  Then the identities
   fhat(n)-ghat(n)=0 (K does not divide n), = 2 qhat(n/K) (K | n)
   fhat(Kk)+ghat(Kk) = (8i/K) hhat(k)
must hold for every such pair, so disjointness of the spectra of q,h is exactly what makes f,g sign partners.
"""
import numpy as np
rng = np.random.default_rng(1)

def make_qh(M, seed, bmax=2.6, hneg=True, wild=True):
    """grid y_j=j/M on [0,1], 0 = midpoint of I.  Returns q,h,b, masks."""
    rng = np.random.default_rng(seed)
    y = np.arange(M + 1) / M
    q = np.zeros(M + 1); h = np.zeros(M + 1); b = np.full(M + 1, np.nan)
    v, u1 = 0.07, 0.94        # I = (u,v), u+1 = u1
    c0, c1, c2, c3 = 0.40, 0.47, 0.55, 0.60
    # b on [c0,c2]: from -pi/2 to 0 staying <=0, then from 0 to pi/2 staying >=0, with excursions
    m1 = (y >= c0) & (y <= c1); s = (y[m1] - c0) / (c1 - c0)
    b[m1] = np.maximum(-np.pi / 2, np.minimum(0, -np.pi / 2 * (1 - s) + 0.9 * np.sin(3 * np.pi * s) * np.sin(np.pi * s)))
    m2 = (y >= c1) & (y <= c2); s = (y[m2] - c1) / (c2 - c1)
    b[m2] = np.clip(np.pi / 2 * s + bmax * np.sin(np.pi * s) ** 2 * np.sin(2 * np.pi * s) ** 2 * 1.4, 0, np.pi)
    q[m1] = np.cos(b[m1]); h[m1] = 0
    q[m2] = np.cos(b[m2]); h[m2] = 0.5 * np.sin(b[m2])
    m3 = (y >= c2) & (y <= c3); q[m3] = 0; h[m3] = 0.5
    # outside C and I: excursions along the axes; after c3 first h goes from 1/2 to 0
    def bump(a, bb, amp):
        m = (y >= a) & (y <= bb); s = (y[m] - a) / (bb - a)
        return m, amp * np.sin(np.pi * s) ** 2 * (1 + 0.3 * np.sin(7 * np.pi * s))/1.3
    m, _ = bump(c3, 0.63, 1); s = (y[m] - c3) / (0.63 - c3); h[m] = 0.5 * np.cos(np.pi * s / 2) ** 2; q[m] = 0
    if wild:
        pts = [(0.08, 0.13), (0.13, 0.19), (0.19, 0.22), (0.22, 0.30), (0.31, 0.40), (0.64, 0.70), (0.70, 0.76), (0.77, 0.85), (0.86, 0.93)]
        for (a, bb) in pts:
            typ = rng.integers(0, 2); amp = rng.uniform(-1, 1)
            if typ == 0: amp *= 0.995
            m, val = bump(a, bb, amp)
            if typ == 0: q[m] += val
            else: h[m] += (val if hneg else abs(val))
    q[np.abs(q) < 1e-14] = 0; h[np.abs(h) < 1e-14] = 0
    return y, q, h, b, dict(v=v, u1=u1, c0=c0, c1=c1, c2=c2, c3=c3)

def sheets_thm12(y, q, h, b, par, K):
    M = len(y) - 1
    p = np.zeros((K, M + 1), complex)
    hp = np.maximum(h, 0); hm = np.maximum(-h, 0)
    fp = np.arccos(np.clip(1 - 2 * hp, -1, 1)); fm = np.arccos(np.clip(1 - 2 * hm, -1, 1)); r = np.sqrt(1 - q ** 2)
    p[0] = 1j * r * np.exp(1j * fm); p[1] = 1j * r * np.exp(-1j * fm)
    p[2] = -1j * r * np.exp(1j * fp); p[3] = -1j * r * np.exp(-1j * fp)
    m = (y >= par['c0']) & (y <= par['c2']); s = np.abs(np.sin(b[m]))
    p[0, m] = 1j * s; p[1, m] = 1j * s; p[2, m] = 1j * np.sin(b[m]); p[3, m] = -1j * s
    m = (y > par['c2']) & (y <= par['c3']); psi = np.pi / 2 * (par['c3'] - y[m]) / (par['c3'] - par['c2'])
    p[0, m] = 1j; p[1, m] = 1j; p[2, m] = np.exp(1j * psi); p[3, m] = -np.exp(1j * psi)
    eps = np.array([1] * (K // 2 - 2) + [-1] * (K // 2 - 2))
    for l in range(4, K): p[l] = eps[l - 4] * 1j * np.sqrt(1 - q ** 2)
    m = y <= par['v']; p[:4, m] = np.array([1j, 1j, -1j, -1j])[:, None]
    # on [u+1,1]: finitely many interchanges
    start = p[:, 0].copy(); target = np.roll(start, -1)     # p_l(1)=p_{l+1}(0)
    cur = start.copy(); swaps = []
    while not np.allclose(cur, target):
        i = next(l for l in range(K) if abs(cur[l] - target[l]) > 1 and abs(cur[l] - 1j) < 1e-9)
        j = next(l for l in range(K) if abs(cur[l] - target[l]) > 1 and abs(cur[l] + 1j) < 1e-9)
        swaps.append((i, j)); cur[i], cur[j] = cur[j], cur[i]
    m = np.where(y >= par['u1'])[0]; s = (y[m] - par['u1']) / (1 - par['u1']) * len(swaps)
    cur = np.tile(start[:, None], (1, len(m)))
    for a, (i, j) in enumerate(swaps):
        psi = np.pi * np.clip(s - a, 0, 1)
        cur[i] = cur[i] * np.exp(1j * psi); cur[j] = cur[j] * np.exp(1j * psi)
    p[:, m] = cur
    return p, len(swaps)

def wind(f):
    d = np.angle(np.roll(f, -1) / f); return d.sum() / (2 * np.pi), np.abs(d).max()

def test12(M=40000, K=4, seed=0):
    y, q, h, b, par = make_qh(M, seed)
    out = (y < par['c0']) | (y > par['c3'])
    assert np.all(q[out] * h[out] == 0) and np.all(np.abs(q[out]) < 1) and np.all(np.abs(h) <= 1)
    p, ns = sheets_thm12(y, q, h, b, par, K)
    e1 = np.abs(p.sum(0) - 4j * h).max(); e2 = max(np.abs(np.abs(p + q) - 1).max(), np.abs(np.abs(p - q) - 1).max())
    jump = np.abs(np.diff(p, axis=1)).max(); close = np.abs(p[:, -1] - np.roll(p[:, 0], -1)).max()
    f = np.concatenate([p[l, :-1] + q[:-1] for l in range(K)]); g = np.concatenate([p[l, :-1] - q[:-1] for l in range(K)])
    F = np.fft.fft(f) / len(f); G = np.fft.fft(g) / len(g); qh = np.fft.fft(q[:-1]) / M; hh = np.fft.fft(h[:-1]) / M
    n = np.arange(len(f)); D = F - G; S = F + G
    e3 = np.abs(D[n % K != 0]).max(); e4 = np.abs(D[::K] - 2 * qh).max(); e5 = np.abs(S[::K] - 8j / K * hh).max()
    wf, df = wind(f); wg, dg = wind(g)
    return dict(K=K, seed=seed, sum=e1, unit=e2, jump=jump, close=close, offK=e3, diff=e4, summ=e5, wf=round(wf, 6), wg=round(wg, 6),
                maxstep=max(df, dg), swaps=ns)

def sheets_prop81(y, q, h, b, par):
    k = 2 * h; M = len(y) - 1
    ga = np.array([1, 0, -1, 0.]); si = np.array([0, 1, 0, -1.]); de = np.array([1, -1, 1, -1.])
    U = np.zeros((4, M + 1)); V = np.zeros((4, M + 1))
    for l in range(4):
        A = q == 0; U[l, A] = k[A]; V[l, A] = np.sqrt(np.maximum(0, 1 - k[A] ** 2)) * de[l]
        A = (k == 0) & (q > 0); U[l, A] = 2 * np.sqrt(q[A] * (1 - q[A])) * si[l]; V[l, A] = q[A] + (1 - q[A]) * de[l]
        A = (k == 0) & (q < 0); a = np.abs(q[A]); U[l, A] = 2 * np.sqrt(a * (1 - a)) * ga[l]; V[l, A] = q[A] + (1 - a) * de[l]
        A = (y >= par['c1']) & (y <= par['c2']); U[l, A] = np.sin(b[A]); V[l, A] = np.cos(b[A])
        A = (y > par['c2']) & (y <= par['c3']); U[l, A] = 1; V[l, A] = 0
        A = y <= par['v']; U[l, A] = 0; V[l, A] = de[l]
        A = y >= par['u1']; psi = np.pi * (y[A] - par['u1']) / (1 - par['u1']); U[l, A] = np.sin(psi) * (ga[l] + si[l]); V[l, A] = np.cos(psi) * de[l]
    return U, V

def test81(M=40000, seed=0):
    y, q, h, b, par = make_qh(M, seed)
    out = (y < par['c0']) | (y > par['c3']); h = np.where(out, h / 2, h)      # |h|<=1/2 outside C
    s = (y >= par['c3']) & (y <= 0.63); h[s] = 0.5 * np.cos(np.pi * (y[s] - par['c3']) / (0.63 - par['c3']) / 2) ** 2; h[np.abs(h) < 1e-14] = 0
    U, V = sheets_prop81(y, q, h, b, par); k = 2 * h
    e1 = np.abs(U ** 2 + V ** 2 - 1).max(); jump = max(np.abs(np.diff(U, axis=1)).max(), np.abs(np.diff(V, axis=1)).max())
    close = max(np.abs(U[:, -1] - np.roll(U[:, 0], -1)).max(), np.abs(V[:, -1] - np.roll(V[:, 0], -1)).max())
    u = np.concatenate([U[l, :-1] for l in range(4)]); v = np.concatenate([V[l, :-1] for l in range(4)])
    uh = np.fft.fft(u) / len(u); vh = np.fft.fft(v) / len(v); n = np.arange(len(u))
    e2 = np.abs(uh[n % 4 == 2]).max(); e3 = np.abs(vh[n % 2 == 1]).max()
    e4 = np.abs(uh[::4] - np.fft.fft(k[:-1]) / M).max(); e5 = np.abs(vh[::4] - np.fft.fft(q[:-1]) / M).max()
    w, st = wind(u + 1j * v)
    return dict(seed=seed, unit=e1, jump=jump, close=close, u2mod4=e2, vodd=e3, u4=e4, v4=e5, wind=round(w, 6), maxstep=st)

if __name__ == '__main__':
    for K in (4, 6, 8, 12, 20):
        for seed in range(3): print(test12(K=K, seed=seed))
    # continuity: the jump must go to 0 with the grid (Hoelder 1/2 where h leaves 0)
    for M in (10000, 40000, 160000, 640000): r = test12(M=M, K=4, seed=1); print('M', M, 'jump', r['jump'], 'wf-wg', r['wf'] - r['wg'])
    print('Section 8')
    for seed in range(6): print(test81(seed=seed))
    for M in (10000, 40000, 160000, 640000): r = test81(M=M, seed=1); print('M', M, 'jump', r['jump'], 'wind', r['wind'])

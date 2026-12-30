"""Own test of Theorem 1 and of the Addendum (audit A).
Random q, h with (2)-(4) of (RR), NOT with (1).  Checks:
  * continuity and |f|=|g|=1,
  * f(x)-g(x)=2q(Kx), sum_j (f+g)(x+j/K) = 8 i h(Kx)  -> DFT identities,
  * winding numbers wind f - wind g = 1.
"""
import numpy as np
rng = np.random.default_rng(12345)
pi = np.pi

def smoothstep(s):
    s = np.clip(s, 0, 1)
    return s*s*(3-2*s)

def random_path(s, v0, v1, lo, hi, rng, nmid=5):
    """continuous piecewise path with values v0 at s=0, v1 at s=1, within [lo,hi]"""
    knots = np.linspace(0, 1, nmid+2)
    vals = np.concatenate([[v0], rng.uniform(lo, hi, nmid), [v1]])
    return np.interp(s, knots, vals)

def make_qh(M, rng):
    """grid y=j/M on [0,1], y0=0 is the midpoint of I; returns q,h,(c0..c3), b"""
    y = np.arange(M+1)/M
    v = rng.uniform(0.03, 0.10)           # I = (-v, v)
    c = np.sort(rng.uniform(v+0.05, 1-v-0.05, 4))
    while np.min(np.diff(c)) < 0.05:
        c = np.sort(rng.uniform(v+0.05, 1-v-0.05, 4))
    c = np.round(c*M)/M
    q = np.zeros(M+1); h = np.zeros(M+1); b = np.full(M+1, np.nan)
    m01 = (y >= c[0]) & (y <= c[1])
    m12 = (y >= c[1]) & (y <= c[2])
    m23 = (y >= c[2]) & (y <= c[3])
    b[m01] = random_path((y[m01]-c[0])/(c[1]-c[0]), -pi/2, 0, -pi/2, 0, rng)
    b[m12] = random_path((y[m12]-c[1])/(c[2]-c[1]), 0, pi/2, 0, pi, rng)   # may exceed pi/2
    q[m01] = np.cos(b[m01]); h[m01] = 0
    q[m12] = np.cos(b[m12]); h[m12] = 0.5*np.sin(b[m12])
    q[m23] = 0; h[m23] = 0.5
    # off C: left piece [v,c0], right piece [c3,1-v]
    def fill(a, bb, hstart, hend):
        # random bumps, alternately in q or in h; h must go from hstart to 0 first / 0 to hend
        idx = (y >= a) & (y <= bb)
        yy = (y[idx]-a)/(bb-a)
        qq = np.zeros(yy.size); hh = np.zeros(yy.size)
        # monotone transitions
        hh += hstart*(1-smoothstep(yy/0.15)) + hend*smoothstep((yy-0.85)/0.15)
        nb = 6
        edges = np.linspace(0.16, 0.84, nb+1)
        for i in range(nb):
            t = (yy-edges[i])/(edges[i+1]-edges[i])
            bump = np.where((t > 0) & (t < 1), np.sin(pi*np.clip(t, 0, 1))**rng.integers(1, 4), 0)
            amp = rng.uniform(-0.999, 0.999)
            if rng.random() < 0.5: qq += amp*bump
            else: hh += np.sign(amp)*min(1, abs(amp)*1.2)*bump
        q[idx] = np.where(m01[idx] | m12[idx] | m23[idx], q[idx], qq)
        h[idx] = np.where(m01[idx] | m12[idx] | m23[idx], h[idx], hh)
    fill(v, c[0], 0, 0)
    fill(c[3], 1-v, 0.5, 0)
    return y, v, c, b, q, h, (m01, m12, m23)

def P(a, h):
    hp = np.maximum(h, 0); hm = np.maximum(-h, 0)
    fp = np.arccos(np.clip(1-2*hp, -1, 1)); fm = np.arccos(np.clip(1-2*hm, -1, 1))
    r = np.sqrt(np.maximum(1-a*a, 0))
    return np.array([1j*r*np.exp(1j*fm), 1j*r*np.exp(-1j*fm), -1j*r*np.exp(1j*fp), -1j*r*np.exp(-1j*fp)])

def sheets(y, v, c, b, q, h, masks, K, rng):
    m01, m12, m23 = masks
    M = y.size-1
    p = np.zeros((K, M+1), complex)
    # outside C and I
    p[:4] = P(q, h)
    mC = m01 | m12
    s = np.abs(np.sin(b[mC]))
    p[0, mC] = 1j*s; p[1, mC] = 1j*s; p[2, mC] = 1j*np.sin(b[mC]); p[3, mC] = -1j*s
    only23 = m23 & ~m12
    psi = pi/2*(1-(y[only23]-c[2])/(c[3]-c[2]))
    p[0, only23] = 1j; p[1, only23] = 1j; p[2, only23] = np.exp(1j*psi); p[3, only23] = -np.exp(1j*psi)
    eps = np.array([1]*(K//2-2)+[-1]*(K//2-2)); rng.shuffle(eps)
    for l in range(4, K):
        p[l] = eps[l-4]*1j*np.sqrt(1-q*q)
    # on I
    start = np.array([1, 1, -1, -1]+list(eps))
    left = y <= v
    p[:, left] = 1j*start[:, None]
    right = y >= 1-v
    target = np.roll(start, -1)          # p_l(1)=p_{l+1}(0)
    psi = pi*np.clip((y[right]-(1-v))/v, 0, 1)
    up = [l for l in range(K) if start[l] == 1 and target[l] == -1]
    dn = [l for l in range(K) if start[l] == -1 and target[l] == 1]
    assert len(up) == len(dn)
    p[:, right] = 1j*start[:, None]
    for a_, b_ in zip(up, dn):
        p[a_, right] = 1j*np.exp(1j*psi); p[b_, right] = -1j*np.exp(1j*psi)
    return p

def wind(z):
    d = np.angle(np.roll(z, -1)/z)
    return d.sum()/(2*pi), np.abs(d).max()

def test(M, K, rng):
    y, v, c, b, q, h, masks = make_qh(M, rng)
    assert np.max(np.abs((q*h)[~(masks[0] | masks[1] | masks[2])])) == 0
    p = sheets(y, v, c, b, q, h, masks, K, rng)
    e1 = np.max(np.abs(p.sum(0)-4j*h))
    e2 = max(np.max(np.abs(np.abs(p+q)-1)), np.max(np.abs(np.abs(p-q)-1)))
    e3 = np.max(np.abs(p[:, -1]-np.roll(p[:, 0], -1)))
    f = np.concatenate([(p[l]+q)[:-1] for l in range(K)])
    g = np.concatenate([(p[l]-q)[:-1] for l in range(K)])
    N = K*M
    fh = np.fft.fft(f)/N; gh = np.fft.fft(g)/N
    qh = np.fft.fft(q[:-1])/M; hh = np.fft.fft(h[:-1])/M
    n = np.arange(N)
    e4 = np.max(np.abs((fh-gh)[n % K != 0]))
    e5 = np.max(np.abs((fh-gh)[::K]-2*qh))
    e6 = np.max(np.abs((fh+gh)[::K]-(8j/K)*hh))
    wf, sf = wind(f); wg, sg = wind(g)
    return e1, e2, e3, e4, e5, e6, wf, wg, sf, sg

worst = np.zeros(6)
ws = set()
for trial in range(200):
    K = [4, 6, 8, 10, 16, 30][trial % 6]
    r = test(20000, K, rng)
    worst = np.maximum(worst, r[:6])
    ws.add((K, round(r[6], 6), round(r[7], 6)))
    assert abs(r[6]-r[7]-1) < 1e-9, r
    assert r[8] < 0.5 and r[9] < 0.5, r   # steps small => winding number reliable
print("max errors: sum(1.2) %.1e, moduli %.1e, gluing(1.3) %.1e, f^=g^ off KZ %.1e, f-g=2q %.1e, f+g=(8i/K)h %.1e" % tuple(worst))
print("winding numbers (K, wind f, wind g):", sorted(ws))

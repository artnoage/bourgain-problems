"""Theorem 1, addendum and Proposition 8.1: identities and winding numbers for toy (q,h)
that satisfy (2)-(4) of Definition 1.1 (not the disjoint spectra), on a fine grid."""
import numpy as np
rng = np.random.default_rng(5)
n = 1 << 15
y = np.arange(n + 1) / n                       # [0,1], 0 = midpoint of I
# geometry: I = (-0.05,0.05); C=[c0,c3]
v_, u1 = 0.05, 0.95
c0, c1, c2, c3 = 0.40, 0.45, 0.52, 0.56

def smooth(s):
    s = np.clip(s, 0, 1); return s * s * (3 - 2 * s)

b = np.zeros_like(y)
m = (y >= c0) & (y <= c1); b[m] = -np.pi / 2 * (1 - smooth((y[m] - c0) / (c1 - c0)))
m = (y >= c1) & (y <= c2)
s = (y[m] - c1) / (c2 - c1)
b[m] = np.pi / 2 * smooth(s) + 1.35 * np.sin(np.pi * s) ** 2 * s     # goes above pi/2
assert b[m].max() < np.pi and b[m].min() >= 0
q = np.zeros_like(y); h = np.zeros_like(y)
m1 = (y >= c0) & (y <= c1); q[m1] = np.cos(b[m1])
m2 = (y >= c1) & (y <= c2); q[m2] = np.cos(b[m2]); h[m2] = .5 * np.sin(b[m2])
m3 = (y >= c2) & (y <= c3); h[m3] = .5
# outside C and I: bumps on the cross (h may reach +-1/2, q up to .9)
def bump(a, bb, amp, arr):
    mm = (y >= a) & (y <= bb); arr[mm] += amp * np.sin(np.pi * (y[mm] - a) / (bb - a)) ** 2
bump(.06, .10, .9, q); bump(.11, .16, -.9, q); bump(.17, .22, .5, h); bump(.23, .30, -.5, h); bump(.31, .39, .3, q)
mm = (y >= c3) & (y <= .62); h[mm] = .5 * (1 - smooth((y[mm] - c3) / (.62 - c3)))
bump(.63, .70, -.6, q); bump(.71, .80, .45, h); bump(.81, .94, .7, q)
outC = (y < c0) | (y > c3)
assert np.abs(q * h)[outC].max() == 0 and np.abs(q[outC]).max() < 1

def four(q, h):
    hp = np.maximum(h, 0); hm = np.maximum(-h, 0)
    fp = np.arccos(1 - 2 * hp); fm = np.arccos(1 - 2 * hm); r = np.sqrt(1 - q ** 2)
    return np.array([1j * r * np.exp(1j * fm), 1j * r * np.exp(-1j * fm), -1j * r * np.exp(1j * fp), -1j * r * np.exp(-1j * fp)])

def sheets(K):
    p = np.zeros((K, n + 1), complex)
    p[:4] = four(q, h)
    m = (y >= c0) & (y <= c2); s = np.abs(np.sin(b[m]))
    p[0, m] = 1j * s; p[1, m] = 1j * s; p[2, m] = 1j * np.sin(b[m]); p[3, m] = -1j * s
    m = (y >= c2) & (y <= c3); psi = np.pi / 2 * (1 - (y[m] - c2) / (c3 - c2))
    p[0, m] = 1j; p[1, m] = 1j; p[2, m] = np.exp(1j * psi); p[3, m] = -np.exp(1j * psi)
    eps = [1] * (K // 2 - 2) + [-1] * (K // 2 - 2)
    for l in range(4, K):
        p[l] = eps[l - 4] * 1j * np.sqrt(1 - q ** 2)
    # on the right half of I permute the values so that p_l(1)=p_{l+1}(0)
    start = np.array([1, 1, -1, -1] + eps)                # p = i*start at y=0 and at y=u1
    target = np.roll(start, -1)
    cur = start.copy(); swaps = []
    while (cur != target).any():
        i = np.where((cur == 1) & (target == -1))[0][0]; j = np.where((cur == -1) & (target == 1))[0][0]
        swaps.append((i, j)); cur[i], cur[j] = -1, 1
    p[:, y <= v_] = 1j * start[:, None]
    seg = np.linspace(u1, 1, len(swaps) + 1); cur = start.astype(complex)
    for k, (i, j) in enumerate(swaps):
        m = (y >= seg[k]) & (y <= seg[k + 1]); psi = np.pi * (y[m] - seg[k]) / (seg[k + 1] - seg[k])
        p[:, m] = 1j * cur[:, None]
        p[i, m] = 1j * cur[i] * np.exp(1j * psi); p[j, m] = 1j * cur[j] * np.exp(1j * psi)
        cur[i] *= -1; cur[j] *= -1
    p[:, -1] = 1j * target
    return p

def wind(z):
    return np.angle(np.roll(z, -1) / z).sum() / (2 * np.pi)

for K in (4, 6, 8, 12, 20):
    p = sheets(K)
    F = p + q; G = p - q
    e1 = max(np.abs(np.abs(F) - 1).max(), np.abs(np.abs(G) - 1).max()); e2 = np.abs(p.sum(0) - 4j * h).max()
    e3 = np.abs(p[:, -1] - np.roll(p[:, 0], -1)).max()
    f = F[:, :-1].reshape(-1); g = G[:, :-1].reshape(-1)
    jump = max(np.abs(np.diff(np.append(f, f[0]))).max(), np.abs(np.diff(np.append(g, g[0]))).max())
    fh = np.fft.fft(f) / f.size; gh = np.fft.fft(g) / g.size
    qh = np.fft.fft(q[:-1]) / n; hh = np.fft.fft(h[:-1]) / n
    idx = np.arange(f.size)
    off = np.abs((fh - gh)[idx % K != 0]).max()
    e4 = np.abs((fh - gh)[::K] - 2 * qh).max(); e5 = np.abs((fh + gh)[::K] - 8j / K * hh).max()
    print(f"K={K:2d} |f|,|g|-1: {e1:.1e}  sum: {e2:.1e}  closing: {e3:.1e}  max step: {jump:.1e}  f^-g^ off KZ: {off:.1e}  at KZ: {e4:.1e} {e5:.1e}  wind f, g = {wind(f):.6f} {wind(g):.6f}")

# Proposition 8.1
k = 2 * h
gam = np.array([1, 0, -1, 0.]); sig = np.array([0, 1, 0, -1.]); dl = np.array([1, -1, 1, -1.])
U = np.zeros((4, n + 1)); V = np.zeros((4, n + 1))
for l in range(4):
    z = q == 0; U[l, z] = k[z]; V[l, z] = np.sqrt(np.maximum(0, 1 - k[z] ** 2)) * dl[l]
    z = (k == 0) & (q > 0); U[l, z] = 2 * np.sqrt(np.maximum(0, q[z] * (1 - q[z]))) * sig[l]; V[l, z] = q[z] + (1 - q[z]) * dl[l]
    z = (k == 0) & (q < 0); U[l, z] = 2 * np.sqrt(-q[z] * (1 + q[z])) * gam[l]; V[l, z] = q[z] + (1 + q[z]) * dl[l]
    z = (y >= c1) & (y <= c2); U[l, z] = k[z]; V[l, z] = q[z]
    z = (y >= c2) & (y <= c3); U[l, z] = 1; V[l, z] = 0
    z = y <= v_; U[l, z] = 0; V[l, z] = dl[l]
    z = y >= u1; psi = np.pi * (y[z] - u1) / (1 - u1); U[l, z] = np.sin(psi) * (gam[l] + sig[l]); V[l, z] = np.cos(psi) * dl[l]
e1 = np.abs(U ** 2 + V ** 2 - 1).max()
clos = max(np.abs(U[:, -1] - np.roll(U[:, 0], -1)).max(), np.abs(V[:, -1] - np.roll(V[:, 0], -1)).max())
u = U[:, :-1].reshape(-1); v = V[:, :-1].reshape(-1)
uh = np.fft.fft(u) / u.size; vh = np.fft.fft(v) / v.size; idx = np.arange(u.size)
kh = np.fft.fft(k[:-1]) / n; qh = np.fft.fft(q[:-1]) / n
print("Prop 8.1: |f|-1 %.1e closing %.1e  u^(2 mod 4) %.1e  v^(odd) %.1e  u^(4j)-k^ %.1e  v^(4j)-q^ %.1e  wind %.6f  max step %.1e" % (
    e1, clos, np.abs(uh[idx % 4 == 2]).max(), np.abs(vh[idx % 2 == 1]).max(), np.abs(uh[::4] - kh).max(), np.abs(vh[::4] - qh).max(), wind(u + 1j * v),
    np.abs(np.diff(np.append(u + 1j * v, u[0] + 1j * v[0]))).max()))

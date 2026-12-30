"""Section 6, Step 2 on a reflection-symmetric orbit y0=-m omega: x_k = x_{2m+1-k}; two sites resonate at the SAME root.
Exact crossing of two branches: the zeros zeta_1(y0), zeta_2(y0) are exponentially close, single branches are not holomorphic,
the symmetric function R must be."""
import mpmath as mp, random
mp.mp.dps = 80
random.seed(11)
om = (mp.sqrt(5) - 1) / 2
lam = mp.mpf(60)
m = 5
k1, k2 = 3, 2 * m + 1 - 3
b = 2 * m + 2
v = lambda x: mp.cos(2 * mp.pi * x)
xk = lambda x, y, k: x + k * y + mp.mpf(k * (k - 1)) / 2 * om
y0 = -m * om
best = None
for i in range(1, 400):           # energy for which only the two symmetric sites resonate
    e = mp.mpf(i) / 200 - 1
    r = mp.acos(e) / (2 * mp.pi)
    x0 = r - (xk(0, y0, k1))
    o = min(abs(v(xk(x0, y0, k)) - e) for k in range(b) if k not in (k1, k2))
    sl = abs(mp.sin(2 * mp.pi * r))
    if best is None or min(o, sl) > best[0]:
        best = (min(o, sl), e, r, x0)
_, e, r, x0 = best
def det_block(x, y, a, c):
    p0, p1 = mp.mpf(1), lam * (v(xk(x, y, a)) - e)
    for k in range(a + 1, c + 1):
        p0, p1 = p1, lam * (v(xk(x, y, k)) - e) * p1 - p0
    return p1 if c >= a else mp.mpf(1)
phi = lambda x, y: det_block(x, y, 0, b - 1) / (det_block(x, y, 0, k1 - 1) * det_block(x, y, k1 + 1, k2 - 1) * det_block(x, y, k2 + 1, b - 1))
rx, ry = mp.mpf('0.004'), mp.mpf('0.00005')
def zeros(y):
    M = 384
    s = [mp.mpc(0)] * 4
    h = mp.mpf(10) ** (-30)
    for j in range(M):
        w = rx * mp.expjpi(mp.mpf(2 * j) / M)
        f = phi(x0 + w, y)
        df = (phi(x0 + w + h, y) - phi(x0 + w - h, y)) / (2 * h)
        for p in range(4):
            s[p] += w ** p * df / f * w / M
    n = int(mp.nint(s[0].real))
    assert abs(s[0] - n) < 1e-10
    el = [mp.mpc(1)]
    for q in range(1, n + 1):
        el.append(sum((-1) ** (i - 1) * el[q - i] * s[i] for i in range(1, q + 1)) / q)
    return n, mp.polyroots([(-1) ** i * el[i] for i in range(n + 1)], maxsteps=500, extraprec=400, error=False), s
co = {(i, j): mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1)) for i in range(4) for j in range(4) if i + j <= 3}
Q = lambda Y, X: sum(c * Y ** i * X ** j for (i, j), c in co.items())
def R(y):
    n, z, s = zeros(y)
    p = mp.mpc(1)
    for w in z:
        p *= Q(y - y0, w)
    return n, p, z
n0, R0, z0 = R(y0)
print("energy e =", mp.nstr(e, 5), " other sites |v-e| >=", mp.nstr(best[0], 4))
print("n =", n0, "; |zeta_1-zeta_2| at the symmetric point y0:", mp.nstr(abs(z0[0] - z0[1]), 5), " (lambda^{-(k2-k1)} =", mp.nstr(lam ** (-(k2 - k1)), 5), ")")
pts = [R(y0 + ry * mp.expjpi(mp.mpf(2 * j) / 16)) for j in range(16)]
print("n on |y-y0|=r_y:", sorted({t[0] for t in pts}), "; mean value defect of R:", mp.nstr(abs(sum(t[1] for t in pts) / 16 - R0), 4), " |R(y0)| =", mp.nstr(abs(R0), 4))

# Numerical norms of the one-dimensional operators T_z of Section 5 and comparison with (E2), (E3).
import numpy as np, math, sys
rng = np.random.default_rng(0)

def norm_op(x, wx, y, wy, T, it=60):
    # operator c -> int e^{iT log|x-y|} c(y) |dy|, L2(|dy|)->L2(|dx|)
    K = np.exp(1j * T * np.log(np.abs(x[:, None] - y[None, :]))).astype(np.complex64)
    K *= np.sqrt(wx)[:, None].astype(np.float32); K *= np.sqrt(wy)[None, :].astype(np.float32)
    v = rng.normal(size=len(y)) + 1j * rng.normal(size=len(y)); v = v.astype(np.complex64); v /= np.linalg.norm(v)
    KH = K.conj().T
    s = 0
    for _ in range(it):
        u = K @ v; v = KH @ u; s = np.linalg.norm(v); v /= s
    return math.sqrt(s)

def arc(center, rad, a0, a1, h, fac=6):
    L = rad * abs(a1 - a0); n = max(16, int(fac * L / h)); t = a0 + (np.arange(n) + .5) / n * (a1 - a0)
    return center + rad * np.exp(1j * t), np.full(n, L / n)

print('--- (E2): small circle C1 radius rho (x), C2 large circle (y); ratio ||T||^2/(h rho b\')^{1/2}')
for h in [1/200, 1/400, 1/800]:
    T = 2 / h
    for rho in [0.2, 0.1, 0.05]:
        best = 0
        for ang in np.linspace(0, np.pi, 13):
            # C2: circle of radius 1 whose nearest point is at distance ~1.2 from C1's centre, direction rotated by ang
            for bp in [0.5, 1.0]:
                x, wx = arc(0, rho, ang - .5, ang + .5, h)            # arc of length ~rho around angle ang
                # C2 = straight segment through 1.0 with direction i  (radius infinite)
                nb = int(6 * bp / h); r = (np.arange(nb) + .5) / nb * bp - bp / 2
                y = 1.0 + 1j * r; wy = np.full(nb, bp / nb)
                s = norm_op(x, wx, y, wy, T, 30)
                best = max(best, s * s / math.sqrt(h * rho * bp))
        print('h=1/%d rho=%.3f max ratio %.3f' % (round(1 / h), rho, best)); sys.stdout.flush()

print('--- (E3): two circles crossing at right angles, full arcs with |x-y|>=0.5')
def two_orth(h, z):
    # C1 = unit circle; C2 = circle orthogonal to it through e^{+-i phi}: centre 1/cos(phi), radius tan(phi)
    phi = np.pi / 3; c = 1 / np.cos(phi); R = np.tan(phi)
    # x near e^{i phi}, y near e^{-i phi}
    x, wx = arc(0, 1 + z, phi - .7, phi + .7, h)
    a = np.angle(np.exp(-1j * phi) - c)
    y, wy = arc(c, R, a - .45, a + .45, h)
    d = np.abs(x[:, None] - y[None, :]).min()
    return norm_op(x, wx, y, wy, 2 / h, 60), d
for h in [1/100, 1/200, 1/400, 1/800, 1/1600]:
    for zf in [0, 1.0]:
        s, d = two_orth(h, zf * math.sqrt(h))
        print('h=1/%d z=%.4f ||T||^2=%.5f  /h^{1/2}=%.4f  /(h^{1/2}log(2/h))=%.4f mind=%.2f' % (round(1 / h), zf * math.sqrt(h), s * s, s * s / h ** .5, s * s / h ** .5 / math.log(2 / h), d)); sys.stdout.flush()

print('--- same circle (theta != 0): ||T||^2/h')
for h in [1/100, 1/200, 1/400, 1/800]:
    x, wx = arc(0, 1, 0, 1.5, h); y, wy = arc(0, 1, 2.2, 4.2, h)
    s = norm_op(x, wx, y, wy, 2 / h, 40); print('h=1/%d %.4f' % (round(1 / h), s * s / h))

"""Toy model of Section 6, Steps 2-5: phi = Schur determinant of a block with a double resonance.
Checks: n(y) constant, power sums and R holomorphic, Jensen bound (6.3), E in spec at zeta_i(y), change of variables in Step 6."""
import mpmath as mp, random
mp.mp.dps = 60
random.seed(5)
om = (mp.sqrt(5) - 1) / 2
lam = mp.mpf(60)
b = 12
k1, k2 = 3, 8
e = mp.mpf('0.3')
r = mp.acos(e) / (2 * mp.pi)
v = lambda x: mp.cos(2 * mp.pi * x)
xk = lambda x, y, k: x + k * y + mp.mpf(k * (k - 1)) / 2 * om
# double resonance x_{k1}=r, x_{k2}=-r (mod 1)
y0 = (-r - r + 1 - (mp.mpf(k2 * (k2 - 1) - k1 * (k1 - 1)) / 2) * om) / (k2 - k1)
x0 = r - k1 * y0 - mp.mpf(k1 * (k1 - 1)) / 2 * om


def det_block(x, y, a, c):
    """det(H_[a,c](x,y)-lam e) by the three term recurrence"""
    p0, p1 = mp.mpf(1), lam * (v(xk(x, y, a)) - e)
    for k in range(a + 1, c + 1):
        p0, p1 = p1, lam * (v(xk(x, y, k)) - e) * p1 - p0
    return p1 if c >= a else mp.mpf(1)


# V = {k1,k2}, complement = three intervals; phi = det(H_Lambda-E)/det(H_{Lambda\V}-E)
def phi(x, y):
    return det_block(x, y, 0, b - 1) / (det_block(x, y, 0, k1 - 1) * det_block(x, y, k1 + 1, k2 - 1) * det_block(x, y, k2 + 1, b - 1))


others = min(abs(v(xk(x0, y0, k)) - e) for k in range(b) if k not in (k1, k2))
print("min |v(x_k)-e| at the other sites:", mp.nstr(others, 5))
rx = mp.mpf('0.004')
ry = mp.mpf('0.00005')


def zeros(y):
    """the zeros of phi(.,y) in |x-x0|<rx via the argument principle and Newton identities"""
    m = 256
    s = [mp.mpc(0)] * 4
    h = mp.mpf(10) ** (-25)
    for j in range(m):
        w = rx * mp.expjpi(mp.mpf(2 * j) / m)
        f = phi(x0 + w, y)
        df = (phi(x0 + w + h, y) - phi(x0 + w - h, y)) / (2 * h)
        for p in range(4):
            s[p] += w ** p * df / f * w / m
    n = int(mp.nint(s[0].real))
    assert abs(s[0] - n) < 1e-8, s[0]
    # Newton: e1=p1, e2=(e1 p1-p2)/2, ...
    el = [mp.mpc(1)]
    for q in range(1, n + 1):
        el.append(sum((-1) ** (i - 1) * el[q - i] * s[i] for i in range(1, q + 1)) / q)
    co = [(-1) ** i * el[i] for i in range(n + 1)]
    return n, (mp.polyroots(co, maxsteps=200, extraprec=200) if n else []), s


# polynomial Q of degree 2 in (Y,X)=(y-y0,x-x0), max coefficient 1
co = {(i, j): mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1)) for i in range(3) for j in range(3) if i + j <= 2}
mx = max(abs(c) for c in co.values())
co = {k: c / mx for k, c in co.items()}
Q = lambda Y, X: sum(c * Y ** i * X ** j for (i, j), c in co.items())


def R(y):
    n, z, s = zeros(y)
    p = mp.mpc(1)
    for w in z:
        p *= Q(y - y0, w)
    return n, p, s


n0, R0, s0 = R(y0)
print("n =", n0, " zeros at y0:", [mp.nstr(z, 8) for z in zeros(y0)[1]])
m = 12
res = [R(y0 + ry * mp.expjpi(mp.mpf(2 * j) / m)) for j in range(m)]
print("n on the circle |y-y0|=r_y:", [t[0] for t in res])
print("mean value property of R:  |mean - R(y0)| =", mp.nstr(abs(sum(t[1] for t in res) / m - R0), 5), "  |R(y0)| =", mp.nstr(abs(R0), 5))
print("mean value property of power sums:", [mp.nstr(abs(sum(t[2][p] for t in res) / m - s0[p]), 3) for p in (1, 2, 3)])
# E is an eigenvalue at the zeros
for w in zeros(y0 + ry / 3)[1]:
    dd = det_block(x0 + w, y0 + ry / 3, 0, b - 1)
    print("det(H-E) at a zero, relative to its size nearby:", mp.nstr(abs(dd / det_block(x0 + w + mp.mpf('1e-4'), y0 + ry / 3, 0, b - 1)), 3))
# Jensen bound for n in the disc of radius rho'/2 around x_1, rho' = 16 r_x, say
rhop = 16 * rx
sup = max(mp.log(abs(phi(x0 + rx + rhop / 2 * mp.expjpi(mp.mpf(2 * j) / 64), y0))) for j in range(64))
low = mp.log(abs(phi(x0 + rx, y0)))
print("Jensen: n log(rho'/(4 r_x)) =", mp.nstr(n0 * mp.log(rhop / (4 * rx)), 5), " <= sup log|phi| - log|phi(x_1)| =", mp.nstr(sup - low, 5))
# Step 6: coordinates
for k in (0, 1, 5, 11):
    X, Y = mp.mpf(random.random()), mp.mpf(random.random())
    a = xk(x0 + X, y0 + Y, k) - xk(x0, y0, k)
    print("T^k: X' - (X+kY) =", mp.nstr(a - (X + k * Y), 3), end="; ")
print()

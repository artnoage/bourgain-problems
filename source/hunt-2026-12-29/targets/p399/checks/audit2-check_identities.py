# Checks (floating point, random points) of the identities used in Sections 4 and 5 of GAP-H3.md
import cmath, math, random
import mpmath as mp
mp.mp.dps = 40
random.seed(1)

def rnd(a, b):
    return mp.mpf(random.uniform(a, b))

maxerr = {}
def rec(name, e):
    maxerr[name] = max(maxerr.get(name, mp.mpf(0)), abs(e))

for trial in range(2000):
    # circle C1: centre z0, radius R; circle C2: centre w0, radius P
    z0 = mp.mpc(rnd(-1, 1), rnd(-1, 1)); R = rnd(0.05, 2)
    w0 = mp.mpc(rnd(-1, 1), rnd(-1, 1)); P = rnd(0.05, 2)
    s = rnd(0, 6.28) * R; r = rnd(0, 6.28) * P
    x = lambda s: z0 + R * mp.expjpi(s / R / mp.pi)
    y = lambda r: w0 + P * mp.expjpi(r / P / mp.pi)
    if abs(x(s) - y(r)) < 0.2:
        continue
    Phi = lambda s, r: mp.log(abs(x(s) - y(r)))
    # (5.3)
    num = mp.diff(Phi, (s, r), (1, 1))
    tau = 1j * (x(s) - z0) / R; taup = 1j * (y(r) - w0) / P
    q = tau * taup / (x(s) - y(r)) ** 2
    rec('5.3', num - q.real)
    th = lambda s, r: mp.arg((1j * (x(s) - z0) / R) * (1j * (y(r) - w0) / P) / (x(s) - y(r)) ** 2)
    # (5.4): use Im of log derivative to avoid branch problems
    F = lambda s, r: (1j * (x(s) - z0) / R) * (1j * (y(r) - w0) / P) / (x(s) - y(r)) ** 2
    ds = (mp.diff(lambda t: F(t, r), s) / F(s, r)).imag
    dr = (mp.diff(lambda t: F(s, t), r) / F(s, r)).imag
    gC1y = (abs(y(r) - z0) ** 2 - R ** 2) / R
    gC2x = (abs(x(s) - w0) ** 2 - P ** 2) / P
    rec('5.4 s', ds - gC1y / abs(x(s) - y(r)) ** 2)
    rec('5.4 r (sign -/+)', min(abs(dr - gC2x / abs(x(s) - y(r)) ** 2), abs(dr + gC2x / abs(x(s) - y(r)) ** 2)))
    # gradient of Phi(x,y)-Phi(x,y1)
    X = x(s); Y = y(r); Y1 = mp.mpc(rnd(-1, 1), rnd(-1, 1))
    if abs(X - Y1) < 0.2: continue
    g = 1 / mp.conj(X - Y) - 1 / mp.conj(X - Y1)
    rec('grad diff', g - mp.conj((Y - Y1) / ((X - Y) * (X - Y1))))
    # Xi = grad_y Phi(x,y0) = -m_{y0}(x)
    gy = mp.mpc(mp.diff(lambda u: mp.log(abs(X - mp.mpc(u, Y.imag))), Y.real), mp.diff(lambda u: mp.log(abs(X - mp.mpc(Y.real, u))), Y.imag))
    rec('Xi=-m_{y0}(x)', gy + (X - Y) / abs(X - Y) ** 2)
    # (0.1)
    d = abs(abs(Y - z0) - R)
    assert d <= abs(gC1y) * (1 + mp.mpf(10) ** -30) and abs(gC1y) <= d * (2 + d / R) * (1 + mp.mpf(10) ** -30)
for k, v in maxerr.items():
    print(k, mp.nstr(v, 5))

# Same circle: theta never vanishes; antipodal points give 1/(4 rho^2)
rho = mp.mpf('0.7')
for a in [0.3, 1.0, 2.0, 3.0]:
    f = lambda s, r: mp.log(abs(rho * mp.expjpi(s / rho / mp.pi) - rho * mp.expjpi(r / rho / mp.pi)))
    v = mp.diff(f, (0, a * rho), (1, 1))
    print('same circle theta', a, mp.nstr(v, 10), 'exact', mp.nstr(1 / (4 * rho ** 2 * mp.sin(mp.mpf(a) / 2) ** 2), 10))

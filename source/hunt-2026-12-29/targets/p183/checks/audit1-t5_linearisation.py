"""High precision test of the linearisation in Lemma 4.1:
 x = G exp(v) B (x_q+u')  =  G(z) + U (u' + p_v(z)/B'(x_q)) + Err ,  |Err| <= C exp(-N-0.9 D),
and of the window (4.2) for log(U e^N).  B, G, v, u' are random within the constraints of Section 4."""
import random
from mpmath import mp, mpf, cos, sin, exp, log, atan2, pi, matrix, sqrt, asin, floor
mp.dps = 9000
random.seed(3)


def R(x):
    return matrix([[cos(x), -sin(x)], [sin(x), cos(x)]])


def act(g, x):
    v0, v1 = cos(x), sin(x)
    a, b = g[0, 0] * v0 + g[0, 1] * v1, g[1, 0] * v0 + g[1, 1] * v1
    return atan2(b, a), a * a + b * b


def wrap(t):
    t = t / pi
    t = t - floor(t + mpf(1) / 2)
    return t * pi


def expsl2(v):
    # exp of a tiny traceless matrix by its series
    a, b, c = v
    m = matrix([[a, b], [c, -a]])
    r, term = matrix([[1, 0], [0, 1]]), matrix([[1, 0], [0, 1]])
    for k in range(1, 12):
        term = term * m / k
        r = r + term
    return r


worst = -mpf(10) ** 9
lo, hi = mpf(10) ** 9, -mpf(10) ** 9
for trial in range(60):
    D = mpf(random.choice([40, 80, 160]))
    s = D * random.uniform(10, 14)
    j = s + D * random.uniform(12, 20)
    uG = D * random.uniform(1, 30)
    N = uG + j + D * random.uniform(4, 6)
    nL = s / 2
    sig = nL + D / 100 * random.uniform(-1, 1)
    T = min(D / 100 * random.uniform(-1, 1), sig - nL - mpf(10) ** -3)
    if T < -D / 100:
        continue
    al, be = random.uniform(0, 3.14), random.uniform(0, 3.14)
    # B = R(al) diag(e^sig, e^-sig) R(-be): contracted direction be+pi/2
    B = R(al) * matrix([[exp(sig), 0], [0, exp(-sig)]]) * R(-be)
    ang = asin(exp(nL + T - sig)) * random.choice([1, -1])
    xB = be + pi / 2
    xq = xB + ang
    z, q2 = act(B, xq)
    Bp = 1 / q2
    # G with contracted direction at distance >= e^{-D/100} from z
    dist = exp(-D / 100 * random.random())
    xG = z + asin(dist) * random.choice([1, -1])
    G = R(random.uniform(0, 3.14)) * matrix([[exp(uG / 2), 0], [0, exp(-uG / 2)]]) * R(-(xG - pi / 2))
    Gz, g2 = act(G, z)
    Gp = 1 / g2
    r1 = exp(-(j + 7 * D - s) / 2) * random.uniform(0.5, 1)
    up = r1 / 2 * random.uniform(-1, 1)
    v = [exp(-j) * random.uniform(-0.5, 0.5) for _ in range(3)]
    a, b, c = v
    pv = (c - b) / 2 + (c + b) / 2 * cos(2 * z) - a * sin(2 * z)
    x, _ = act(G * expsl2(v) * B, xq + up)
    U = Gp * Bp
    err = wrap(x - (Gz + U * (up + pv / Bp)))
    w = (log(abs(err)) + N) / D            # claimed <= -0.9 + O(1/D)
    worst = max(worst, w)
    win = (N + log(U) - (j - s)) / D
    base = (N - uG - j) / D                # in [4,6]
    lo, hi = min(lo, win - base), max(hi, win - base)
print("largest (log|Err| + N)/D =", mp.nstr(worst, 8), " (claim: at most -0.9 + O(1/D))")
print("log(U e^N) - (j-s) - (N-u(G)-j) lies in D*[", mp.nstr(lo, 6), ",", mp.nstr(hi, 6), "]  (claim: within D*[-0.02, 0.04])")

"""Independent repetition of the count of 11.4 (numerical evidence only).

v = cos 2 pi x + a cos 2 pi y.  Choose j1 < j2 < j3 in [0, N] at random and solve
v(T^{j1} z) = v(T^{j2} z) = v(T^{j3} z) for z by Newton's method in high precision; e := the common value.
Count 0 <= j <= N with |v(T^j z) - e| <= N^{-2} and <= N^{-3}.
Also a more hostile variant: the three times are chosen close to each other or in arithmetic progression.
"""
import math, random, sys
from collections import Counter
import numpy as np
import mpmath as mp

random.seed(12345)
TP = 2 * math.pi

def orbit_arrays(N, tau, w1, w2):
    k = np.arange(N + 1, dtype=np.longdouble)
    al = k * np.longdouble(w1) + np.longdouble(tau) * k * (k - 1) / 2 * np.longdouble(w2)
    return k, al

def solve(js, a, tau, w1, w2):
    x, y = random.random(), random.random()
    al = [(j * w1 + tau * j * (j - 1) / 2 * w2) for j in js]
    for it in range(60):
        th = [TP * ((x + tau * j * y + al_) % 1.0) for j, al_ in zip(js, al)]
        ph = [TP * ((y + j * w2) % 1.0) for j in js]
        v = [math.cos(t) + a * math.cos(p) for t, p in zip(th, ph)]
        dx = [-TP * math.sin(t) for t in th]
        dy = [-TP * math.sin(t) * tau * j - TP * a * math.sin(p) for t, p, j in zip(th, ph, js)]
        F = (v[1] - v[0], v[2] - v[0])
        A = (dx[1] - dx[0], dy[1] - dy[0], dx[2] - dx[0], dy[2] - dy[0])
        det = A[0] * A[3] - A[1] * A[2]
        if abs(det) < 1e-12:
            return None
        sx = (F[0] * A[3] - F[1] * A[1]) / det
        sy = (A[0] * F[1] - A[2] * F[0]) / det
        st = max(abs(sx), abs(sy))
        if st > .05:
            sx *= .05 / st; sy *= .05 / st
        x -= sx; y -= sy
        if st < 1e-15:
            break
    if max(abs(F[0]), abs(F[1])) > 1e-10:
        return None
    return x % 1.0, y % 1.0, sum(v) / 3

def run(a, tau, w1, w2, N, trials, mode):
    k, al = orbit_arrays(N, tau, w1, w2)
    c2, c3 = Counter(), Counter()
    done = 0
    for _ in range(trials):
        if mode == 'random':
            js = sorted(random.sample(range(N + 1), 3))
        elif mode == 'close':
            j0 = random.randint(0, N - 12); js = sorted(random.sample(range(j0, j0 + 12), 3))
        else:
            d = random.randint(1, N // 2); j0 = random.randint(0, N - 2 * d); js = [j0, j0 + d, j0 + 2 * d]
        sol = solve(js, a, tau, w1, w2)
        if sol is None:
            continue
        x, y, e = sol
        xs = np.mod(x + tau * k * y + al, 1); ys = np.mod(y + k * np.longdouble(w2), 1)
        dv = np.abs(np.cos(TP * xs) + a * np.cos(TP * ys) - e)
        n2 = int((dv <= max(N ** -2.0, 1e-7)).sum()); n3 = int((dv <= max(N ** -3.0, 1e-8)).sum())
        c2[n2] += 1; c3[n3] += 1; done += 1
    return done, dict(sorted(c2.items())), dict(sorted(c3.items()))

g = (math.sqrt(5) - 1) / 2; s2 = math.sqrt(2) - 1
tot = 0
for a in (0.5, 1.0, 2.0):
    for (name, tau, w1, w2) in (('skew g', 1, 0.0, g), ('skew s2', 1, 0.0, s2), ('rot g,s2', 0, g, s2), ('skew tau=-3', -3, 0.3, g)):
        for N in (100, 400, 1600):
            for mode in ('random', 'close', 'progression'):
                r = run(a, tau, w1, w2, N, 150, mode)
                tot += r[0]
                if max(r[1], default=0) > 3 or max(r[2], default=0) > 3:
                    print(a, name, N, mode, 'solved', r[0], 'N^-2:', r[1], 'N^-3:', r[2])
print('solved cases:', tot)

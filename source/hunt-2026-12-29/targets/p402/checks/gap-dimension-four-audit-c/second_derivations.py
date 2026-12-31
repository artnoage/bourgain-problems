"""Exact exponents for the second derivations (AUDIT.md, Section 4) and two numerical checks:
 (P) tangent pencil: two 2-spheres containing F(y,n) at distance s have common eps-points only within C (eps/s)^{1/2} of y;
 (E) example S -> C (in S') -> S', S linked with C: is N=(TS)^perp a function of the right data at the last free time?"""
from fractions import Fraction as F
import numpy as np

A = F(5, 4) ** 25
b1 = F(1, 10 ** 5)
b0 = b1 / A
ok = True


def less(name, small, big):
    global ok
    if not small > big:
        ok = False
        print("FAILS", name)


for eta in (F(1, 10 ** 9), F(1, 100), F(1)):
    om1 = eta / 3 / 10 ** 6
    h = 10 * b0 * om1 / 10 ** 5
    for w in (b1, b1 * F(5, 4)):
        # 4.1
        less("alpha: exceptional l", w * om1 * (F(1, 7) - F(1, 50)) - h, w * om1 / 9)
        less("alpha: exceptional k", w * om1 / 7 - 3 * h, w * om1 / 9)
        less("alpha: w^{om1/50}<=h^{199}", w * om1 / 50, 199 * h)
        less("alpha: h^{40}/h^2 -> 2h^{38}<<h^{10}", 38 * h, 10 * h)
        less("beta: h^{10}<<h^{9}", 10 * h, 9 * h)
        less("gamma: h^2<<h", 2 * h, h)
        less("gamma: h^{10}/C>=h^{11}", 11 * h, 10 * h)
        less("a: rho^{1/5}w^{-6}<=rho^{1/6}", F(1, 5) - 6 * w, F(1, 6))
        less("a: rho^{1/6}<<rho^{1/10}", F(1, 6), F(1, 10))
        less("b: rho^{1/6}w^{-2.01}<=rho^{1/10}", F(1, 6) - F(201, 100) * w, F(1, 10))
        less("chords in the intersections: w^{om1}<<h^{10}", w * om1, 10 * h)
        less("chords: h^{11/eta}>=w^{1/100}", w / 100, 11 * h / eta)
        less("c: rho^{1/6}w^{-2}<=rho^{1/7}", F(1, 6) - 2 * w, F(1, 7))
        less("c: rho^{1/7}<=w^{60}", F(1, 7), 60 * w)
        less("c: h^{13}/2-h^{199}>=h^{15}", 15 * h, 13 * h)
        # 4.2
        less("4.2: eps w^{-6}<<eps^{2/3}, eps=w^{60}", 60 * w - 6 * w, 40 * w)
        less("4.2: h^{40}<<h^{15}", 40 * h, 15 * h)
        less("4.2: h^{31} h/2 >= h^{33}", 33 * h, 32 * h)
        less("4.2: refined failing h^{1+33+1}>=h^{36}>>h^{45}", 45 * h, 36 * h)
        # 4.3
        less("4.3: h^{-450}w^{om1}<<h^{270}", -450 * h + w * om1, 270 * h)
        less("4.3: 270->271", 271 * h, 270 * h)
        less("4.3: 271+150->422", 422 * h, 421 * h)
        less("4.3: small h part 573-150>422", (573 - 150) * h, 422 * h)
        less("4.3: 573+150->724", 724 * h, 723 * h)
        less("4.3: w^{eta/4}<<h^{1448}", w * eta / 4, 1448 * h)
        less("4.3: 422+724->1147", 1147 * h, 1146 * h)
        less("4.3: 1147+300<2000", 2000 * h, 1447 * h)
        less("4.3: w^{21/2}<<w^{10}", F(21, 2) * w, 10 * w)
        less("4.3: w^{21/2}<=w^9", F(21, 2) * w, 9 * w)
print("exponents of the second derivations:", "all hold" if ok else "PROBLEM")

rng = np.random.default_rng(1)


def v(x):
    return np.append(x, [x @ x, 1.0])


def Dm(x, U):
    return np.vstack([U, 2 * x[None] @ U, np.zeros((1, U.shape[1]))])


def S(y, x, U):
    return np.linalg.qr(np.column_stack([v(y), Dm(y, U), v(x)]))[0]


def dist(w, Q):
    return np.linalg.norm(w - Q @ (Q.T @ w))


# (P)
worst = 0
for _ in range(3000):
    y = rng.uniform(-.7, .7, 4)
    n = np.linalg.qr(rng.normal(size=(4, 2)))[0]
    x = y + rng.normal(size=4) * .5
    s = 10.0 ** rng.uniform(-5, -1)
    x2 = x + s * rng.normal(size=4)
    if np.linalg.norm(x - y) < .3:
        continue
    A1, B1 = S(y, x, n), S(y, x2, n)
    d = np.linalg.norm(A1 @ A1.T - B1 @ B1.T, 2)
    if d < 1e-7:
        continue
    # points z of the first sphere: z=y+J(w), w in J(x-y)+n
    wv = (x - y) / ((x - y) @ (x - y))
    for t in 10.0 ** rng.uniform(0, 5, 6):
        ww = wv + n @ (t * rng.normal(size=2))
        z = y + ww / (ww @ ww)
        e = max(dist(v(z), B1), 1e-15)
        worst = max(worst, np.linalg.norm(z - y) / (e / d) ** .5)
print(f"(P) |z-y| <= {worst:.1f} (eps/s)^(1/2) for points of one sphere at distance eps from the other")


# (E) S = R^2 x 0, C = unit circle in 0 x R^2 (linked with S), S' = a 2-sphere containing C: here S' = {0} x R^2 (N_xS'... )
def R(z):
    return np.eye(4) - 2 * np.outer(z, z) / (z @ z)


TS_perp = np.eye(4)[:, 2:]
# S' = 2-sphere through C with tangent plane at x in C spanned by T_xC and m(x)=cos(a)e1+sin(a)*x (a fixed)
fracs = []
for a in (0.0, 0.4, 1.0):
    cnt = tot = 0
    th = 0.7
    x = np.array([0, 0, np.cos(th), np.sin(th)])
    tC = np.array([0, 0, -np.sin(th), np.cos(th)])
    m = np.cos(a) * np.array([1, 0, 0, 0]) + np.sin(a) * x
    T = np.column_stack([tC, m])
    for _ in range(200000):
        y = np.append(rng.uniform(-2, 2, 2), [0, 0])
        M = R(x - y) @ TS_perp
        d = np.linalg.norm(M @ M.T - T @ T.T, 2)
        tot += 1
        cnt += d < 0.02
    fracs.append(cnt / tot)
print("(E) fraction of y in S (window [-2,2]^2) with R_{x-y}(T_yS)^perp = T_xS' up to 0.02, x in C fixed:", fracs,
      " (area ~ const*0.02^2: isolated y, no open set)")

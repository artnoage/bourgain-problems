"""Test of Lemma 3(a), (b) for the Cantor measure (C_1 = 1, alpha = log2/log3) and for an L^q density with a pole.
For a polynomial P of degree q the set {v in I: |P(v)| <= s} is computed from the real roots of P-s, P+s; its measure
from the distribution function.  We look for the largest ratio (left side)/(right side)."""
import numpy as np, math, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
AL = math.log(2) / math.log(3)

def cantorF(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    r, w = 0.0, 0.5
    for _ in range(45):
        x *= 3
        d = int(x)
        if d >= 3: d = 2
        x -= d
        if d == 1: return r + w
        if d == 2: r += w
        w /= 2
    return r

def polypole(x, a=0.5):
    # distribution on [0,1] with density a x^{a-1}: F(x)=x^a, S(r)=r^a, C_1=1, alpha=a
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return x ** a

def sublevel(P, s, lo, hi):
    pts = [lo, hi]
    for sg in (1, -1):
        Q = P.copy(); Q[-1] += sg * s
        Q = np.trim_zeros(Q, 'f')
        if len(Q) > 1:
            for z in np.roots(Q):
                if abs(z.imag) < 1e-7 * (1 + abs(z)):
                    if lo < z.real < hi: pts.append(z.real)
    pts = sorted(pts)
    out = []
    for a, b in zip(pts[:-1], pts[1:]):
        if b > a and abs(np.polyval(P, (a + b) / 2)) <= s: out.append((a, b))
    return out

def supI(P, lo, hi):
    c = [lo, hi]
    d = np.polyder(np.poly1d(P))
    if d.order >= 1:
        for z in d.roots:
            if abs(z.imag) < 1e-9 and lo < z.real < hi: c.append(z.real)
    return max(abs(np.polyval(P, x)) for x in c)

def cantor_point():
    x = 0.0
    for k in range(1, 30): x += 2 * rng.integers(0, 2) / 3 ** k
    return x

best = {}
for F, al, name in ((cantorF, AL, 'cantor'), (lambda x: polypole(x, .5), .5, 'pole .5'), (lambda x: polypole(x, .2), .2, 'pole .2')):
    for q in range(1, 7):
        mx = mx2 = 0
        for it in range(6000):
            mode = rng.integers(0, 4)
            if mode == 0: roots = [cantor_point() for _ in range(q)]
            elif mode == 1: roots = [cantor_point()] * q
            elif mode == 2: roots = list(rng.uniform(-1, 2, q))
            else: roots = [10.0 ** rng.uniform(-6, 0) for _ in range(q)]
            P = np.poly(roots)
            P = P * 10.0 ** rng.uniform(-3, 3)
            lo = -10 ** rng.uniform(-3, 1); hi = 10 ** rng.uniform(-3, 1)
            S = supI(P, lo, hi)
            if S <= 0: continue
            s = S * 10 ** rng.uniform(-8, 0.2)
            m = sum(F(b) - F(a) for a, b in sublevel(P, s, lo, hi))
            I = hi - lo
            rhs = q * (6 * I) ** al * (s / S) ** (al / q)
            rhs2 = q ** (1 - al) * (4 * math.e * I) ** al * (s / S) ** (al / q)
            mx = max(mx, m / rhs); mx2 = max(mx2, m / rhs2)
        best[name, q] = (mx, mx2)
        print(f"{name:8s} q={q} max ratio, bound of Lemma 3(a): {mx:.4f}   bound q^(1-a)(4e|I|)^a: {mx2:.4f}", flush=True)

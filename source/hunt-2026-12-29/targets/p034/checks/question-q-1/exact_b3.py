#!/usr/bin/env python3
"""(B.3) as an identity of formal power series, by counting (integers only).  Own program of the first auditor.

f(chi) = sum_x z^{|x|^2}, F_kappa(v) = sum_{k in kappa} z^{|v+k|^2/2}.  For all j<=R the coefficient of z^j in
f(pi(x0)) f(pi(y0)) is compared with that in sum_kappa F_kappa(x0+y0) F_kappa(x0-y0), where kappa runs through N/2N, N = ker pi.
"k'-l' in 2N" is tested literally: k'-l' = 2l with an integer vector l and pi(l)=0.
Also tested: the pairs with k'-l' in N but not in 2N really occur (so the condition is not empty).
"""
import itertools, random
from collections import Counter

def pi(x, Y, mod):
    r = [0] * len(mod)
    for xi, y in zip(x, Y):
        for i, c in enumerate(y):
            r[i] += xi * c
    return tuple(v % n if n else v for v, n in zip(r, mod))

def ball(m, R):
    B = int(R ** 0.5) + 1
    return [(x, sum(c * c for c in x)) for x in itertools.product(range(-B, B + 1), repeat=m) if sum(c * c for c in x) <= R]

rng = random.Random(7)
tot = nonempty = 0
R = 10
for mod in ((0,), (2,), (4,), (6,), (2, 2), (2, 0), (0, 0), (8,), (3, 9), (2, 4)):
    for rep in range(6):
        m = rng.choice((1, 2, 3))
        Y = [tuple(rng.randrange(n) if n else rng.randrange(-3, 4) for n in mod) for _ in range(m)]
        x0 = tuple(rng.randrange(-1, 2) for _ in range(m)); y0 = tuple(rng.randrange(-1, 2) for _ in range(m))
        zero = tuple(0 for _ in mod)
        small = ball(m, R); big = ball(m, 2 * R)
        cx, cy = pi(x0, Y, mod), pi(y0, Y, mod)
        X = [b for (x, b) in small if pi(x, Y, mod) == cx]; Yy = [b for (x, b) in small if pi(x, Y, mod) == cy]
        left = Counter(a + b for a in X for b in Yy if a + b <= R)
        s0 = tuple(a + b for a, b in zip(x0, y0)); d0 = tuple(a - b for a, b in zip(x0, y0))
        S = [(tuple(u - v for u, v in zip(x, s0)), b) for (x, b) in big]; S = [(k, b) for (k, b) in S if pi(k, Y, mod) == zero]
        D = [(tuple(u - v for u, v in zip(x, d0)), b) for (x, b) in big]; D = [(k, b) for (k, b) in D if pi(k, Y, mod) == zero]
        right = Counter(); other = 0
        for k, b in S:
            for l, c in D:
                if b + c <= 2 * R:
                    dd = [u - v for u, v in zip(k, l)]
                    if all(v % 2 == 0 for v in dd) and pi([v // 2 for v in dd], Y, mod) == zero:
                        assert (b + c) % 2 == 0
                        right[(b + c) // 2] += 1
                    else:
                        other += 1
        assert left == right, (mod, Y, x0, y0, left, right)
        tot += 1; nonempty += other > 0
print("(B.3): %d identities up to degree %d hold exactly; in %d of them there are pairs in N x N outside of the condition" % (tot, R, nonempty))

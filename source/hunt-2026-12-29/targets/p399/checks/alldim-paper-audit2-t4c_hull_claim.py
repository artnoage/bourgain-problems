r"""Second derivation of Lemma 9.11: for EVERY window I with pair ((u,v),(v',u')) the set [u,u'] \ I is contained in
L u L' u L_+ (stages right of I lie in windows that start at the birth of their x-sphere, stages left of I in windows that end at the
birth of their y-sphere). Exhaustive for small J (threshold 1/2 and 1/10), random for large J."""
import itertools, random
def check(n, w0, PX, PY, th, choice_all=True, rnd=None):
    p, q = th; J = range(n)
    L = {j for j in J if not any(u <= j-w0 and j <= v for u, v in PX) or not any(vp <= j and j+w0 <= up for vp, up in PY)}
    I = {}
    for c in PX:
        for cp in PY:
            lo, hi = max(c[0], cp[0]), min(c[1], cp[1])
            if lo <= hi: I.setdefault((lo, hi), []).append((c, cp))
    win = [k for k in I if not any(r != k and r[0] <= k[0] and k[1] <= r[1] for r in I)]
    Lp = {s for lo, hi in win if hi-lo+1 < w0 for s in range(lo, hi+1)}
    ch = itertools.product(*[I[k] for k in win]) if choice_all else [[rnd.choice(I[k]) for k in win]]
    cnt = 0
    for choice in ch:
        U = L | Lp
        for (lo, hi), ((u, v), (vp, up)) in zip(win, choice):
            w = hi-lo+1
            if w >= w0 and ((u > 0 and q*(lo-u) < p*w) or (up < n-1 and q*(up-hi) < p*w)): U |= set(range(lo, hi+1))
        for (lo, hi), ((u, v), (vp, up)) in zip(win, choice):
            assert set(range(u, lo)) <= U and set(range(hi+1, up+1)) <= U, (PX, PY, choice, lo, hi)
            cnt += 1
    return cnt
tot = 0
for n, w0, kx, ky in ((6, 1, 2, 2), (7, 2, 2, 2), (5, 1, 3, 3), (6, 1, 3, 2)):
    ints = [(a, b) for a in range(n) for b in range(a, n)]
    fam = lambda k: [c for r in range(1, k+1) for c in itertools.combinations(ints, r)]
    for PX in fam(kx):
        for PY in fam(ky):
            tot += check(n, w0, PX, PY, (1, 2)); 
print("exhaustive: windows checked", tot, "no violation", flush=True)
rnd = random.Random(7); tot = 0
for _ in range(30000):
    n = rnd.choice((40, 100, 300)); w0 = rnd.choice((2, 5, 10, 20))
    def fam():
        out = set(); a = 0
        while a < n:
            l = 1+int(rnd.expovariate(1/rnd.choice((4, 20, 80)))); out.add((a, min(n-1, a+l))); a += max(1, l-rnd.randint(-2, min(l, 25)))
        for _ in range(rnd.randint(0, 6)):
            x, y = sorted((rnd.randrange(n), rnd.randrange(n))); out.add((x, y))
        return list(out)
    tot += check(n, w0, fam(), fam(), (1, 10), False, rnd)
print("random: windows checked", tot, "no violation")

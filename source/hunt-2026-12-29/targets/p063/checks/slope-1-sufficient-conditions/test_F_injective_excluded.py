"""Remark R2, Step 2 (scale-free averaging), in a discrete model.

E is a subset of {0,...,L-1} (unit = one point, many points per cell), phi: E -> values is a step
function.  For a shift w let bad(w) be the number of y in E, y-w in E, with
phi(y-w) != tau_w(phi(y)), tau_w(a) = the most frequent value of phi(y-w) for phi(y) = a.
g(s) = |{x in E cap I : x+s in E, phi(x+s) != phi(x)}| / |I|.

If g reaches 1/10 for the first time at |s| = t <= |I|/1000 (here: a somewhat larger range is
allowed and the edge terms are computed, not estimated), then with the measure kappa of the proof
    (A)  int g(y'-y) dkappa <= 6 * sup_{|w|<=|I|} bad(w) / |E cap I|
    (B)  second marginal of kappa <= 2/|E cap I|
    (C)  int g(y'-y) dkappa >= lower bound of the proof.
Only a plausibility check of the bookkeeping, not a proof.
"""
import random
from collections import Counter, defaultdict

random.seed(12)


def step_function(L, kind):
    """list phi[0..L-1] with values, None = not in E."""
    phi = [None] * L
    if kind == "injective cells":
        c = random.choice([20, 30, 50])
        for y in range(L):
            phi[y] = y // c
    elif kind == "periodic":
        c = random.choice([20, 30, 40])
        p = random.choice([3, 5, 7, 11])
        for y in range(L):
            phi[y] = (y // c) % p
    elif kind == "squares":
        c = random.choice([20, 30])
        p = random.choice([7, 11, 13])
        for y in range(L):
            phi[y] = ((y // c) % p) ** 2 % p
    elif kind == "random values":
        c = random.choice([20, 30, 50])
        A = random.choice([2, 3, 10, 40])
        vals = [random.randrange(A) for _ in range(L // c + 1)]
        for y in range(L):
            phi[y] = vals[y // c]
    elif kind == "random cells":
        A = random.choice([2, 5, 30])
        y = 0
        while y < L:
            n = random.randint(15, 80)
            v = random.randrange(A)
            for u in range(y, min(L, y + n)):
                phi[u] = v
            y += n
    elif kind == "two scales":
        c, d = 25, 400
        for y in range(L):
            phi[y] = ((y // d) % 3, (y // c) % 2)
    # holes: remove about 0.5 % of the points, in short intervals
    for _ in range(max(1, L // 2000)):
        u = random.randrange(L)
        for x in range(u, min(L, u + 5)):
            phi[x] = None
    return phi


def bad(phi, w):
    L = len(phi)
    cnt = defaultdict(Counter)
    for y in range(max(0, w), min(L, L + w)):
        a, b = phi[y], phi[y - w]
        if a is not None and b is not None:
            cnt[a][b] += 1
    return sum(sum(c.values()) - max(c.values()) for c in cnt.values())


def run(kind):
    L = 6000
    I0, I1 = 2000, 4000          # the interval I, |I| = 2000
    lenI = I1 - I0
    phi = step_function(L, kind)
    EI = [y for y in range(I0, I1) if phi[y] is not None]

    def g(s):
        n = 0
        for x in EI:
            b = phi[x + s]
            if b is not None and b != phi[x]:
                n += 1
        return n / lenI

    G = {0: 0.0}
    t = None
    for s in range(1, 400):
        G[s], G[-s] = g(s), g(-s)
        if max(G[s], G[-s]) >= 0.1:
            t = s
            break
    if t is None:
        return None
    # kappa
    marg = defaultdict(float)
    integral = 0.0
    for y in EI:
        ys = [yy for yy in range(y - t, y + t + 1) if phi[yy] is not None and phi[yy] == phi[y]]
        m = 1.0 / (len(EI) * len(ys))
        for yy in ys:
            marg[yy] += m
            integral += m * G[yy - y]
    supmarg = max(marg.values()) * len(EI)
    supbad = max(bad(phi, w) for w in range(-lenI, lenI + 1, 7))
    lower = 0.0
    for s in range(-t, t + 1):
        good = sum(1 for y in EI if phi[y + s] is not None and phi[y + s] == phi[y])
        lower += G[s] * good / (len(EI) * (2 * t + 1))
    return t, integral, 6 * supbad / len(EI), supmarg, lower


kinds = ["injective cells", "periodic", "squares", "random values", "random cells", "two scales"]
worst_marg = 0
worst_quot = 0
n = 0
for kind in kinds:
    for rep in range(4):
        r = run(kind)
        if r is None:
            print(f"{kind:16s} g stays below 1/10 in the tested range")
            continue
        t, integral, upper, supmarg, lower = r
        n += 1
        assert integral <= upper + 1e-9, (kind, r)
        assert supmarg <= 2.0 + 1e-9, (kind, r)      # up to the point y itself, see below
        assert integral >= lower - 1e-9, (kind, r)
        worst_marg = max(worst_marg, supmarg)
        worst_quot = max(worst_quot, integral / upper)
        if rep == 0:
            print(f"{kind:16s} t={t:3d}  int g dkappa={integral:.4f}  6 sup bad/|E cap I|={upper:.4f}"
                  f"  marginal*|E cap I|<={supmarg:.3f}  lower bound={lower:.4f}")
print("cases:", n, " largest quotient (A):", round(worst_quot, 4), " largest marginal (B):", round(worst_marg, 4))

"""
Test of 1.4: |Qa| >= 2^{-q} gamma^{2q} |a| for Leja order, in high precision, with
adversarial clusters; and comparison with a bad order.
Equivalent: ||Q^{-1}||_2 <= 2^q gamma^{-2q}.
"""
import random
import mpmath as mp

mp.mp.dps = 120
random.seed(7)


def Qmat(e):
    q = len(e)
    return mp.matrix([[mp.fprod([(e[i] - e[l]) ** 2 for l in range(s)]) for i in range(q)] for s in range(q)])


def leja(e, start=0):
    e = list(e)
    out = [e.pop(start)]
    while e:
        vals = [mp.fprod([(x - y) ** 2 for y in out]) for x in e]
        k = max(range(len(e)), key=lambda t: vals[t])
        out.append(e.pop(k))
    return out


def smin(A):
    s = mp.svd_r(A, compute_uv=False)
    return min(s)


worst = mp.inf
for trial in range(400):
    q = random.randint(1, 7)
    gam = mp.mpf(10) ** (-random.choice([0, 1, 2, 4]))
    kind = random.choice(["cluster", "two", "random", "geometric"])
    if kind == "cluster":
        e = [mp.mpf(0.3) + i * gam for i in range(q)]
    elif kind == "two":
        e = [(mp.mpf(-1) if i % 2 else mp.mpf(1)) * (1 + (i // 2) * gam) for i in range(q)]
        if gam >= 1 and q > 2:
            continue
    elif kind == "geometric":
        e = [gam * 2 ** i for i in range(q)]
    else:
        e = []
        while len(e) < q:
            x = mp.mpf(random.uniform(-4, 4))
            if all(abs(x - y) >= gam for y in e):
                e.append(x)
            elif gam >= 1 and random.random() < 0.05:
                e = []
    g = min([abs(e[i] - e[j]) for i in range(q) for j in range(i)] + [mp.mpf(1)])
    st = random.randrange(q)
    s = smin(Qmat(leja(e, st)))
    ratio = s / (mp.mpf(2) ** (-q) * g ** (2 * q))
    worst = min(worst, ratio)
    assert ratio >= 1, (kind, q, g, ratio)
print("1.4 holds in all trials; smallest ratio lhs/rhs =", mp.nstr(worst, 5))

# a bad order: increasing order of a spread set with one far point last is worse, still invertible
e = [mp.mpf(i) / 1000 for i in range(5)] + [mp.mpf(3)]
print("increasing order smin", mp.nstr(smin(Qmat(e)), 5), " Leja smin", mp.nstr(smin(Qmat(leja(e, 0))), 5))

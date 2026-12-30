"""Tests of Lemma C.2(d) and of the recursion (C.7) with random small series in the variables z, zbar, y
(the full algebra (4.2)), for several exponents s (also s=1/1000), random weights satisfying (C.5).
Also: test of the submultiplicativity of Lambda_k (proof of (C.8)).
"""
import itertools
import math
import random

rng = random.Random(2026)


def mul(P, Q, N, vs):
    """product of two series {(l,m): coeff} by (4.2), scale vs"""
    R = {}
    for (l1, m1), a in P.items():
        for (l2, m2), b in Q.items():
            l = tuple(x + y for x, y in zip(l1, l2))
            m = [x + y for x, y in zip(m1, m2)]
            c = [(abs(x) + abs(y) - abs(x + y)) // 2 for x, y in zip(l1, l2)]
            for q in itertools.product(*[range(ci + 1) for ci in c]):
                f = a * b
                mm = list(m)
                for j, qj in enumerate(q):
                    f *= math.comb(c[j], qj) * vs ** qj
                    mm[j] += qj
                key = (l, tuple(mm))
                R[key] = R.get(key, 0.0) + f
    return R


def add(P, Q, c=1.0):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0.0) + c * v
    return R


def unit(N, x):
    kind, k = x
    l = [0] * N
    m = [0] * N
    if kind == 'z':
        l[k] = 1
    elif kind == 'b':
        l[k] = -1
    else:
        m[k] = 1
    return (tuple(l), tuple(m))


def compose(A, u, N, vs):
    """A o (id+u); u: dict x -> series"""
    out = {}
    for (l, m), a in A.items():
        P = {((0,) * N, (0,) * N): a}
        for j in range(N):
            for _ in range(abs(l[j])):
                x = ('z', j) if l[j] > 0 else ('b', j)
                P = mul(P, add({unit(N, x): 1.0}, u[x]), N, vs)
            for _ in range(m[j]):
                P = mul(P, add({unit(N, ('y', j)): 1.0}, u[('y', j)]), N, vs)
        out = add(out, P)
    return out


def deg(mu):
    return [abs(a) + 2 * b for a, b in zip(*mu)]


def w(mu, sig, S, s):
    return math.exp(s * sum(d * (sig + S[j]) for j, d in enumerate(deg(mu))))


def W(mu, k, lI, s):
    return math.exp(s * max([0.0] + [(lI[k] - lI[j]) / 2 for j, d in enumerate(deg(mu)) if d]))


def V(mu, k, lI, S, S0, s):
    return math.exp(s * max([-S0[k]] + [(lI[k] - lI[j]) / 2 - S[j] for j, d in enumerate(deg(mu)) if d]))


def normu(u, sig, S, lI, s):
    b = 0.0
    for (kind, k), ser in u.items():
        dx = 2 if kind == 'y' else 1
        b = max(b, math.exp(-s * dx * S[k]) * sum(W(mu, k, lI, s) * abs(c) ** s * w(mu, sig, S, s) for mu, c in ser.items()))
    return b


def normN(A, sig, S, S0, lI, s):
    return max(sum(V(mu, k, lI, S, S0, s) * abs(c) ** s * w(mu, sig, S, s) for mu, c in ser.items()) for (kind, k), ser in A.items())


def rmon(N, maxd):
    while True:
        l = [rng.choice([0, 0, 0, 1, -1]) for _ in range(N)]
        m = [rng.choice([0, 0, 0, 0, 1]) for _ in range(N)]
        d = sum(abs(a) + 2 * b for a, b in zip(l, m))
        if 1 <= d <= maxd:
            return (tuple(l), tuple(m))


def data(N, levels):
    """random increasing hhat, thresholds, actions with (C.5)"""
    hh = sorted(rng.uniform(0, 6) for _ in range(N))
    thr = sorted(rng.uniform(0, 6) for _ in range(levels))
    S = [[max(0.0, x - t) for x in hh] for t in thr]
    f = rng.uniform(1.0, 3.0)
    lI = [-2 * f * x + math.log(rng.uniform(0.5, 1.0)) for x in hh]
    return S, lI


def scale_series(ser, k, dx, target, sig, S, lI, s):
    """random coefficients such that the row of [u] is <= target (random shares)"""
    mus = list(ser)
    sh = [rng.random() for _ in mus]
    t = sum(sh)
    out = {}
    for mu, a in zip(mus, sh):
        val = target * a / t / (math.exp(-s * dx * S[k]) * W(mu, k, lI, s) * w(mu, sig, S, s))
        out[mu] = rng.choice([-1, 1]) * val ** (1 / s)
    return out


def ru(N, target, sig, S, lI, s):
    u = {}
    for kind in 'zby':
        for k in range(N):
            ser = {rmon(N, 3): 1.0 for _ in range(2)}
            u[(kind, k)] = scale_series(ser, k, 2 if kind == 'y' else 1, target, sig, S, lI, s)
    return u


def main():
    for s in (1.0, 0.5, 0.1, 0.02):
        worst_d = worst_7 = 0.0
        for trial in range(60):
            N = rng.choice([2, 3])
            S, lI = data(N, 4)
            vs = (1 - math.exp(-s)) ** (1 / s) * rng.uniform(0.1, 1)
            # (d)
            sig, delta = 0.5, rng.uniform(0.05, 0.5)
            lev = 1
            u = ru(N, 0.25 * s * delta * rng.uniform(0.01, 1), sig, S[lev], lI, s)
            A = {('z', k): {rmon(N, 4): rng.uniform(-1, 1) for _ in range(2)} for k in range(N)}
            D = {x: add(compose(ser, u, N, vs), ser, -1.0) for x, ser in A.items()}
            lhs = normN(D, sig, S[lev], S[0], lI, s)
            rhs = 4 / (s * delta) * normu(u, sig, S[lev], lI, s) * normN(A, sig + delta, S[lev], S[0], lI, s)
            worst_d = max(worst_d, lhs / rhs)
            # (C.7): two or three levels, widths 1 > ... ; A^{(n+1)} = u_n + A^{(n)} o (id+u_n), rescaled by rho^{|m|}
            sigs = [1.0, 0.85, 0.7, 0.55]
            A = {('z', k): {} for k in range(N)}
            bound = 0.0
            rho = 0.3
            for n in range(2):
                d = 0.15
                fn = 0.25 * s * d * rng.uniform(0.05, 1)
                u = ru(N, fn, sigs[n + 1], S[n], lI, s)
                B = {}
                for x, ser in A.items():
                    c = add(u[x], compose(ser, u, N, vs)) if ser else dict(u[x])
                    B[x] = {mu: v * rho ** sum(mu[1]) for mu, v in c.items()}
                A = B
                bound = 2 * fn + (1 + 4 * fn / (s * d)) * bound
                worst_7 = max(worst_7, normN(A, sigs[n + 1], S[n + 1], S[0], lI, s) / bound)
        print(f"s={s}: max lhs/rhs in Lemma C.2(d): {worst_d:.4f};  in the recursion (C.7): {worst_7:.4f}   (must be <= 1)")

    # Lambda_k
    bad = 0
    for _ in range(200000):
        k = rng.randint(1, 50)
        gam = [rng.randint(1, 60) for _ in range(rng.randint(1, 5))]
        nus = [[rng.randint(1, 200) for _ in range(rng.randint(1, 4))] for _ in gam]
        lhs = max(1, max(max(n) for n in nus) / k)
        rhs = max(1, max(gam) / k) * math.prod(max(1, max(n) / l) for l, n in zip(gam, nus))
        bad += lhs > rhs * (1 + 1e-12)
    print("Lambda_k submultiplicative: violations", bad, "of 200000")


main()

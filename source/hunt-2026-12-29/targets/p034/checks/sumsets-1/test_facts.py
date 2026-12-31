"""Tests of Fact 1, Fact 2, Fact 3 and of the identities in Steps 1, 2 of the proof of Theorem A.
Integers and residues are exact; the Fourier part is in double precision."""
import itertools, math, random
import numpy as np

random.seed(1)
rng = np.random.default_rng(1)


def qi_index(ys, mod=None):
    """largest |I| such that (y_i)_{i in I} has no relation with coefficients -1,0,1 (exact; tuples or ints)"""
    n = len(ys)
    best = 0

    def red(v):
        return v % mod if mod else v

    # depth first: keep the set of all signed sums of the chosen elements
    def rec(i, sums, size):
        nonlocal best
        best = max(best, size)
        if i == n or size + (n - i) <= best:
            return
        y = ys[i]
        if red(y) not in sums:           # adding y keeps the property iff y is not a signed sum (sums is symmetric)
            new = set(sums)
            for s in sums:
                new.add(red(s + y)); new.add(red(s - y))
            rec(i + 1, new, size + 1)
        rec(i + 1, sums, size)

    rec(0, {0}, 0)
    return best


def subset_sums(ys, mod=None):
    S = {0}
    for y in ys:
        S |= {((s + y) % mod if mod else s + y) for s in S}
    return S


def fact1(trials=4000):
    worst = 0
    for _ in range(trials):
        J = random.randint(1, 11)
        kind = random.randint(0, 3)
        if kind == 0:
            mod = None; ys = [random.randint(-6, 6) for _ in range(J)]
        elif kind == 1:
            mod = None; ys = [random.randint(-60, 60) for _ in range(J)]
        elif kind == 2:
            mod = random.choice([2, 3, 4, 6, 12, 30]); ys = [random.randrange(mod) for _ in range(J)]
        else:                           # Z^3 coded in Z with base 1000: small coordinates
            mod = None
            ys = [random.randint(-1, 1) + 1000 * random.randint(-1, 1) + 10 ** 6 * random.randint(-1, 1) for _ in range(J)]
        q = qi_index(ys, mod)
        cnt = len(subset_sums(ys, mod))
        bound = sum(math.comb(J, j) for j in range(q + 1))
        assert cnt <= bound, (ys, mod, q, cnt, bound)
        if q >= 1:
            assert bound <= (math.e * J / q) ** q + 1e-9
        worst = max(worst, cnt / bound)
    print("Fact 1: ok,", trials, "sequences; largest quotient count/bound =", worst)


def fact2(trials=60):
    worst = 0
    for _ in range(trials):
        eta = random.choice([1.0, 0.9, 0.7])
        c = eta ** 2 / 2
        size = random.randint(1, 9)
        R = random.choice([5, 10, 40])
        E = random.sample([x for x in range(-R, R + 1) if x], min(size, 2 * R))
        q = qi_index(E)
        S = {0}
        steps = 0
        while True:
            for y in E:
                S2 = S | {s + y for s in S}
                if len(S2) >= (1 + c) * len(S):
                    S = S2; steps += 1
                    break
            else:
                break
        U = 16 / c * math.log(2 / c)
        assert steps <= U * q
        assert len(S) <= (math.e * U) ** q
        for x in E:
            assert len(S & {s + x for s in S}) > (1 - c) * len(S)
        worst = max(worst, math.log(len(S)) / (q * math.log(math.e * U)))
    print("Fact 2: ok,", trials, "sets; largest log|S|/(q log(eU)) =", round(worst, 3))


def fact3(trials=400):
    worst = 0
    for _ in range(trials):
        N = random.choice([5, 8, 9, 12, 16, 17])
        kind = random.randint(0, 2)
        if kind == 0:
            p = rng.exponential(size=N) ** random.choice([1, 2, 4])
        elif kind == 1:
            p = np.exp(random.uniform(0, 6) * np.cos(2 * np.pi * np.arange(N) / N))
        else:
            p = np.zeros(N); p[rng.integers(N, size=random.randint(1, 3))] = 1; p = p + 0.01
        p = p / p.sum()                   # masses; density h = N p with respect to the uniform probability
        ph = np.abs(np.fft.fft(p))
        delta = random.uniform(0.05, 1)
        E = [k for k in range(1, N) if ph[k] > delta + 1e-12]
        q = qi_index(E, N)
        rhs = 2 * delta ** -4 * math.log((ph ** 4).sum())
        assert q <= rhs + 1e-9, (N, q, rhs)
        if rhs > 0:
            worst = max(worst, q / rhs)
    print("Fact 3: ok,", trials, "measures; largest q/bound =", round(worst, 4))


def steps12(trials=300):
    """sum |nu^|^4 = Z^-4 I_M with the quadruple x, x-u, x-w, x-w+u, and the Hoelder step"""
    for _ in range(trials):
        N = random.choice([6, 7, 8, 9, 12, 15])
        A = sorted(random.sample(range(1, N), random.randint(1, N - 1)))
        x = np.arange(N)
        ch = np.exp(2j * np.pi * np.outer(A, x) / N)
        M = rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))
        H = (M @ ch).real
        dens = np.exp(H) / np.exp(H).mean()
        nh = np.abs(np.fft.fft(dens) / N)
        X, UU, W = np.meshgrid(x, x, x, indexing="ij")
        I = np.exp(H[X] + H[(X - UU) % N] + H[(X - W) % N] + H[(X - W + UU) % N]).mean()
        lhs = (nh ** 4).sum()
        assert abs(lhs - I / np.exp(H).mean() ** 4) < 1e-9 * lhs
        d = random.uniform(1.6, 8)
        Xf = ch.real.sum(0) * d / len(A)
        k2 = random.uniform(0.01, 1)
        U2, W2 = np.meshgrid(x, x, indexing="ij")
        left = np.exp(k2 * (2 * Xf[U2] + 2 * Xf[(W2 - U2) % N] + Xf[W2] + Xf[(W2 - 2 * U2) % N])).mean()
        right = np.exp(6 * k2 * Xf).mean()
        assert left <= right * (1 + 1e-12)
        # [BE], Section 2.5: the other form of the fourth moment, with F(3 kappa^2) twice
        left2 = np.exp(k2 * (2 * Xf[U2] + 2 * Xf[W2] + Xf[(U2 + W2) % N] + Xf[(U2 - W2) % N])).mean()
        assert left2 <= np.exp(3 * k2 * Xf).mean() ** 2 * (1 + 1e-12)
    print("Steps 1, 2: identity and Hoelder / Young steps ok,", trials, "cases (groups Z/N, also with 2-torsion)")


fact1(); fact2(); fact3(); steps12()

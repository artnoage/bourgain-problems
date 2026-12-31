"""Section 4.1 (chain of subgroups) and Lemma 4.2 (layers) in small groups of composite exponent.

The weight 4*Omega*K makes the chain trivial (W_j = p_j W_{j-1}) in small groups. Therefore the same
argument is also tested with a general weight tau*K in place of 4*Omega*K; then (iii) reads
log|W_j/p_jW_{j-1}| <= (1/tau) log|W_j| and (4.2) reads log|W_{j+i}/q_iW_j| <= (i/tau) log|W_j|.
"""
import itertools
import math
import random

from abgroup import AbGroup, prime_factors

EPS = 1e-9


def densest(group, A):
    """A' = A cap U for a subgroup U with maximal |A cap U|/log|U|; then (1.1) holds for A'."""
    best = None
    for U in group.subgroups():
        if len(U) == 1:
            continue
        r = len(A & U) / math.log(len(U))
        if best is None or r > best[0] + EPS:
            best = (r, U)
    return A & best[1]


def check_density(group, A, W, K):
    return all(len(A & U) <= K * math.log(len(U)) + EPS for U in group.subgroups() if U <= W)


def chain(group, A, W, K, primes, tau, rng):
    """Returns the list W_0, W_1, ..., W_J = {0} for the weight tau*K (ties are broken at random)."""
    Ws = [W]
    j = 0
    while len(Ws[-1]) > 1:
        p = primes[j % len(primes)]
        j += 1
        prev = Ws[-1]
        low = group.scaled(p, prev)
        cand = [U for U in group.subgroups() if low <= U <= prev]
        val = [len(A & U) - tau * K * math.log(len(U) / len(low)) for U in cand]
        m = max(val)
        Ws.append(rng.choice([U for U, v in zip(cand, val) if v >= m - EPS]))
        if j > 400:
            return None
    return Ws


def check_chain(group, A, W, K, primes, tau, rng):
    Om = len(primes)
    Ws = chain(group, A, W, K, primes, tau, rng)
    if Ws is None:
        return None, 0
    J = len(Ws) - 1
    lg = lambda U: math.log(len(U))
    ok = True
    nontrivial = 0
    for j in range(1, J + 1):
        p = primes[(j - 1) % Om]
        low = group.scaled(p, Ws[j - 1])
        nontrivial += len(Ws[j]) > len(low)
        ok &= low <= Ws[j] <= Ws[j - 1]
        for U in group.subgroups():
            if Ws[j] <= U <= Ws[j - 1]:
                ok &= len(A & (U - Ws[j])) <= tau * K * (lg(U) - lg(Ws[j])) + EPS
        ok &= lg(Ws[j]) - lg(low) <= lg(Ws[j]) / tau + EPS
    for j in range(J + 1):
        q = 1
        for i in range(0, Om + 1):
            if i > 0:
                q *= primes[(j + i - 1) % Om]
            Wji = Ws[j + i] if j + i <= J else frozenset({0})
            qW = group.scaled(q, Ws[j])
            ok &= qW <= Wji
            ok &= lg(Wji) - lg(qW) <= (i / tau) * lg(Ws[j]) + EPS
    layers = [A & (Ws[j - 1] - Ws[j]) for j in range(1, J + 1)]
    ok &= sum(len(x) for x in layers) == len(A)
    for j in range(1, J + 1):
        ok &= len(layers[j - 1]) <= K * lg(Ws[j - 1]) + EPS
    if tau >= 4 * Om - EPS:
        ok &= sum(lg(Ws[j - 1]) for j in range(1, J + 1)) <= 4 / 3 * Om * lg(W) + EPS
        for j in range(1, J + 1):
            ok &= lg(Ws[j - 1]) <= 4.0 ** (-((j - 1) // Om)) * lg(W) + EPS
    return ok, nontrivial


def lemma42(group, A, W, Ws, s):
    """F_A(s) - (s^2 l/(2K) + (s/K) sum beta_j); must be <= 0."""
    ell = math.log(len(W))
    K = len(A) / ell
    vals = []
    for x in range(group.size):
        vals.append(sum(math.cos(group.char_value(a, x)) for a in A) / K)
    F = math.log(sum(math.exp(s * v) for v in vals) / group.size)
    q = 2 * s / K
    assert q <= 1 + EPS
    total = 0.0
    for j in range(1, len(Ws)):
        layer = sorted(A & (Ws[j - 1] - Ws[j]))
        base = sorted(Ws[j])
        for a in layer:
            others = [b for b in layer if b != a]
            for mask in range(1 << len(others)):
                T = [others[i] for i in range(len(others)) if mask >> i & 1]
                if a in group.span(T + base):
                    total += q ** len(T) * (1 - q) ** (len(others) - len(T))
    return F - (s * s * ell / (2 * K) + s / K * total)


def main():
    rng = random.Random(7)
    groups = [[4], [8], [16], [4, 2], [4, 4], [8, 2], [9], [9, 3], [27], [12], [12, 2], [6, 2], [36], [4, 2, 2],
              [8, 4], [2, 2, 2], [18], [6, 6], [4, 4, 2], [2, 2, 2, 2], [9, 9], [12, 6]]
    n_cases = bad = nontriv = 0
    for orders in groups:
        g = AbGroup(orders)
        for _ in range(12):
            A = frozenset(rng.sample(range(1, g.size), rng.randint(1, g.size - 1)))
            A = densest(g, A)
            W = g.span(A)
            K = len(A) / math.log(len(W))
            assert check_density(g, A, W, K)
            for N in (g.exponent, 2 * g.exponent, 6 * g.exponent):
                pr = prime_factors(N)
                rng.shuffle(pr)
                for tau in (4 * len(pr), 1.0, 1.4, 2.0, 3.0):
                    if tau < 1.0:
                        continue
                    res, nt = check_chain(g, A, W, K, pr, tau, rng)
                    if res is None:
                        continue  # with a small weight the chain need not reach {0}
                    n_cases += 1
                    nontriv += nt > 0
                    bad += not res
    print(f"chain (i)-(iv), (4.2)-(4.4): {n_cases} chains, {nontriv} of them with W_j != p_j W_(j-1) for some j, failures: {bad}")

    bad = cases = 0
    worst = -1e9
    for orders in [[4], [8], [4, 2], [4, 4], [8, 2], [9], [9, 3], [12], [12, 2], [6, 2], [4, 2, 2], [2, 2, 2], [36], [18]]:
        g = AbGroup(orders)
        for _ in range(8):
            A = frozenset(rng.sample(range(1, g.size), min(g.size - 1, rng.randint(1, 10))))
            W = g.span(A)
            ell = math.log(len(W))
            K = len(A) / ell
            pr = prime_factors(g.exponent)
            rng.shuffle(pr)
            Ws = chain(g, A, W, K, pr, rng.choice([1.4, 2.0, 4 * len(pr)]), rng)
            if Ws is None:
                continue
            for frac in (0.02, 0.1, 0.3, 0.5):
                d = lemma42(g, A, W, Ws, frac * K)
                cases += 1
                worst = max(worst, d)
                bad += d > 1e-10
    print(f"Lemma 4.2 (floating point): {cases} cases, failures: {bad}, largest left - right = {worst:.3e}")


if __name__ == "__main__":
    main()

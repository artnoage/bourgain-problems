"""Exact word probabilities of the Mirsky measure for n <= nmax (inclusion-exclusion over Mirsky's product formula),
   (i)  L(E) from the increments of  int log||M_w|| d nu_n  (independent of any sampling),
   (ii) exact total variation distance d_TV(P_{N,n}, nu_n) against n/log N  (Lemma 2.3),
   (iii) the identity behind the remark on (Ch), checked with exact rational arithmetic for small n, N.
Numerical evidence, not proof."""
import numpy as np, math, sys
from fractions import Fraction
from itertools import combinations, product

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20

def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def sqf(N):
    s = np.ones(N + 1, np.uint8); s[0] = 0
    for p in primes(int(N ** .5) + 1):
        s[p * p::p * p] = 0
    return s

PR = primes(3_000_000)

def tail_product(k, pmin):
    """prod_{p >= pmin} (1 - k/p^2)"""
    p = PR[PR >= pmin].astype(float)
    if k == 0: return 1.0
    # tail beyond 3e6 is about exp(-k/(3e6*log(3e6))) = 1 - O(k 2e-8)
    tail = math.exp(-k * 1.0 / (3e6 * math.log(3e6)))
    return float(np.exp(np.sum(np.log1p(-k / p ** 2)))) * tail

def mirsky(n):
    """array nu[S] , S bit mask of the positions of the ones"""
    size = 1 << n
    idx = np.arange(size, dtype=np.int64)
    f = np.ones(size)
    small = [int(p) for p in PR if p * p < n]
    pc = np.zeros(size, np.int64)
    for i in range(n): pc += (idx >> i) & 1
    for p in small:
        cnt = np.zeros(size, np.int64)
        for r in range(p * p):
            m = 0
            for i in range(r, n, p * p): m |= 1 << i
            if m: cnt += (idx & m) != 0
        f *= 1 - cnt / p ** 2
    pmin = int(PR[len(small)])
    tab = np.array([tail_product(k, pmin) for k in range(n + 1)])
    f *= tab[pc]
    # Moebius inversion over supersets: g(S) = sum_{S' >= S} (-1)^{|S'\S|} f(S')
    g = f.reshape([2] * n)
    for ax in range(n):
        a0 = np.take(g, 0, axis=ax); a1 = np.take(g, 1, axis=ax)
        g = np.stack([a0 - a1, a1], axis=ax)
    return g.reshape(-1)

def lognorms(n, lam, E):
    """log ||M_w(E)|| for all words, bit i of the mask = letter i+1, V = lam*bit"""
    size = 1 << n
    idx = np.arange(size, dtype=np.int64)
    a = np.ones(size); b = np.zeros(size); c = np.zeros(size); d = np.ones(size)
    out = []
    for i in range(n):
        v = lam * ((idx >> i) & 1)
        a, b, c, d = (E - v) * a - c, (E - v) * b - d, a, b
        t = a * a + b * b + c * c + d * d
        out.append(0.5 * np.log((t + np.sqrt(np.maximum(t * t - 4, 0))) / 2))
    return out

if __name__ == "__main__":
    n = NMAX
    nu = mirsky(n)
    print("n =", n, " sum of nu =", nu.sum(), " min =", nu.min(), " P(eta=1) =", nu[(np.arange(1 << n) & 1) == 1].sum(), " 6/pi^2 =", 6 / math.pi ** 2)
    for E in (0.5, 1.3, -1.7, 2.6):
        logs = lognorms(n, 1.0, E)
        m = [float((nu * l).sum()) for l in logs]
        inc = [m[i] - m[i - 1] for i in range(1, n)]
        print(f"E={E}: (1/n) int log||M_w|| at n={n}: {m[-1]/n:.5f};  last increments:", " ".join(f"{x:.5f}" for x in inc[-8:]), f"; mean of the last 8: {np.mean(inc[-8:]):.5f}")
    # total variation
    print("exact total variation distance d_TV(P_{N,n},nu_n) and its ratio to n/log N")
    for N in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
        s = sqf(N + 30).astype(np.int64)
        row = []
        for nn in (2, 5, 10, 15, min(n, 20)):
            code = np.zeros(N, np.int64)
            for i in range(nn): code |= s[1 + i: 1 + i + N] << i
            P = np.bincount(code, minlength=1 << nn) / N
            q = nu
            q = nu.reshape(1 << (n - nn), 1 << nn).sum(axis=0) if nn < n else nu
            tv = 0.5 * np.abs(P - q).sum()
            row.append(f"n={nn}: {tv:.2e} ({tv/(nn/math.log(N)):.1e})")
        print(" N=%.0e " % N, "; ".join(row))
    # the identity behind (Ch): exact
    def mob(N):
        mu = [1] * (N + 1); comp = [False] * (N + 1)
        for p in range(2, N + 1):
            if comp[p]: continue
            for m_ in range(p, N + 1, p):
                if m_ > p: comp[m_] = True
                mu[m_] = -mu[m_]
            for m_ in range(p * p, N + 1, p * p): mu[m_] = 0
        return mu
    mu = mob(400)
    for nn, N in ((1, 50), (2, 97), (3, 200), (4, 300)):
        words = {}
        etaw = {}
        for x in range(N):
            w = tuple(mu[x + i] for i in range(1, nn + 1)); words[w] = words.get(w, 0) + 1
            e = tuple(abs(t) for t in w); etaw[e] = etaw.get(e, 0) + 1
        corr = {}
        idx = range(1, nn + 1)
        for r in range(nn + 1):
            for T in combinations(idx, r):
                rest = [i for i in idx if i not in T]
                for r2 in range(len(rest) + 1):
                    for T2 in combinations(rest, r2):
                        tot = 0
                        for x in range(N):
                            q = 1
                            for i in T: q *= mu[x + i]
                            for i in T2: q *= mu[x + i] ** 2
                            tot += q
                        corr[(frozenset(T), frozenset(T2))] = Fraction(tot, N)
        ok = True; total = Fraction(0)
        mx = max(abs(v) for (T, T2), v in corr.items() if T)
        for w in product((-1, 0, 1), repeat=nn):
            S = [i for i in idx if w[i - 1] != 0]; Sc = [i for i in idx if w[i - 1] == 0]
            val = Fraction(0)
            for r in range(len(S) + 1):
                for T in combinations(S, r):
                    sg = 1
                    for i in T: sg *= w[i - 1]
                    for r2 in range(len(Sc) + 1):
                        for U in combinations(Sc, r2):
                            Sp = set(S) | set(U)
                            val += sg * (-1) ** r2 * corr[(frozenset(T), frozenset(Sp - set(T)))]
            val /= 2 ** len(S)
            ok &= val == Fraction(words.get(w, 0), N)
            total += abs(Fraction(words.get(w, 0), N) - Fraction(etaw.get(tuple(abs(t) for t in w), 0), N * 2 ** len(S)))
        print(f"(Ch) identity n={nn}, N={N}: exact = {ok};  sum_w|...| = {float(total):.4f} <= 4^n max = {float(4**nn*mx):.4f}")

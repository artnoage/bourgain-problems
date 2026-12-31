"""Sanity checks for the audit of NOTE-LAYERED-SETS.md (auditor 3).

Evidence only, no part of a proof.  Needs numpy.  Deterministic (fixed seeds).
Characters of F_2^r are coded as integers, chi_h(u) = (-1)^{popcount(h & u)}.
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(20261231)


def popcount(a):
    a = np.asarray(a, dtype=np.uint64)
    c = np.zeros(a.shape, dtype=np.int64)
    while np.any(a):
        c += (a & np.uint64(1)).astype(np.int64)
        a = a >> np.uint64(1)
    return c


def rank2(vs):
    basis = []
    for v in vs:
        v = int(v)
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def random_independent(r, d):
    """d independent vectors of F_2^r, uniformly at random."""
    out = []
    while len(out) < d:
        v = int(rng.integers(1, 1 << r))
        if rank2(out + [v]) == len(out) + 1:
            out.append(v)
    return out


def fwht(a):
    """Walsh-Hadamard transform, normalised: gives the Fourier coefficients."""
    a = a.astype(float).copy()
    n = a.size
    h = 1
    while h < n:
        a = a.reshape(-1, 2 * h)
        x, y = a[:, :h].copy(), a[:, h:].copy()
        a[:, :h], a[:, h:] = x + y, x - y
        a = a.reshape(-1)
        h *= 2
    return a / n


# ---------------------------------------------------------------- check 1
print("CHECK 1: coefficients of sin S over F_2 (second proof, part A)")
for d in range(1, 11):
    u = np.arange(1 << d)
    chars = np.array([1 - 2 * (popcount(u & (1 << j)) % 2) for j in range(d)])
    eps = rng.choice([-1, 1], size=d)
    S = (eps[:, None] * chars).sum(0) / math.sqrt(d)
    c = fwht(np.sin(S))
    al = 1 / math.sqrt(d)
    kap = math.sqrt(d) * math.sin(al) * math.cos(al) ** (d - 1)
    err = 0.0
    ok = True
    for B in range(1 << d):
        nB = bin(B).count("1")
        if nB % 2 == 0:
            pred = 0.0
        else:
            sg = (-1) ** ((nB - 1) // 2) * np.prod([eps[j] for j in range(d) if B >> j & 1])
            pred = sg * math.sin(al) ** nB * math.cos(al) ** (d - nB)
        err = max(err, abs(pred - c[B]))
        ok &= abs(c[B]) <= d ** (-nB / 2) + 1e-12
    print(f"  d={d:2d}  max error of formula {err:.1e}  |coeff| <= d^(-|B|/2): {ok}  kappa_d={kap:.4f}")
print("  min kappa_d for d <= 10^5:",
      round(min(math.sqrt(d) * math.sin(1 / math.sqrt(d)) * math.cos(1 / math.sqrt(d)) ** (d - 1)
                for d in range(1, 100001)), 5), "(claimed >= 1/2)")

# ---------------------------------------------------------------- check 2
print("CHECK 2: Lemma 2.2 (b) for independent letters of order q (exact enumeration)")
for q, dmax in ((2, 14), (3, 9), (4, 8), (5, 7)):
    roots = np.exp(2j * np.pi * np.arange(q) / q)
    lo, hi4 = 9.0, 0.0
    for d in range(1, dmax + 1):
        for trial in range(4):
            e = np.exp(2j * np.pi * rng.random(d))
            S = np.zeros(1, dtype=complex)
            for j in range(d):
                S = (S[:, None] + e[j] * roots[None, :]).reshape(-1)
            a = np.abs(S) / math.sqrt(d)
            lo = min(lo, float(np.minimum(a, a * a).mean()))
            hi4 = max(hi4, float((a ** 4).mean()))
    print(f"  q={q}: min of int min(|S|,|S|^2) = {lo:.4f} (>= 1/4), max of int |S|^4 = {hi4:.4f} (<= 3)")

# ---------------------------------------------------------------- check 3
print("CHECK 3: number of solutions h1+h2+g1+g2=u (ordered) over F_2, two independent sets with a planted overlap")
for d in (8, 16, 32, 64):
    for frac in (0.0, 0.25, 0.5, 1.0):
        t = int(frac * d)
        # H = {e_1..e_d};  H' = v + (first t of H) together with new independent letters
        H = [1 << j for j in range(d)]
        v = 1 << d
        Hp = [v ^ H[j] for j in range(t)] + [1 << (d + 1 + j) for j in range(d - t)]
        cnt = {}
        A = {}
        for x, y in itertools.permutations(H, 2):
            A[x ^ y] = A.get(x ^ y, 0) + 1
        for x, y in itertools.permutations(Hp, 2):
            cnt[x ^ y] = cnt.get(x ^ y, 0) + 1
        # maximum over u of sum_w A(w) C(u+w); it is enough to look at u in supp A + supp C
        best = sum(A.get(w, 0) * c for w, c in cnt.items())
        if d <= 16:
            tot = {}
            for w, c in cnt.items():
                for w2, a2 in A.items():
                    tot[w ^ w2] = tot.get(w ^ w2, 0) + a2 * c
            best = max(tot.values())
        print(f"  d={d:3d} overlap/d={frac:4.2f}: max_u r(u)/d^2 = {best / d ** 2:.4f}", "" if d <= 16 else "(u=0 only)")

# ---------------------------------------------------------------- check 4
print("CHECK 4: the mechanism of E1 over F_2: m free letters, W=F_2^r, fibres with d independent elements,")
print("         nu = prod(1+(1/2) x sin S_x), random signs; M = max |nu^(chi)|, chi != 0;  R = int p dnu / ||p||")
m = 8
for r, L in ((16, 16 * math.log(2) / 8),):
    u = np.arange(1 << r)
    par = np.array([bin(i).count("1") & 1 for i in range(1 << r)], dtype=np.int8)
    for kind in ("different", "equal", "nested"):
        for d in (2, 4, 8, 15):
            if kind == "different":
                fib = [random_independent(r, d) for _ in range(m)]
            elif kind == "equal":
                f = random_independent(r, d)
                fib = [f] * m
            else:
                # half of the elements common to all fibres
                f = random_independent(r, d)
                fib = []
                for _ in range(m):
                    g = f[: d // 2]
                    while len(g) < d:
                        v = int(rng.integers(1, 1 << r))
                        if rank2(g + [v]) == len(g) + 1:
                            g = g + [v]
                    fib.append(g)
            S = np.zeros((m, 1 << r))
            for x in range(m):
                for h in fib[x]:
                    S[x] += rng.choice([-1, 1]) * (1 - 2 * par[u & h])
            S /= math.sqrt(d)
            normp = math.sqrt(d) * np.abs(S).sum(0).max()
            sn = np.sin(S)
            M = 0.0
            for J in range(1, 1 << m):
                idx = [x for x in range(m) if J >> x & 1]
                c = fwht(np.prod(sn[idx], axis=0)) * 2.0 ** (-len(idx))
                M = max(M, float(np.abs(c).max()))
            integral = 0.5 * math.sqrt(d) * sum(float((S[x] * sn[x]).mean()) for x in range(m))
            print(f"  L={L:.2f} {kind:9s} d={d:2d}: M={M:.4f}  R={integral / normp:.4f}"
                  f"  ||p||/(sqrt(d) m)={normp / (math.sqrt(d) * m):.3f}  (bound (3L+4)^(1/2)={math.sqrt(3 * L + 4):.3f})")

# ---------------------------------------------------------------- check 5
print("CHECK 5: independent sets: two-level structures satisfy m (k-1) <= dim W (so E1 holds with K = 1 + L/log 2)")
bad = 0
tests = 0
for _ in range(400):
    n = int(rng.integers(6, 15))
    size = int(rng.integers(4, n + 1))
    Lam = random_independent(n, size)
    dimW = int(rng.integers(1, n - 1))
    # W spanned by random differences of elements of Lam and random vectors: many rich cosets
    gens = []
    while rank2(gens) < dimW:
        if rng.random() < 0.8 and size >= 2:
            a, b = rng.choice(size, 2, replace=False)
            gens.append(Lam[a] ^ Lam[b])
        else:
            gens.append(int(rng.integers(1, 1 << n)))
    W = {0}
    for g in gens:
        W |= {w ^ g for w in W}
    seen = {}
    for lam in Lam:
        key = min(lam ^ w for w in W)
        seen[key] = seen.get(key, 0) + 1
    dw = int(round(math.log2(len(W))))
    for k in range(2, size + 1):
        rich = [key for key, c in seen.items() if c >= k and key not in W and 0 != key]
        # largest subset independent modulo W
        mm = rank2(gens + rich) - dw
        tests += 1
        bad += mm * (k - 1) > dw
print(f"  {tests} tests, {bad} violations")

# ---------------------------------------------------------------- check 6
print("CHECK 6: constants of Section 5")
for L in (1, 2.5, 10, 1000):
    A = 4 * math.sqrt(L + 4)
    cs = 1 / (32 * A)
    print(f"  L={L}: c_* = {cs:.6f}, 1/(128 sqrt(L+4)) = {1 / (128 * math.sqrt(L + 4)):.6f},"
          f" c_*(4/3)A = {cs * 4 * A / 3:.6f} (1/24 = {1 / 24:.6f} < 1/16)")
print(f"  5 e^(-4) = {5 * math.exp(-4):.4f} <= 1/4;  e/8 = {math.e / 8:.4f} < 1/e = {1 / math.e:.4f}")

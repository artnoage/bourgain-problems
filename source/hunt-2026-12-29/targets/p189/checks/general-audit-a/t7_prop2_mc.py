r"""Sanity check of Proposition 2 (not a proof): empirical distribution of min |sum k_i E_i| over 0<|k|_1<=m with centres in the inner half.
Compares P(min <= kappa) with a linear law in kappa; looks for anomalies (systematic near resonances)."""
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(11)

def kvectors(n, m):
    out = set()
    vecs = [()]
    # multisets of signed units without cancellation
    res = []
    def rec(start, left, cur):
        if cur:
            res.append(tuple(cur))
        if left == 0: return
        for i in range(start, n):
            for s in range(1, left + 1):
                for sg in (1, -1):
                    rec(i + 1, left - s, cur + [(i, sg * s)])
    rec(0, m, [])
    # k and -k give the same modulus: keep the first nonzero entry positive
    return [r for r in res if r[0][1] > 0]

def run(D, R, B, m, S):
    box = list(itertools.product(range(-R, R + 1), repeat=D)); N = len(box)
    A = np.array([[1.0 if sum(abs(a - b) for a, b in zip(x, y)) == 1 else 0.0 for y in box] for x in box])
    P = np.array(box)
    mins = []
    cache = {}
    for s in range(S):
        V = rng.uniform(-B, B, N)
        w, U = np.linalg.eigh(A + np.diag(V))
        c = P[np.argmax(np.abs(U), axis=0)]
        ins = np.where(np.max(np.abs(c), axis=1) <= R / 2)[0]
        n = len(ins)
        if n not in cache:
            ks = kvectors(n, m)
            K = np.zeros((len(ks), n), dtype=np.float64)
            for a, r in enumerate(ks):
                for i, v in r: K[a, i] = v
            cache[n] = K
        mins.append(np.min(np.abs(cache[n] @ w[ins])))
    mins = np.sort(mins)
    q = [np.quantile(mins, p) for p in (0.02, 0.05, 0.1, 0.2)]
    print(f"D={D} R={R} N={N} B={B} m={m}: #k~{len(next(iter(cache.values())))}; quantiles 2%,5%,10%,20% of min: " + ", ".join(f"{x:.2e}" for x in q) + f"; ratios to 2%: " + ", ".join(f"{x/q[0]:.2f}" for x in q), flush=True)

run(1, 8, 2.0, 2, 20000)
run(1, 8, 2.0, 3, 6000)
run(1, 8, 2.0, 4, 3000)
run(1, 12, 2.0, 4, 600)
run(1, 8, 0.5, 4, 3000)
run(2, 2, 6.0, 3, 5000)
run(2, 3, 6.0, 4, 1000)

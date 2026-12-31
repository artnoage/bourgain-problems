"""More sanity checks for the audit of NOTE-TILDE-PROBLEM (not proofs)."""
import itertools
import math

import numpy as np

rng = np.random.default_rng(31122026)


def fwht(a):
    a = np.array(a, dtype=np.float64)
    n = a.size
    h = 1
    while h < n:
        a = a.reshape(-1, 2, h)
        a = np.stack((a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]), axis=1).reshape(-1)
        h *= 2
    return a


print("F'. Gibbs measure exp(beta p)/Z on F_2^m, p=sum eps_g g, A random of size D m, beta=0.4 sqrt(m/n)")
for m in (16, 20, 22):
    N = 2 ** m
    for D in (2, 8, 32, 128):
        n = D * m
        A = rng.choice(np.arange(1, N), size=n, replace=False)
        c = np.zeros(N)
        c[A] = rng.choice([-1.0, 1.0], size=n)
        P = fwht(c)
        w = np.exp(0.4 * math.sqrt(m / n) * P)
        w /= w.sum()
        s = np.abs(fwht(w))
        val = (w @ P) / np.abs(P).max()
        onA = s[A].max()
        s[A] = 0
        s[0] = 0
        print(f"   m={m} D={D:4d}: int p dsigma/||p||={val:.3f}  max on A={onA:.3f}  max off A={s.max():.3f}"
              f"   (tanh beta={math.tanh(0.4 * math.sqrt(m / n)):.3f})")

print("H. subspace U=F_2^d: Riesz product nu=prod(1+eta b), p=(f-mean f)/(1+|mean f|), f=sign(density-1): int p dnu")
for eta in (0.5, 0.25):
    row = []
    for d in (4, 16, 64, 256, 1024):
        k = np.arange(d + 1)
        lg = np.array([math.lgamma(d + 1) - math.lgamma(i + 1) - math.lgamma(d - i + 1) for i in k])
        haar = np.exp(lg - d * math.log(2))
        dens = np.exp((d - k) * math.log(1 + eta) + k * math.log(1 - eta))
        nu = np.exp(lg - d * math.log(2) + (d - k) * math.log(1 + eta) + k * math.log(1 - eta))
        f = np.sign(dens - 1)
        mf = f @ haar
        p = (f - mf) / (1 + abs(mf))
        row.append(f"d={d}: {p @ nu:.3f}")
    print(f"   eta={eta} (all nontrivial coefficients of nu <= eta): " + "  ".join(row))

print("I. Lemma 3, exact Sidon constants (real coefficients) of small sets in F_2^d against 8 D^2 and 4(pi D/2)^4")
from scipy.optimize import linprog  # noqa: E402


def rank2(v):
    v = list(v)
    r = 0
    while v:
        x = v.pop()
        if x:
            r += 1
            b = x & -x
            v = [y ^ x if y & b else y for y in v]
    return r


def sidon_real(A, d):
    N = 2 ** d
    M = np.array([[1 - 2 * (bin(a & h).count("1") & 1) for a in A] for h in range(N)], dtype=float)
    best = 0.0
    n = len(A)
    for eps in itertools.product((1, -1), repeat=n - 1):
        e = np.array((1,) + eps, dtype=float)
        # maximise sum e_g c_g subject to |sum c_g g| <= 1; the maximum over all sign patterns is the constant
        r = linprog(-e, A_ub=np.r_[M, -M], b_ub=np.ones(2 * N), bounds=[(None, None)] * n, method="highs")
        best = max(best, -r.fun)
    return best


for d, n in ((2, 3), (3, 4), (3, 7), (4, 8), (4, 10)):
    A = rng.choice(np.arange(1, 2 ** d), size=n, replace=False).tolist()
    D = max(len(B) / rank2(B) for k in range(1, n + 1) for B in itertools.combinations(A, k))
    S = sidon_real(A, d)
    print(f"   F_2^{d}, |A|={n}: D={D:.3f}, Sidon constant (real)={S:.4f}, 8D^2={8 * D * D:.1f}, 4(pi D/2)^4={4 * (math.pi * D / 2) ** 4:.1f}")

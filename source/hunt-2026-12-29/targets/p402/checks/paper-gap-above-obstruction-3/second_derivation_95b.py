"""Checks for the second derivation of Lemma 9.5(b) (exponent one, no Lojasiewicz, no ball).

(i)  exact: for isotropic a, b (in B), b, b' (in B), c, e (in B1)
       [a^b, a^c] = B(a,b) a^c - B(a,c) a^b,
       [b^c, b'^e] = B(c,b') b^e - B(b,b') c^e + B(c,e) b'^b - B(b,e) b'^c.
(ii) numerically: max_{X in L^2 B1, |X|=1} dist(X, V) / eps for V = perturbation of a space with the two invariances; eps = max of the three hypotheses.
"""
from fractions import Fraction as Fr
import random
import numpy as np
from section9_tests import gram, vv, wedge, br, orth, null, nB, span_wedge, vec, unvec

random.seed(3)
rng = np.random.default_rng(3)


def exact(d, trials):
    G = gram(d, Fr(1))
    B = lambda a, b: a.dot(G).dot(b)
    ok = True
    for _ in range(trials):
        a, b, bb, c, e = [Fr(random.randint(1, 4)) * random.choice([1, -1]) * vv(tuple(Fr(random.randint(-9, 9), random.randint(1, 5)) for _ in range(d)), Fr(1)) for _ in range(5)]
        ok &= bool(np.all(br(wedge(a, b), wedge(a, c), G) == B(a, b) * wedge(a, c) - B(a, c) * wedge(a, b)))
        ok &= bool(np.all(br(wedge(b, c), wedge(bb, e), G) == B(c, bb) * wedge(b, e) - B(b, bb) * wedge(c, e) + B(c, e) * wedge(bb, b) - B(b, e) * wedge(bb, c)))
    return ok


def iota(QB, V, G):
    n = G.shape[0]
    m = 0.0
    basis = orth(span_wedge(QB, QB))
    # ad(X) restricted to V, followed by the projection to the complement; maximum over X, om by alternating maximisation (lower bound) and HS bound
    M = np.array([[vec(br(unvec(basis[:, i], n), unvec(V[:, j], n), G)) for j in range(V.shape[1])] for i in range(basis.shape[1])])
    M = M - np.einsum('ijk,kl,ml->ijm', M, V, V)
    return np.sqrt((M ** 2).sum())


def dist_space(A, V):
    R = A - V @ (V.T @ A)
    return np.linalg.svd(R, compute_uv=False)[0]


def numeric(d, p, trials):
    G = gram(d)
    n = d + 2
    worst = {}
    for _ in range(trials):
        nu_t = 10.0 ** rng.uniform(-1.5, 0)
        def sphere():
            A = rng.normal(size=(n, p + 2))
            x = rng.normal(size=d)
            A[:, 0] = vv(x) + nu_t * rng.normal(size=n)
            return orth(A)
        QB = sphere()
        # B1 shares a part with B, so that B + B1 is often not the whole space
        k = int(rng.integers(0, p + 2))
        A1 = np.hstack([QB @ rng.normal(size=(p + 2, k)), rng.normal(size=(n, p + 2 - k))])
        QB1 = orth(A1)
        nu = min(nB(QB, G), nB(QB1, G))
        if nu < 1e-3:
            continue
        S = orth(np.hstack([QB, QB1]))
        gens = [span_wedge(S, S)]
        P = null(S.T @ G)
        if P.shape[1] and rng.integers(0, 2):
            gens.append(span_wedge(S, P[:, :1]))
        V0 = orth(np.hstack(gens))
        if V0.shape[1] == n * (n - 1) // 2:
            continue
        delta = 10.0 ** rng.uniform(-9, -7)
        V = orth(V0 + delta * rng.normal(size=V0.shape))
        eps = max(iota(QB, V, G), iota(QB1, V, G), dist_space(orth(span_wedge(QB, QB)), V))
        r = dist_space(orth(span_wedge(QB1, QB1)), V) / eps
        key = int(np.floor(-np.log10(nu)))
        worst[key] = max(worst.get(key, 0), r)
    return {k: float(f"{v:.3g}") for k, v in sorted(worst.items())}


if __name__ == "__main__":
    for d in (2, 3, 5):
        print(f"d={d}: identities (exact):", exact(d, 200))
    for d, p in ((3, 1), (4, 2), (5, 2), (7, 2)):
        print(f"d={d}, p={p}: max of dist(L^2 B1, V)/eps, sorted by floor(-log10 min(n(B),n(B1))):", numeric(d, p, 300))

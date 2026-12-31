"""Illustration for the remark "(NP) alone does not give pure point spectrum for a.e. t".
U = sum of indicator functions of disjoint progressions s_l + 2^{b_l} Z (values 0,1).  B(U) = {E : |tr M_period(E)| < 2}.
(1) for U = 0 the sets B(U_b), U_b = 1_{2^b Z}, cover more and more of (-2,2) when several b are used;
(2) the same one level deeper, starting from U = 1_{8Z};
(3) density of q-periodic windows of a node with three levels (condition (NP)).
Evidence only; the proof is in Section 6.3 of the report."""
import numpy as np

E = np.linspace(-2, 2, 2_000_001)[1:-1] + 1e-9

def trace_bands(word, E):
    """|tr| < 2 for the product over the word, with renormalisation"""
    a = np.ones_like(E); b = np.zeros_like(E); c = np.zeros_like(E); d = np.ones_like(E); S = np.zeros_like(E)
    for i, v in enumerate(word):
        t = E - v
        a, b, c, d = t * a - c, t * b - d, a, b
        if i % 32 == 31 or i == len(word) - 1:
            r = np.maximum(np.maximum(abs(a), abs(b)), np.maximum(abs(c), abs(d)))
            a, b, c, d = a / r, b / r, c / r, d / r; S += np.log(r)
    return np.log(np.abs(a + d) + 1e-300) + S < np.log(2)

def node(levels):
    """levels = list of (b, s); word of length 2^{max b}, sites 1..D"""
    D = 1 << max(b for b, _ in levels); w = np.zeros(D + 1, int)
    for b, s in levels:
        assert not w[np.arange(s % (1 << b) or (1 << b), D + 1, 1 << b)].any()
        w[np.arange(s % (1 << b) or (1 << b), D + 1, 1 << b)] = 1
    return w[1:]

if __name__ == "__main__":
    cov = np.zeros(len(E), bool)
    print("(1) U = 0, U_b = 1_{2^b Z}:")
    for b in range(4, 12):
        m = trace_bands(node([(b, 0)]), E); cov |= m
        print(f"   b={b:2d}: |B(U_b)|/4 = {m.mean():.4f}   union so far: {cov.mean():.4f}")
    base = trace_bands(node([(3, 0)]), E)
    print(f"(2) U = 1_{{8Z}}: |B(U) cap (-2,2)|/4 = {base.mean():.4f}")
    cov = np.zeros(len(E), bool)
    for b in range(7, 13):
        m = trace_bands(node([(3, 0), (b, 1)]), E) & base; cov |= m
        print(f"   second level b={b:2d}: part of B(U) covered: {m.sum()/base.sum():.4f}   union so far: {cov.sum()/base.sum():.4f}")
    w = node([(3, 0), (7, 1), (12, 2)]); D = len(w)
    ww = np.concatenate([w, w, w])
    print("(3) node with exponents 3, 7, 12: density of the x for which U has period q on (x,x+h+q]")
    for q in (1, 2, 4, 8, 16, 24):
        eq = (ww[q:] == ww[:-q]).astype(np.int64); cs = np.concatenate([[0], np.cumsum(eq)])
        print(f"   q={q:2d}: " + "  ".join(f"h={h}: {np.mean(cs[h:h+D]-cs[:D]==h):.4f}" for h in (8, 32, 128, 512, 2048, 4096)))

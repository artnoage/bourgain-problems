"""Illustration for Proposition G, Step 1 (NOT a proof).

Discrete model of the form
    int int_0^1 s_k(y) f(z + sigma_{k-1}(y)) g(z) h(z - y) dy dz
with n cells of length 1/n in y.  sigma_{k-1} takes V = 2^{k-1} values t; every level set Y_t has measure 1/V.
Exact discretisation: for functions f, g, h that are constant on cells the form is n^{-1/2} * S,
    S = sum_{i,j} s(j) F(i+j+t_j) G(i+j) H(i),    F, G, H unit vectors in l^2.
Upper bound of the text (up to the error from (G4)): max_t |Y_t|^{1/2} = V^{-1/2}.
Lower bounds for the supremum are found by alternating maximisation.
Compared are independent random signs s and a periodic sign pattern.
"""
import numpy as np

rng = np.random.default_rng(3)


def sup_form(s, t, N, iters=60, starts=6):
    n = len(s)
    j = np.arange(n)
    best = 0.0
    for st in range(starts):
        if st == 0:                      # the natural competitor: g = delta, f spread over the V points z0 + t
            G = np.zeros(N); G[N // 2] = 1
            F = np.zeros(N)
            for v in np.unique(t):
                F[(N // 2 + v) % N] = 1
            F /= np.linalg.norm(F)
        else:
            F = rng.normal(size=N); F /= np.linalg.norm(F)
            G = rng.normal(size=N); G /= np.linalg.norm(G)
        val = 0
        for _ in range(iters):
            # H(i) = sum_j s_j F(i+j+t_j) G(i+j)
            H = np.zeros(N)
            for jj in range(n):
                H += s[jj] * np.roll(F, -(jj + t[jj])) * np.roll(G, -jj)
            val = np.linalg.norm(H); H /= val
            # G(m) = sum_j s_j F(m+t_j) H(m-j)
            Gn = np.zeros(N)
            for jj in range(n):
                Gn += s[jj] * np.roll(F, -t[jj]) * np.roll(H, jj)
            G = Gn / np.linalg.norm(Gn)
            Fn = np.zeros(N)
            for jj in range(n):          # F(m) with m = i+j+t_j
                Fn += s[jj] * np.roll(G, t[jj]) * np.roll(H, jj + t[jj])
            F = Fn / np.linalg.norm(Fn)
        best = max(best, val)
    return best / np.sqrt(n)


n, N = 256, 1024
for V in (1, 2, 4, 8, 16):
    # level sets of sigma_{k-1}: random assignment of coarse cells (8 fine cells each) to the V values;
    # the values t are distinct multiples of 3 cells and more, as (G2) demands
    vals = np.array([7 * v * (v + 1) // 2 + 7 * v for v in range(V)])
    coarse = rng.permutation(np.repeat(np.arange(V), n // 8 // V))
    t = np.repeat(vals[coarse], 8)
    s_rand = rng.choice([-1.0, 1.0], size=n)
    s_per = np.where(np.arange(n) % 2 == 0, 1.0, -1.0)
    print(f"V={V:2d}: V^(-1/2)={V**-0.5:.3f}   random signs: sup >= {sup_form(s_rand, t, N, iters=25, starts=4):.3f}"
          f"   periodic signs: sup >= {sup_form(s_per, t, N, iters=25, starts=4):.3f}")

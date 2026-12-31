r"""Test of the remark "Lemma 1 holds with B = 2":  for q in C_{A-A} the power q^t is in C_{tA-tA}; the second proof of
Lemma 1 for the set tA gives  ||q||_inf <= (3 |2tA-tA| / |tA|)^(1/(2t)) max_i |q(g_i)|  for suitable k = 4|2tA-tA|^2 points,
and by (5.2) |2tA-tA| <= (2t)^(D^5) D^2 |A|, so the constant tends to 1 for t -> infinity.  Test, not a proof."""
import math
from fractions import Fraction

import numpy as np

from test_lemma1 import Grp, multi, polys, sumset

rng = np.random.default_rng(3)


def main():
    worst = 0.0
    n = 0
    for mods, As in (((211,), [[(0,), (1,)], [(i,) for i in range(4)], [(0,), (1,), (3,)]]),
                     ((3, 3, 3, 3), [[(0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0), (0, 1, 0, 0)]]),
                     ((2,) * 7, [[(0,) * 7, (1,) + (0,) * 6, (0, 1) + (0,) * 5]])):
        G = Grp(mods)
        for A in As:
            D = Fraction(len(sumset(G, A, A)), len(A))
            H = sorted(multi(G, A, 1, 1))
            XH = G.chars(H)
            for t in (1, 2, 3):
                At = multi(G, A, t, 0)
                S = sorted(multi(G, A, 2 * t, t))
                assert len(S) <= (2 * t) ** float(D ** 5) * D ** 2 * len(A)
                N = len(S)
                k = min(4 * N * N, 20000)
                XS = G.chars(S)
                for _ in range(50):
                    g = rng.integers(0, G.size, size=k)
                    M = XS[g].T @ np.conj(XS[g]) / k
                    if np.linalg.norm(M - np.eye(N), 2) <= 0.5:
                        break
                else:
                    raise SystemExit("no good points found")
                const = (3 * N / len(At)) ** (1 / (2 * t))
                for c in polys(G, H, A, 30):
                    q = np.abs(XH @ c)
                    assert q.max() <= const * q[g].max() * (1 + 1e-9)
                    worst = max(worst, q.max() / (const * q[g].max()))
                    n += 1
    print(f"powers: {n} cases with t = 1, 2, 3, no violation; largest ratio {worst:.3f}")
    for D in (1, 2, 3):
        t = 1
        while (math.log(3) + D ** 5 * math.log(2 * t) + 2 * math.log(D)) / (2 * t) > math.log(2):
            t += 1
        print(f"  D = {D}: the constant (3 (2t)^(D^5) D^2)^(1/(2t)) is <= 2 from t = {t} on")


if __name__ == "__main__":
    main()

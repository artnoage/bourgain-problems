"""Proposition 7.3: classes (A), (B), the cost of the events and the final count.  Exact rational arithmetic; everything is derived again from the definitions.

lambda_m f_m = alpha^(2-k_m), Phi = prod f_m^w, lambda_m = alpha^(2-y_m)  =>
Phi (lambda_j f_j)^(-q') = alpha^( w sum y - 2 q' + h_j ),  h_j = q' k_j - w sum k_m.
"""
from fractions import Fraction as F
import random

random.seed(1)


def params(n, cV, c3, Cbar=1000):
    q0 = F(n - 1, n - 2)
    xi = cV / (100 * n)
    ew = min(xi / (4 * n), c3 / Cbar, F(1, 100 * n))
    eta = ew / 10 ** 6
    qp = q0 - eta ** 4
    w = (1 - ew) / (n - 2)
    return q0, xi, ew, eta, qp, w


for n in (4, 5, 6, 7, 12):
    for cV in (F(1, 11), F(1, 1000)):
        for c3 in (F(1, 100), F(1, 10 ** 5)):
            q0, xi, ew, eta, qp, w = params(n, cV, c3)
            top = F(3, 2) + 10 * n * eta            # k_m <= y_m + O(eta) <= 3/2 + O(eta)
            assert ew <= qp - (n - 1) * w <= F(3, 2) * ew and w >= F(1, n)

            # exact maxima, using that h_j is linear: extreme configurations
            # (A1) k_min = k in [-1, top - xi], k_max >= k + xi, the others >= k
            hA1 = max(qp * k - w * ((n - 2) * k + k + xi) for k in (F(-1), top - xi))
            # (A2) k_min <= -1, all others >= k_min  (h is increasing in k_min: slope q' - (n-1) w > 0)
            hA2 = qp * F(-1) - w * (n - 1) * F(-1)
            # (B) k_max - k_min < xi, k_min > -1, j = i arbitrary
            hB = max(qp * k - w * (k + (n - 2) * (k - xi)) for k in (F(-1), top))
            assert hA1 <= -ew and hA2 <= -ew and hB <= 3 * ew + F(3, 2) * xi

            # random check against the definition
            worstA = worstB = F(-100)
            for _ in range(3000):
                base = F(random.randint(-3000, 1500), 1000)
                spread = random.choice([xi, xi / 2, 3 * xi, F(1, 3), F(1)])
                k = [min(top, base + spread * F(random.randint(0, 1000), 1000)) for _ in range(n - 1)]
                kmin, kmax = min(k), max(k)
                if kmax - kmin >= xi or kmin <= -1:
                    worstA = max(worstA, qp * kmin - w * sum(k))
                else:
                    worstB = max(worstB, max(qp * kj - w * sum(k) for kj in k))
            assert worstA <= -ew and worstB <= 3 * ew + F(3, 2) * xi

            # costs relative to alpha^(w sum y)|U'| : 2(q0-q') comes from E <= alpha^(2 q0 + O(eta^2))|U'|
            loss = 2 * (q0 - qp) + 100 * eta
            costA = -ew + loss
            cost_small_h = 3 * ew + F(3, 2) * xi - (qp - 1) * cV / 7 + loss
            cost_large_h = 3 * ew + F(3, 2) * xi - cV / 5 + loss
            assert max(costA, cost_small_h, cost_large_h) <= -ew / 2
            assert cost_small_h <= -ew and cost_large_h <= -ew

            # comparison with Omega_R: A = alpha^(1-k/2), k in (-1-xi, 3/2+O(eta)]
            Amin, Amax = 1 - top / 2, 1 - (F(-1) - xi) / 2
            assert Amin >= F(1, 5) and Amax <= 2
            # upper: cV/7 + (2 - k_i) <= (2+cV)(1-k/2) - margin,  k <= k_i < k+xi
            up = max(cV / 7 + (2 - k) - (2 + cV) * (1 - k / 2) for k in (F(-1) - xi, top))
            # lower: 2 - k_m >= (2-cV)(1-k/2) + margin with k_m <= k + 2 xi
            lo = max((2 - cV) * (1 - k / 2) - (2 - k - 2 * xi) for k in (F(-1) - xi, top))
            assert up < 0 and lo < 0
            assert up <= -F(1, 20) * cV and lo <= -F(1, 10) * cV
            print(n, float(cV), float(c3), "hA1/ew=%.3f hA2/ew=%.3f hB/ew=%.1f" % (hA1 / ew, hA2 / ew, hB / ew),
                  "costs/ew: %.2f %.2f %.2f" % (costA / ew, cost_small_h / ew, cost_large_h / ew),
                  "Omega_R margins/cV: %.3f %.3f" % (up / cV, lo / cV))

print("\nFinal count (exact): w sum y <= c + 10 eta, y_j >= c/q' - 10 eta for all j, 0 <= c <= q0+1/10")
for n in (4, 5, 6, 7, 12, 40):
    q0, xi, ew, eta, qp, w = params(n, F(1, 1000), F(1, 1000))
    # for fixed c the maximum of y_1 is attained when all other y_j are minimal; the value is linear in c
    best = None
    for c in (F(0), q0 + F(1, 10)):
        y1 = (c + 10 * eta) / w - (n - 2) * (c / qp - 10 * eta)
        val = qp * y1 - c
        best = max(best, (val, y1)) if best else (val, y1)
    print(n, "max(q' y_m - c) / eps_w = %.4f" % float(best[0] / ew), " y_1 = %.4f" % float(best[1]),
          " (q0+0.1)/q' = %.4f" % float((q0 + F(1, 10)) / qp))
    assert best[0] <= (n + 3) * ew * F(3, 2) and best[1] < F(3, 2) and (q0 + F(1, 10)) / qp <= F(5, 4)
print("all assertions passed")

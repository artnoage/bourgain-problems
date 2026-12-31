"""Exact check of the inequalities between the exponents of 2.2, Proposition 5 and 2.3 (rational arithmetic)."""
from fractions import Fraction as Fr

bad = 0
n = 0
for d in range(2, 9):
    dp = 1 if d == 2 else d                      # |det_E(a)| = |det a_0|^dp * prod |a_j|
    for J in range(1, 21):
        for kap in (Fr(1, 10 ** 6), Fr(1, 100), Fr(1, 2), Fr(99, 100)):
            for fe in (Fr(1, 1000), Fr(1, 3), Fr(99, 100)):
                eE = fe * kap                    # epsilon_E < kappa
                eb = eE / (8 * d * d * J)
                e2 = eE * kap / (16 * d * d * J)
                th = eE * kap / (2 ** (d + 4) * d * d * J)
                t0 = eE / (2 * d)                # |det(y_0+x_0)| <= M^(-t0)
                t1 = eE / (2 * J)                # |y_j+x_j| <= M^(-t1)
                rho0 = t0 / d                    # rho = C M^(-rho0)
                tests = [
                    t0 * dp + J * t1 <= eE,      # if all factors are larger, det_E is larger than M^(-eps_E)
                    eb < rho0 < 1, eb < t1 < 1,  # both rho lie in [M^-1, M^-eps_b] for large M
                    eb * kap <= eE, e2 <= eE,    # condition (iii)
                    e2 - t1 * kap <= -eE * kap / (4 * J),
                    e2 - rho0 * kap < -eE * kap / (4 * d * d),
                    (eE * kap / (4 * d * d)) / 2 ** d > th,
                    eE * kap / (4 * J) > th,
                    th < eE * kap,
                ]
                n += len(tests)
                bad += tests.count(False)

# exponents e(n,m) of Lemma 4: e(0,m) <= 2^(-J-1), e(n,1) = 2^(n-J-1), e(n,m+1) = 2 e(n-1,m)
for J in range(0, 12):
    for D in (2, 9, 16):
        e = {(0, m): Fr(1, 2 ** (J + 1)) * (Fr(1, 10) ** (D + 1 - m)) for m in range(1, D + 2)}
        for k in range(1, J + 1):
            e[k, 1] = Fr(2 ** k, 2 ** (J + 1))
            for m in range(1, D + k + 1):
                e[k, m + 1] = 2 * e[k - 1, m]    # KeyError if the range of the induction hypothesis were too small
        n += len(e)
        bad += sum(not (0 < v <= Fr(2 ** k, 2 ** (J + 1)) <= Fr(1, 2)) for (k, m), v in e.items())
        assert max(m for (k, m) in e if k == J) == D + J + 1

s = f"inequalities tested: {n}, violated: {bad}"
print(s)
open("constants_test.txt", "w").write(s + "\n")

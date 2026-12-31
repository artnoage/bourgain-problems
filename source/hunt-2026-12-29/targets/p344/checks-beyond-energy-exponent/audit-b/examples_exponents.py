"""Examples for Theorem 4.1 (rank n-1), Lemma 4.3(a), Proposition 3.3 (Case 1), Propositions 7.1 and 7.3.
Exact exponents (powers of alpha; r = alpha^(-tau)); all waves m = 1..n-1 have the same size at every point.

Family 1.  Exponential sums whose labels form a lattice with spacing sigma in the directions e_j, j != m, j <= n-1, and
           spacing sigma^kappa (0 <= kappa <= 1) in the direction e_n.   kappa = 0: constant in the direction e_n
           (n-1 waves in R^(n-1)),  kappa = 1: all caps focus at one point of R^n.
   alpha^2 = number of labels = sigma^-(n-2+kappa) ;  density of the focusing set = sigma^(n-2) sigma^kappa sigma^2 ;
   |U| = density,  E = average of |F|^2 = 1 (per unit volume).
Family 2.  Focusing only in d of the directions e_1..e_(n-1) (labels constant in the other ones), kappa as above.
"""
from fractions import Fraction as F

for n in (4, 5, 6, 7, 8):
    q0 = F(n - 1, n - 2)
    print("n =", n, " 2q0 = %s = %.4f,  2(n+1)/(n-1) = %.4f" % (2 * q0, float(2 * q0), 2 * (n + 1) / (n - 1)))
    worst = None
    for kap in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        N = n - 2 + kap                                   # alpha^2 = sigma^(-N)
        ratio = 2 * (N + 2) / N                           # log_alpha (E/|U|)
        margin = ratio - 2 * q0
        worst = min(worst, margin) if worst is not None else margin
        assert margin > 0
        # scales r = alpha^-tau, 0 <= tau <= tau_s = 2/N  (sigma = alpha^(-2/N))
        out = []
        for frac in (F(1, 4), F(1, 2), F(1)):
            tau = frac * 2 / N
            # height of the mean at scale r: number of slabs in direction j is r^-1; in the direction e_n min(r^-1, sigma^-kappa)
            Mn = min(tau, kap * 2 / N)
            x = (n - 2) * tau + Mn
            c = (n - 1) * tau + Mn                        # density of U in a ball of radius 1/r
            # Lemma 4.3(a) without the hypothesis E <= alpha^(2 q0)|U| :  c + q'(2-x) <= log(E/|U|)
            assert c + q0 * (2 - x) <= ratio
            # Case 1 of Prop. 3.3 (no events in the direction e_n)  c >= (n-1)/(n-2) x :
            flow = c - q0 * x
            out.append((float(tau), float(x), float(c), float(flow)))
            if kap == 0:
                assert flow == 0                          # sharp, and x = c/q0: "almost extremal at all scales"
            else:
                assert flow < 0                           # events in the direction e_n are necessary here
        print("  kappa=%-4s log(E/|U|)=%.4f  margin over 2q0 = %-7s" % (kap, float(ratio), margin), " (tau,x,c,c-q0 x):", out)
    print("  smallest margin:", worst, " formula 2(n-3)/((n-1)(n-2)) =", F(2 * (n - 3), (n - 1) * (n - 2)))
    assert worst == F(2 * (n - 3), (n - 1) * (n - 2))
    # Proposition 7.1 in the same family: at R = alpha^-tau, tau <= kappa 2/N, |M_R*u_i| ~ A^2, A^2 = alpha^(2-x) on the 1/R-neighbourhood
    for kap in (F(1, 2), F(1)):
        N = n - 2 + kap
        ratio = 2 * (N + 2) / N
        for frac in (F(0), F(1, 4), F(1, 2), F(3, 4)):
            tau = frac * kap * 2 / N
            x = (n - 1) * tau
            c = n * tau
            lgA = (2 - x) / 2                             # log_alpha A
            lhs = q0 * (2 - x) - (ratio - c)              # log_alpha of int_{Omega_R} Sigma^(q'-2)|M_R*u|^2 / E  (upper bound)
            assert lhs < 0
            gain = -lhs / lgA
            assert gain > 0
            if frac == 0:
                print("  Prop 7.1, kappa=%s, R=1: LHS/E <= A^(-%.4f)" % (kap, float(gain)))
    # Family 2: focusing in d-1 spatial directions among e_1..e_(n-1) for every wave plus kappa in direction e_n
    for d in range(2, n):
        for kap in (F(0), F(1, 2), F(1)):
            N = d - 1 + kap
            if N == 0:
                continue
            assert 2 * (N + 2) / N > 2 * q0
print("n = 3: margin 2(n-3)/((n-1)(n-2)) = 0, i.e. Theorem 4.1 would be false for n = 3 (focusing at one point).")
print("all assertions passed")

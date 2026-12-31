# Exact check of (5.8): does "by definition of Lambda_n^c" give both estimates?
# If j is not in Lambda_n^c then a_j < 2^{-(1.2+g)m} <j>^{-q}, and J_j <= 2.1 a_j by (5.7).
#   far mode (<j> <= Y_n):  J_j/u_n(<j>) <= 2.1 * 2^{-g m}, since u_n(w) >= 2^{-1.2m} w^{-q}
#   spectator (<i> > Y_n):  J_i/(p_{n,i}/2) <= 4.2 * 2^{-(0.3+g)m} <i>^{-q/2}
from fractions import Fraction as F
q = 10**8; g = F(1, 10**4)
bad = 0; n = 0
# log2(4.2) < 2.1  because 4.2^10 < 2^21
assert F(42, 10)**10 < 2**21
for m in [1, 2, 3, 5, 6, 7, 10, 100, 10**4, 10**8]:
    for w_log2_lower in [F(1)]:            # <i> >= 2, so log2<i> >= 1 (spectators satisfy <i> > Y_n >= 1)
        expo = F(21, 10) - (F(3, 10) + g)*m - F(q, 2)*w_log2_lower
        n += 1
        if expo > 0: bad += 1
print("spectator estimate from the definition of Lambda_n^c alone: cases", n, "failures", bad)

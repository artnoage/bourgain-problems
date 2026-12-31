"""Exact check of the ranges in Section 0, 8.1, 8.4 and in the sheet text (integers and fractions)."""
from fractions import Fraction as F
from math import ceil, floor

t = lambda d: max(0, (d - 2) // 3)          # new threshold
told = lambda d: max(0, (d - 3) // 2)       # threshold of [O], [X]

print("d      :", *range(1, 16))
print("t_d new:", *[t(d) for d in range(1, 16)])
print("t_d old:", *[told(d) for d in range(1, 16)])

for d in range(5, 2001):
    p = -(-(d - 1) // 3)
    assert p - 1 == (d - 2) // 3 and p >= 2 and 3 * p - 1 <= d <= 3 * p + 1
    # the only case in which the numbers agree
    assert (t(d) == told(d)) == (d in (5, 6, 8))
    assert t(d) <= told(d)
    # three mutually orthogonal (q+1)-dimensional subspaces of R^{d+1} exist iff q <= t_d
    for q in range(0, d):
        assert (3 * (q + 1) <= d + 1) == (q <= t(d))
    # Theorem Y: exponents alpha_{p-1}; old theorems: alpha_{told}
    assert p - 1 <= told(d)
    # Corollary 2: t_d < delta <= floor((d-1)/2) is a non-empty range below d/2
    assert t(d) < (d - 1) // 2 and F((d - 1) // 2) < F(d, 2)
assert [d for d in range(3, 60) if t(d) == told(d)] == [3, 4, 5, 6, 8]

# examples in Section 0 and in the sheet text: d -> new interval (t_d, told(d)]
assert (t(7), told(7)) == (1, 2)
assert (t(9), told(9)) == (2, 3) and (t(10), told(10)) == (2, 3)
assert (t(11), told(11)) == (3, 4) and (t(13), told(13)) == (3, 5)
assert [d for d in range(5, 9) if t(d) == 1] == [5, 6, 7]      # "for example d=5,6,7 and delta <= 1"

# Corollary 4: delta <= floor((q-2)/3)  =>  q >= 3 ceil(delta) + 2, for all delta > 0 (delta in 1/12 Z is enough,
# because both sides only change at integers)
for q in range(1, 200):
    for num in range(1, 12 * 40):
        dl = F(num, 12)
        assert (dl <= (q - 2) // 3) == (q >= 3 * ceil(dl) + 2)
# the old bound: delta <= floor((q-3)/2) <=> q >= 2 ceil(delta)+3
        assert (dl <= (q - 3) // 2) == (q >= 2 * ceil(dl) + 3)

# Corollary 3: the cases q' <= 3 & D <= 3, q' <= 4 & D >= 4, q' >= 5 exhaust all pairs q' <= D; t is monotone;
# delta >= q'/2 - 1/4 implies delta >= floor((q'-1)/2) + 1/4; for q' >= 5 t_{q'} = ceil((q'-1)/3) - 1 >= 1
for D in range(1, 60):
    for q in range(1, D + 1):
        assert (q <= 3 and D <= 3) or (q <= 4 and D >= 4) or q >= 5
for q in range(1, 400):
    assert t(q) <= t(q + 1)
    assert F(q, 2) - F(1, 4) >= (q - 1) // 2 + F(1, 4)
    if q >= 5:
        assert t(q) == -(-(q - 1) // 3) - 1 >= 1
        assert t(q) + 0 < F(q, 2) - F(1, 4)      # the middle range is not empty
print("all range statements hold (exact)")

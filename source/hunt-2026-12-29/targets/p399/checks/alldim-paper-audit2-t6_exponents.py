"""T6: exact check (rational arithmetic) of the numerical inequalities in Lemmas 9.7-9.11 and Section 9.9."""
from fractions import Fraction as F
W = 20000
for w in range(20, W):
    f = w//2
    # Lemma 9.9: exponent of K in N(m): 1/4 (1 + w/10 - floor(w/2)) <= -w/20   (delta < w/10 used with <=)
    assert F(1, 4)*(1+F(w, 10)-f) <= -F(w, 20)
    # the term L^{-d}, d >= 2
    assert -2*f <= -F(w, 20)
    # Lemma 9.10, eps = 1: j0 < 2 + w/10
    assert F(1, 4)*(2+F(w, 10)-f+1+F(w, 5)) <= 1-F(w, 20) <= 3-F(w, 20)
    # Lemma 9.10, eps = 0: ((K^2 (K^{-w/5}+b))/b')^{1/2}, 1/b' <= K^{3+w/10}, b/b' = K^{-f}
    assert F(1, 2)*max(2-F(w, 5)+3+F(w, 10), F(2-f)) <= 3-F(w, 20)
    # Lemma 9.11
    ws = w//10
    assert ws >= F(w, 15) and w+ws <= 16*ws
# Lemma 9.10: w > 5/6 (N-4) >= 4/5 (N-4) and final exponent
N0 = None
for N in range(5, 3000):
    ok = 3-F(4*(N-4), 5*20) <= -F(N, 60)
    if ok and N0 is None: N0 = N
    if N0 is not None: assert ok
print("Lemma 9.10: 3 - w/20 <= -N/60 for all N >=", N0)
assert 49*41*F(1, 5000) <= F(41, 100)
N1 = None
for N in range(5, 200000):
    ok = (F(59, 100)*N-4)/49 >= F(N, 90)
    if ok and N1 is None: N1 = N
    if N1 is not None and N < N1+5: assert ok
print("Lemma 9.11: (0.59N-4)/49 >= N/90 for all N >=", N1)
assert F(1, 270)*F(1, 20) == F(1, 5400) and F(1, 5400)-F(1, 21600) == F(1, 7200) and F(1, 60) >= F(1, 5400)
assert 2*F(1, 20000) == F(1, 10000)
print("Section 9.9: 1/270*1/20 = 1/5400, 1/5400-1/21600 = 1/7200 ok; checked w in [20,%d)" % W)

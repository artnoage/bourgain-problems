"""Interface checks (statements of other parts on which Section 7 rests).

1. Lemma 3.2(b): the cancellation, and kappa_max <= 2 n eps_6 by an exact worst case.
2. Proposition 6.2: the mean value of the exponents p_m + q_m and condition (3.10), symbolically for n = 4,5,6,7.
3. Lemma 5.2: condition (3.10) in Case 2, symbolically.
"""
import sympy as sp
from fractions import Fraction as F

ew, n = sp.symbols("ew n", positive=True)
ea = ew / 2
eb = (n - 1) * ew / (2 - ew)
w = (1 - ew) / (n - 2)
w1 = w - (1 - ea) * eb / (n - 1)
print("Lemma 3.2: w' - (w - ew/2) =", sp.simplify(w1 - (w - ew / 2)),
      ";  (1-ea)(1-eb) - (n-2) w' =", sp.simplify((1 - ea) * (1 - eb) - (n - 2) * w1))

# worst case of kappa_max subject to w' sigma <= eps6 + (1-ea)(1-eb) kappa_j, kappa_j = min: all others equal kappa_j
for N in (4, 5, 6, 10):
    for e in (F(1, 100), F(1, 10 ** 6)):
        wv = (1 - e) / (N - 2) - e / 2
        assert wv >= F(1, 2 * N)
        for kj in (F(-5), F(0), F(7)):
            # sigma >= kmax + (n-2) kj ; (n-2) w' = (1-ea)(1-eb)  =>  w' kmax <= eps6
            coef = (1 - e / 2) * (1 - (N - 1) * e / (2 - e)) - (N - 2) * wv
            assert coef == 0
        assert 1 / wv <= 2 * N
print("Lemma 3.2(b): kappa_max <= eps6/w' <= 2 n eps6  OK for n = 4,5,6,10")

# ---- Proposition 6.2
for N in (4, 5, 6, 7):
    idx = list(range(1, N))            # the n-1 indices m != l ; index 1 plays the role of i (pruned wave)
    q0 = sp.Rational(N - 1, N - 2)
    xa = sp.symbols("xa1:%d" % N)
    xb = sp.symbols("xb1:%d" % N)
    M = sp.symbols("M1:%d" % N, positive=True)
    kap = sp.symbols("k1:%d" % N)
    c_a, G, kc, vp, d1 = sp.symbols("c_a G kappa_c varpi d1c3")
    wt = sp.Rational(1, N - 2)         # eta -> 0
    pq = []
    for m in range(N - 1):
        if m == 0:
            gam = 2
            xbm = xb[0] - vp           # x_i^b = x^b - varpi
            cost = -M[0] + kc + 2 * vp + (2 - q0) * (2 - xb[0])
        else:
            gam = q0
            xbm = xb[m]
            cost = -(q0 - 1) * M[m]
        pq.append(-wt * sum(kap) + gam * kap[m] - gam * (2 - xbm) + cost)
    mean = sp.expand(sum(pq) / (N - 1))
    # kappa-coefficients must be >= 0
    ck = [sp.simplify(mean.coeff(k)) for k in kap]
    assert all(c >= 0 for c in ck), ck
    rhs = wt * (sum(xb) - vp - sum(xa) - d1) + c_a
    diff = sp.expand(rhs - (mean.subs({k: 0 for k in kap}) + 2 * q0))
    Gl = sum(xa) - (N - 2) * c_a
    # claim: diff = -G_l/(n-2) + sum M/((n-1)(n-2)) + (2-q0)/(n-1) M_i - C(kc+varpi+d1)
    claim = -Gl / (N - 2) + sum(M) / ((N - 1) * (N - 2)) + (2 - q0) / (N - 1) * M[0]
    r = sp.expand(diff - claim)
    assert not (r.free_symbols - {kc, vp, d1}), r
    surplus = sp.simplify((claim.subs({m: G for m in M}) + Gl / (N - 2)) - G / (N - 2))
    print("n=%d: kappa coefficients %s ; (3.10) surplus with M_ml = G_l : %s ; error terms: %s" % (N, ck, surplus, r))
    assert sp.simplify(surplus - (2 - q0) / (N - 1) * G) == 0

# ---- Lemma 5.2, (3.10) in Case 2
qp, xA, xB, ca, Kp, q00 = sp.symbols("qp xA xB ca Kplus q0")
lhs = (2 - qp) * (xB - xA) - qp * (2 - xB) - (qp - 1) * Kp + 2 * q00
print("Lemma 5.2: rhs - lhs =", sp.expand(2 * (xB - xA) + ca - lhs), " (= (q'-1)K^+ - (q' x^a - c^a) - 2(q0-q'))")
assert sp.expand(2 * (xB - xA) + ca - lhs - ((qp - 1) * Kp - (qp * xA - ca) - 2 * (q00 - qp))) == 0
print("all assertions passed")

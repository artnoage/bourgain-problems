"""Numbers of Section 2 (exact rationals or interval arithmetic) and random tests of Lemma 2.3.
Every assertion quotes the place of the .tex."""
from fractions import Fraction as F
from mpmath import iv, mp, mpf
import numpy as np
iv.dps = 40
I = lambda x: iv.mpf(x)
def le(a, b, name):
    a, b = iv.mpf(a), iv.mpf(b)
    ok = a.b <= b.a
    print(("ok   " if ok else "FAIL ") + name, " lhs<=", mp.nstr(mpf(a.b), 8), " rhs>=", mp.nstr(mpf(b.a), 8))
    assert ok
def lt(a, b, name):
    a, b = iv.mpf(a), iv.mpf(b)
    ok = a.b < b.a
    print(("ok   " if ok else "FAIL ") + name, " lhs<=", mp.nstr(mpf(a.b), 8), " rhs>=", mp.nstr(mpf(b.a), 8))
    assert ok
sq = iv.sqrt
# (D2)
assert F(4, 3) + F(1, 4) + F(1, 3) == F(23, 12)
le(sq(I(23) / 12), "1.385", "(D2) |v_i| <= 1.385")
# delta_*
le(13 * iv.exp(iv.log(I("1e-8")) / 3), "0.029", "delta_* <= 0.029")
# metric
le("0.98", sq(I("0.98")), "(2.9) lower"); le(sq(I("1.02")), "1.02", "(2.9) upper")
# a_i, mu_i
le("0.979", sq(I("0.98")) - I("0.01"), "a_i lower"); le(sq(I("1.02")) + I("0.01"), "1.02", "a_i upper")
le("0.70", I("0.979") / I("1.385"), "mu_i lower")
# (2.10)
le(I("1.02") / I("0.99"), "1.04", "(2.10) factor")
# (2.11)
assert 6*F(1,1000)==F(6,1000)   # (2.11): 6 K La u <= 6 K_c La u <= 0.006
# Vshift
le(101 * I("0.005") ** 2, "0.003", "(2.12) second")
# Lemma 2.3(a)
G, chi = I("0.006"), I(2)
le(I("0.99") * G + I("0.07") * chi, "0.146", "eta"); le(I("0.8") * I("0.146"), "0.117", "tau")
le(I("1.02") + I("0.51") * I("0.117"), "1.25", "1.02 tau+0.51 tau^2 <= 1.25 tau")
le(-I("0.0979") + I("0.51") / 50 + I("0.07"), "0", "coefficient of chi")
le("0.039", I("0.1") + I("0.056") - (I("0.792") * I("0.006") + I("0.056") * 2), "final coefficient of chi")
# Lemma 2.3(b)
le(I("1.01") / I("0.979"), "1.04", "(b) coefficient of G"); le("0.24", I("0.492") * I("0.5") / I("1.02"), "(b) coefficient of beta^2")
le(1 / (4 * I("0.24")), "1.05", "(b) sin^2")
assert F(495,1000)-F(3,1000)==F(492,1000)
# barrier
le("0.4", 1 - iv.cos(I(1)), "1-cos t >= 0.4 t^2")

le(I(2) / 10 + I(1) / 60, "0.25", "|a|,|b| <= 1/4")
le("0.009", I("0.15") / 16, "(2.16) second case")
le("0.15", 1 - iv.sin(I(1)), "(2.16) x>=1, x<=pi"); le("0.15", 1 - 1 / iv.pi, "(2.16) x>=pi")
le("0.15", I(1) / 6 - I(1) / 120, "(2.16) x<=1")
le(sq(I(6000)), "80", "sqrt 6000"); le(1 / I("0.0006"), "1700", "1/0.0006")
le(iv.exp(iv.log(I(1700)) / 4), "7", "1700^(1/4)")
assert F(15,100)*F(4,1000)==F(6,10000)
# Lemma 2.5
le(2 * (2 / I("0.99") + 3 * I("1.01")), "25", "Lemma 2.5 factor")
le(I(1) / 6 + I(8) / 3, "3", "Lemma 2.5 potential")
K = I(3)
le(sq(K) * (1 / (20 * K)) * sq(I("1e-3") / K) + sq(K) / 10 * I("1e-8") / K, "0.01", "|tau| (K=3, decreasing in K)")
le(25 * (1 + I(1) / 100), "25.3", "E_+ on G")
# Lemma 2.6
le(2 * I("25.3"), "51", "excess"); le(8 * I(51) / I("0.495"), "825", "M^3"); le(iv.exp(iv.log(I(825)) / 3), "9.4", "M")
le(sq(I(5)) + 2 * (sq(I(2)) + sq(I(3))), "9", "d_X V")
le("0.5", I("0.69") - I("0.029") - I("0.01"), "dz/dsigma")
# chain
c1 = I(1) / I(160) ** 4; c2 = c1 / 10 ** 4
assert 25 * 5000 ** 2 == 625000000
assert F(100,5000)==F(1,50)
gain = 1 / I(625000000); loss = I("0.21") * I("1e-9")
lt(loss, gain, "gain > loss per bad index")
lt(gain * c1 * c2 ** 2, c2 / 50, "gain < half of first term")
assert F(105,100)/5==F(21,100)
le(3, iv.pi / I("1.02"), "sigma_1 lower")
le(sq(I("1.02")), "1.01", "|P| <= 1.01")
print("all numbers of Section 2 hold")

# ---------------- random test of Lemma 2.3 (2 to 6 degrees of freedom) ----------------
rng = np.random.default_rng(1)
worst_a, worst_b, tight_a, tight_b = np.inf, np.inf, np.inf, np.inf
for trial in range(4000):
    n = rng.integers(2, 7)
    # h = |P|^2/2 + sum a_l cos(k_l.P+f_l) with sum |a|(1+|k|+|k|^2) <= 1/210;
    L = 3
    k = rng.normal(size=(L, n)) * rng.choice([0.3, 1, 3]); f = rng.uniform(0, 2 * np.pi, L); a = rng.normal(size=L)
    kn = np.linalg.norm(k, axis=1); a *= (1 / 210) / np.sum(np.abs(a) * np.maximum(1, np.maximum(kn, kn ** 2)))
    G0 = 0.0055 * rng.choice([1, 0.3, 0.01, 0.0]) * rng.uniform(0.2, 1)
    q = rng.normal(size=n); qn = np.linalg.norm(q); s = rng.uniform(0, 0.09); fq = rng.uniform(0, 2 * np.pi)
    # V = G0 (1+ s sin(q.P+fq)) with G0 s|q| <= 0.0099 sqrt(G0(1-s))
    if G0 > 0: q *= 0.0099 * np.sqrt((1 - s) / G0) / max(s, 1e-9) / qn
    if np.linalg.norm(q) > 3: q *= 3 / np.linalg.norm(q)          # second derivatives of V stay small
    h = lambda P: 0.5 * P @ P + a @ np.cos(k @ P + f)
    dh = lambda P: P - (a * np.sin(k @ P + f)) @ k
    V = lambda P: G0 * (1 + s * np.sin(q @ P + fq)); dV = lambda P: G0 * s * np.cos(q @ P + fq) * q
    def support(v, withV):      # maximal point of P.v on {h - V <= 1/2}
        P = v / np.linalg.norm(v); lam = 1.0
        for it in range(200):
            g = dh(P) - (dV(P) if withV else 0); val = h(P) - (V(P) if withV else 0) - 0.5
            H = np.eye(n) - (k.T * (a * np.cos(k @ P + f))) @ k + ((G0 * s * np.sin(q @ P + fq)) * np.outer(q, q) if withV else 0)
            A = np.zeros((n + 1, n + 1)); A[:n, :n] = H; A[:n, n] = -v; A[n, :n] = g
            r = np.concatenate([g - lam * v, [val]]); d = np.linalg.solve(A, -r)
            P = P + d[:n]; lam += d[n]
            if np.linalg.norm(d) < 1e-14: break
        assert np.linalg.norm(r) < 1e-10 and lam > 0
        return P
    vi = rng.normal(size=n); vi /= np.linalg.norm(vi)
    Pi = support(vi, False); G = V(Pi)
    ang = rng.choice([1e-3, 1e-2, 0.1, 1, np.pi]) * rng.uniform(0, 1)
    w = rng.normal(size=n); w -= (w @ vi) * vi; w /= np.linalg.norm(w)
    v = np.cos(ang) * vi + np.sin(ang) * w
    Lv = support(v, True) @ v; D = Lv - Pi @ v
    lower = (1 - np.cos(ang)) + G; upper = np.sin(ang) ** 2 + G
    if lower > 1e-9:
        tight_a = min(tight_a, D / lower)
        assert D >= lower / 50 - 1e-13
    if np.cos(ang) >= 0.5 and upper > 1e-9:
        tight_b = min(tight_b, upper / D)
        assert D <= 2 * upper + 1e-13
print("Lemma 2.3: 4000 random tests, 2..6 degrees of freedom; min of [L-P_i.v]/[(1-cos)+G] = %.4f (needed 0.02); max of [L-P_i.v]/[sin^2+G] = %.4f (allowed 2)" % (tight_a, 1 / tight_b))

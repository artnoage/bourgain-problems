"""Further tests.
 A. free system in Z/1001 with a nontrivial Gamma_0 (uses test_theorem2.check_system)
 B. second derivation: push-forward of positive definite functions with support in D,
    and the direct map Gamma' -> Gamma with only one factor kappa^ (gives C in place of C^3)
 C. Remark 1: the sequence y_1 = 1, y_{j+1} = M y_j + j
 D. Corollary 1: the lacunary example |y_{j+1}| >= (2r+2)|y_j| (brute force)
 E. digits: minimal weight representations have digits < q (Relation to [N], blocks)
 F. (not my part) Remark 2: Y_t is quasi-independent for t = 1,2,3
"""
import itertools
import numpy as np
from test_theorem1 import Grp
from test_theorem2 import check_system

rng = np.random.default_rng(3)

print("A.", end=" ")
G0 = [(91 * i,) for i in range(11)]
check_system("Z/1001, Gamma_0 = 91Z/1001", (1001,), G0, [[(0,), (1,), (1000,)], [(0,), (3,), (998,), (6,), (995,)]], 2, 11)


def pushforward_is_positive(Gs, Gt, phi, D, trials=200):
    """random positive measures mu on G'' whose transform is supported in D (mu = kappa * lambda):
    the function phi(k) -> mu^(k), 0 elsewhere, must be positive definite on Gamma"""
    worst = np.inf
    for _ in range(trials):
        lam = rng.random(Gs.n) ** 8
        lam /= lam.sum()
        h = Gs.hat(lam)
        kh = np.zeros(Gs.n)
        for k, v in D.items():
            kh[Gs.idx[k]] = v
        h = h * kh
        F = np.zeros(Gt.n, dtype=complex)
        for k in D:
            F[Gt.idx[phi(k)]] = h[Gs.idx[k]]
        m = Gt.unhat(F)
        assert abs(m.imag).max() < 1e-12
        assert abs(m.real.sum() - 1) < 1e-12
        worst = min(worst, m.real.min())
    return worst


# Gamma'' = (Z/9)^2, phi_1 (a,b) -> a + 3b in Z/9 (injective on {-1,0,1}^2), phi_2 = reduction mod 3
Gs, G1, G2 = Grp((9, 9)), Grp((9,)), Grp((3, 3))
D = {(a % 9, b % 9): (1 / 3) ** (abs(a) + abs(b)) for a in (-1, 0, 1) for b in (-1, 0, 1)}
phi1 = lambda k: ((k[0] + 3 * k[1]) % 9,)
phi2 = lambda k: (k[0] % 3, k[1] % 3)
assert len({phi1(k) for k in D}) == 9 and len({phi2(k) for k in D}) == 9
w1 = pushforward_is_positive(Gs, G1, phi1, D)
w2 = pushforward_is_positive(Gs, G2, phi2, D)
print("B. push-forward of positive definite functions: min mass %.2e (phi_1), %.2e (phi_2)" % (w1, w2))
# direct map: u positive definite on Gamma' = (Z/3)^2  ->  x = phi_1(k) -> kappa^(k) u(phi_2(k)) on Z/9
M = np.zeros((G1.n, G2.n), dtype=complex)
for j in range(G2.n):
    e = np.zeros(G2.n)
    e[j] = 1
    u = G2.hat(e)
    F = np.zeros(G1.n, dtype=complex)
    for k, v in D.items():
        F[G1.idx[phi1(k)]] = v * u[G2.idx[phi2(k)]]
    M[:, j] = G1.unhat(F)
print("   direct kernel Gamma' -> Gamma with one factor kappa^: imag %.1e, min %.3e, column sums %.12f..%.12f"
      % (abs(M.imag).max(), M.real.min(), M.real.sum(0).min(), M.real.sum(0).max()))
assert M.real.min() > -1e-12
# without the factor kappa^ positivity fails (control)
for j in range(1):
    F = np.zeros(G1.n, dtype=complex)
    e = np.zeros(G2.n); e[0] = 1
    u = G2.hat(e)
    for k in D:
        F[G1.idx[phi1(k)]] = u[G2.idx[phi2(k)]]
F0 = np.array([1.0 if min(x[0], 9 - x[0]) <= 1 else 0.0 for x in G1.el])
print("   control: 1 on {0,+-1} in Z/9 is not positive definite: min %.3f" % G1.unhat(F0).real.min())

# C. Remark 1
for r in (3, 4, 5, 8):
    M_ = r - 1
    y = [1]
    for j in range(1, 60):
        y.append(M_ * y[-1] + j)
    assert all(y[j] - M_ * y[j - 1] == j for j in range(1, 60))
    assert all(y[j] >= M_ * y[j - 1] for j in range(1, 60)) and len(set(y)) == 60
print("C. Remark 1: j = y_{j+1} - (r-1) y_j, y increasing, r = 3,4,5,8 ok")

# D. Corollary 1, lacunary example
for r in (1, 2):
    y = [1]
    for _ in range(4):
        y.append(-(2 * r + 2) * y[-1])
    zero = [n for n in itertools.product(range(-2 * r, 2 * r + 1), repeat=5) if sum(a * b for a, b in zip(n, y)) == 0]
    assert zero == [(0,) * 5]
print("D. Corollary 1: only the trivial relation with |n| <= 2r for |y_{j+1}| = (2r+2)|y_j|, r=1,2 ok")

# E. representations with digits < q
for q, r in ((2, 3), (2, 4), (3, 4), (3, 5)):
    P = 6
    A = {}
    for n in itertools.product(range(-r, r + 1), repeat=P):
        w = sum(map(abs, n))
        if w <= r:
            v = sum(d * q ** j for j, d in enumerate(n))
            A.setdefault(v, []).append(n)
    ok = 0
    for v, reps in A.items():
        # allow one more position for the carry
        best = min(sum(map(abs, n)) for n in reps)
        found = False
        for n in itertools.product(range(-(q - 1), q), repeat=P + 2):
            if sum(map(abs, n)) <= best and sum(d * q ** j for j, d in enumerate(n)) == v:
                found = True
                break
        assert found
        ok += 1
        if ok >= 150:
            break
    print(f"E. q={q}, r={r}: {ok} integers have a representation of weight <= the minimal one with all |digits| <= q-1")

# F. Remark 2
for t in (1, 2, 3):
    subsets = list(range(2 ** t))
    vecs = []
    for x in range(1, 2 ** t):
        size = bin(x).count("1")
        even = [z for z in subsets if z & ~x == 0 and bin(z).count("1") % 2 == 0]
        for s in range(1, size + 1):
            E = set(even[:2 ** (s - 1)])
            vecs.append([1 if (y & x) in E else 0 for y in subsets])
    A = np.array(vecs, dtype=np.int64)
    assert len(vecs) == t * 2 ** (t - 1)
    # brute force over {-1,0,1}^|Y| by meet in the middle
    h = len(vecs) // 2
    L = {}
    for e in itertools.product((-1, 0, 1), repeat=h):
        L.setdefault(tuple(np.array(e, dtype=np.int64) @ A[:h]) if h else tuple([0] * 2 ** t), []).append(e)
    sols = 0
    for e in itertools.product((-1, 0, 1), repeat=len(vecs) - h):
        v = tuple(-(np.array(e, dtype=np.int64) @ A[h:]))
        sols += len(L.get(v, []))
    print(f"F. Remark 2, t={t}: |Y_t|={len(vecs)}, number of relations with coefficients in -1,0,1: {sols} (only the trivial one)")
    assert sols == 1

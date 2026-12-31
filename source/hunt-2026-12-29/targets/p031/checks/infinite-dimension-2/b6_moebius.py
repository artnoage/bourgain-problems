"""Second derivation of Lemma 4 for A(D^d) = A(D; Z) (Moebius maps), test for Z = C.
J f = (sum_j (alpha_i f_j) o tau_ij)_{i=1,2},  S(g_1,g_2) = (sum_i alpha_i . g_i o tau_ij^{-1})_j,  claim |SJ - id| <= 1/4, |J| <= 9/8."""
import mpmath as mp

mp.mp.dps = 40
p = {1: mp.mpc(-1), 2: mp.mpc(1)}
alpha = {1: lambda z: mp.sqrt((1 + z) / 2), 2: lambda z: mp.sqrt((1 - z) / 2)}
Jn = 6
eps = {j: mp.mpf(2) ** (-j - 3) for j in range(1, Jn + 1)}
E = lambda t: mp.expjpi(t / mp.pi)
W = {j: (mp.mpf(4) ** (-j), 2 * mp.mpf(4) ** (-j)) for j in range(1, Jn + 1)}


def moebius(src, dst):
    """matrix of the Moebius map src[k] -> dst[k]"""
    def toz(a, b, c):  # a->0, b->1, c->inf
        return mp.matrix([[(b - c), -a * (b - c)], [(b - a), -c * (b - a)]])
    M = mp.inverse(toz(*dst)) * toz(*src)
    return M


def ap(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


tau, inv = {}, {}
for j in range(1, Jn + 1):
    u, v = E(W[j][0]), E(W[j][1])
    for i in (1, 2):
        # half opening h of the small arc V around p_i with |alpha_i| <= eps_j on V: |sin(h/2)| = eps_j^2
        h = 2 * mp.asin(eps[j] ** 2)
        # W_j = [u, v] counterclockwise goes onto T minus V = [p_i e^{ih}, p_i e^{-ih}]
        M = moebius((u, v, mp.mpc(1)), (p[i] * E(h), p[i] * E(-h), p[i]))
        tau[i, j], inv[i, j] = M, mp.inverse(M)
        assert abs(ap(M, mp.mpc(0))) < 1, "not an automorphism of the disc"
grid = [mp.mpf(k) / 24 for k in range(25)]
Z = []
for j in range(1, Jn + 1):
    Z += [E(W[j][0] + (W[j][1] - W[j][0]) * g) for g in grid]
    Z += [E(W[j][1] + (2 * W[j][1] - W[j][1]) * g) for g in grid[1:-1:4]]
Z += [E(2 * mp.pi * k / 60 + mp.mpf(1) / 7) for k in range(60)] + [E(-mp.mpf(3) ** (-k)) for k in range(1, 16)]


def inW(z, j):
    t = mp.arg(z)
    return W[j][0] - mp.mpf(10) ** (-25) <= t <= W[j][1] + mp.mpf(10) ** (-25)


bad = 0
for j in range(1, Jn + 1):
    for i in (1, 2):
        for z in Z:
            if not inW(z, j):
                assert abs(alpha[i](ap(tau[i, j], z))) <= eps[j] * (1 + mp.mpf(10) ** (-20))
print("|alpha_i o tau_ij| <= eps_j outside W_j: holds at", len(Z), "points for all i, j")
S1 = max(sum(abs(alpha[i](ap(tau[i, j], z))) for j in range(1, Jn + 1)) for i in (1, 2) for z in Z)
print("sup of sum_j |alpha_i o tau_ij| = %.4f <= 9/8" % S1)
assert S1 <= mp.mpf(9) / 8
worst = 0
for j in range(1, Jn + 1):
    zetas = [ap(tau[i, j], z) for i in (1, 2) for z in Z[::3]] + [E(2 * mp.pi * k / 40) for k in range(40)]
    for ze in zetas:
        tot = 0
        for i in (1, 2):
            z = ap(inv[i, j], ze)
            z = z / abs(z)
            tot += abs(alpha[i](ze)) * sum(abs(alpha[i](ap(tau[i, l], z))) for l in range(1, Jn + 1) if l != j)
        worst = max(worst, tot)
print("sup over |f_l| <= 1 of |S_j J f - f_j| at the test points: %.4f <= 1/4" % worst)
assert worst <= mp.mpf(1) / 4

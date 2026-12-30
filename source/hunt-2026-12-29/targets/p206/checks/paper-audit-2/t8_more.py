"""(1) Lemma 3.2 for P=3^7=2187, s=136 (the smallest modulus used in the paper), exact rank modulo a prime (int64).
(2) Lemma 2.3 for P=27 with exceptional frequencies that really lie in R (L >= 7)."""
import numpy as np, random
random.seed(8)
def is_prime(m):
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return m > 1
def rank_mod(A, p):
    A = A % p; rows, cols = A.shape; rk = 0
    for c in range(cols):
        nz = np.nonzero(A[rk:, c])[0]
        if nz.size == 0: continue
        i = rk + nz[0]
        if i != rk: A[[rk, i]] = A[[i, rk]]
        A[rk] = A[rk] * pow(int(A[rk, c]), -1, p) % p
        f = A[rk + 1:, c].copy(); m = f != 0
        A[rk + 1:][m] = (A[rk + 1:][m] - f[m][:, None] * A[rk][None]) % p
        rk += 1
        if rk == rows: break
    return rk
def ann(P, s, J):
    ell = 6 * P + 1
    while not is_prime(ell): ell += 6 * P
    while True:
        g = pow(random.randrange(2, ell), (ell - 1) // (6 * P), ell)
        if pow(g, 3 * P, ell) != 1 and pow(g, 2 * P, ell) != 1: break
    pw = np.ones(6 * P, dtype=np.int64)
    for i in range(1, 6 * P): pw[i] = pw[i - 1] * g % ell
    E = lambda a: pw[np.mod(a, 6 * P)]
    Js = set(J); G = random.sample(range(P), 2 * s - len(Js)); z = np.array([3 * j for j in Js] + [3 * k + 1 for k in G], dtype=np.int64)
    j = np.arange(P, dtype=np.int64); b0 = np.ones(P, dtype=np.int64); b1 = b0.copy()
    for zz in z:
        b0 = b0 * ((E(3 * j - zz) - E(zz - 3 * j)) % ell) % ell; b1 = b1 * ((E(6 * j - 2 * zz) - E(2 * zz - 6 * j)) % ell) % ell
    assert set(np.nonzero(b0 == 0)[0]) == Js == set(np.nonzero(b1 == 0)[0])
    Jc = np.array([x for x in range(P) if x not in Js], dtype=np.int64); r = np.arange(-s, s + 1, dtype=np.int64)
    M = np.concatenate([E(6 * np.outer(r, Jc)) * b1[Jc][None] % ell, -E(12 * np.outer(r, Jc)) * b0[Jc][None] % ell])
    return 4 * s + 2 - rank_mod(M, ell), ell
P, s = 2187, 136
for J in ([0], random.sample(range(P), 50), random.sample(range(P), 2 * s), list(range(2 * s)), [3 * i for i in range(2 * s)], [27 * i % P for i in range(81)]):
    print("Lemma 3.2, P=2187, s=136, |J|=%d: dimension of the annihilator, prime = %s" % (len(set(J)), ann(P, s, J)), flush=True)

def min_eig(P, R, L, N1, theta):
    q = np.arange(N1); ds = np.minimum(q, N1 - q); S = q[~np.isin(q % P, R) | (ds <= L)]
    th = np.fft.fft(theta) / N1; A = th[(S[:, None] - S[None, :]) % N1]
    return np.linalg.eigvalsh((A + A.conj().T) / 2)[0]
bump = lambda x, r: np.minimum(1, np.maximum(0, np.abs((x + .5) % 1 - .5) - r) * 20)
P, R = 27, list(range(10, 18))                      # |R|=8, nu=4
for L in (0, 11, 13, 20):
    for name, cent, r in (("disjoint arcs", [(5 * k + .13 * k) / P for k in range(4)], .45 / P), ("one arc", [0.], 3.9 / (2 * P))):
        out = []
        for jj in range(1, 5):
            N1 = P * 3 ** jj; best = 9
            for off in np.linspace(0, 1 / N1, 3, endpoint=False):
                t = np.arange(N1) / N1 + off; th = np.ones(N1)
                for c in cent: th = th * bump(t - c, r)
                best = min(best, min_eig(P, R, L, N1, th))
            out.append("%.2e" % best)
        print("Lemma 2.3, P=27, R=10..17, nu=4, L=%d, %-13s N1=81,243,729,2187:" % (L, name), out, flush=True)

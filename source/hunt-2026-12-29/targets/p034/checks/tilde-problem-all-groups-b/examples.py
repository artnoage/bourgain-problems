"""The whole chain for (e1) A = {1..n} in Z, (e2) A = finite subgroup without 0, (e3) stress test of Lemma 7 (a)."""
import itertools, math
import numpy as np
from scipy.optimize import brentq

C_STAR = math.exp(-2) / (3 * math.sqrt(2))
rng = np.random.default_rng(1)


# ---------------------------------------------------------------- e1
def rudin_shapiro(k):
    P, Q = np.array([1.0]), np.array([1.0])
    for _ in range(k):
        P, Q = np.concatenate([P, Q]), np.concatenate([P, -Q])
    return P


def q_interval_upper(n):
    """2^q <= 1 + (number of possible values) : the 2^q subset sums of a quasi-independent subset are distinct integers in [0, qn]"""
    q = 1
    while 2 ** (q + 1) <= 1 + (q + 1) * n:
        q += 1
    return q


print("e1: A = {1..n} in Z.  U = (-c/n, c/n), kappa^(j) = sin(jc/n)/(jc/n)")
for k in (6, 10, 14):
    n = 2 ** k
    j = np.arange(1, n + 1)
    g = lambda c: 2 - 2 * np.mean(np.cos(j * c / n)) - 1 / 16
    c = brentq(g, 0.1, 1.0)
    # U is exactly this interval: check on a fine grid that rho^2 >= 1/16 outside
    x = np.linspace(c / n, math.pi, 400001)
    D = (np.sin((n + 0.5) * x) / (2 * np.sin(x / 2)) - 0.5) / n
    assert (2 - 2 * D).min() >= 1 / 16 - 1e-9
    mU = c / (math.pi * n)
    kap = lambda t: np.sinc(np.asarray(t) * c / n / math.pi)
    assert kap(j).min() >= 31 / 32 - 1e-3
    q_lo, q_up = k + 1, q_interval_upper(n)          # powers of 2: n = 2^k gives {1,2,...,2^k}
    line = f"  n=2^{k}: c={c:.5f} |U|={mU:.3e} min_A kappa^={kap(j).min():.5f} q(A) in [{q_lo},{q_up}] log(1/|U|)/q <= {math.log(1/mU)/q_lo:.3f}"
    for de in (0.1, 0.02):
        J = np.arange(1, int(n / (c * de)) + 2)
        nS = 2 * int((np.abs(kap(J)) > de).sum())
        line += f"; |S_{de}|={nS} <= {de**-2/mU:.0f}, q(S) <= {q_interval_upper(int(n/(c*de)))*2} <= {8*de**-2*math.log(2/mU):.0f}"
    print(line)
    # violation of (5.1): p = f = Rudin-Shapiro polynomial with spectrum {1..n}, sigma = 1 + Re f/||f||
    eps = rudin_shapiro(k)
    M = 16 * n
    f = np.fft.ifft(np.concatenate([[0], eps, np.zeros(M - n - 1)])) * M
    nor = np.abs(f).max()
    assert nor <= math.sqrt(2 * n) * 1.0000001
    val = float(np.sum(kap(j)) / (2 * nor))           # int p d(sigma*kappa) = sum eps_j * eps_j/(2||f||) kappa^(j)
    print(f"     Rudin-Shapiro: coefficients of sigma = {1/(2*nor):.2e} (<= delta iff n >= about 1/(4..8 delta^2)); "
          f"int p d(sigma*kappa) / ||p|| = {val/nor:.4f} > c_* = {C_STAR:.4f}: {val/nor > C_STAR}")

# ---------------------------------------------------------------- e2
print("e2: A = W\\{0}, W finite subgroup of order N; U = W^perp, |U| = 1/N, kappa^ = 1_W, A_1 = A, S_delta = W\\{0}")
for mods in ([2] * 10, [1009], [3] * 6, [4, 8, 32]):
    N = int(np.prod(mods))
    sig = np.ones(N)
    best = None
    for _ in range(20):
        s = np.ones(N)
        s[rng.permutation(N)[: N // 2]] = -1
        F = np.abs(np.fft.fftn((s - s.mean()).reshape(mods)).ravel()) / N
        if best is None or F[1:].max() < best[0]:
            best = (F[1:].max(), abs(s.mean()))
    q_lo = math.log(N) / math.log(3)
    print(f"  W=Z{mods if len(mods) < 6 else str(mods[0]) + '^' + str(len(mods))}: N={N}, rho_A(x,0)^2 = 2N/(N-1) = {2*N/(N-1):.4f} off W^perp; "
          f"log_3 N = {q_lo:.2f} <= q(A) <= log_2 N = {math.log2(N):.2f}; |U| = 3^-(log_3 N) >= 3^-q(A). "
          f"sigma = 1 + f, p = f = +-1 function minus mean: all |sigma^| <= {best[0]:.4f}, int p dsigma/||p|| >= {(1-best[1]**2)/(1+best[1]):.4f} > c_*")

# ---------------------------------------------------------------- e3
print("e3: A = {-1,0,1}^m \\ 0 in Z^m, rank m; detecting matrices give q(A) >= (k+2) 2^(k-1) for m = 2^k")


def detecting(k):
    D = np.array([[1]])
    for _ in range(k):
        m = D.shape[0]
        D = np.block([[D, D, np.eye(m, dtype=int)], [D, -D, np.zeros((m, m), int)]])
    return D


for k in range(0, 7):
    m = 2 ** k
    D = detecting(k)
    assert D.shape == (m, (k + 2) * 2 ** k // 2) and abs(D).max() == 1
    if D.shape[1] <= 8:  # exhaustive check of quasi-independence of the columns
        q = D.shape[1]
        sols = [v for v in itertools.product((-1, 0, 1), repeat=q) if not (D @ np.array(v)).any()]
        assert len(sols) == 1
    thr = 1 - (3.0 ** m - 1) / (32 * 3.0 ** m)       # U = {prod (1+2cos x_i)/3 > thr}
    # U is contained in the cube |x_i| <= xmax and in the ball of radius R (computed from one-dimensional bounds)
    xm = math.acos((3 * thr - 1) / 2)
    # -log((1+2cos x)/3) >= a x^2 on |x| <= xm with a = value at 0 = 1/3 (function -log(..)/x^2 is increasing)
    R = math.sqrt(-math.log(thr) * 3)
    g = rng.normal(size=(200000, m))
    r = R * rng.random(200000) ** (1 / m)
    x = g / np.linalg.norm(g, axis=1)[:, None] * r[:, None]
    frac = (np.prod((1 + 2 * np.cos(x)) / 3, axis=1) > thr).mean()
    logball = m / 2 * math.log(math.pi) + m * math.log(R) - math.lgamma(m / 2 + 1) - m * math.log(2 * math.pi)
    L = -(logball + math.log(frac))
    print(f"  m={m:3d}: q(A) >= {D.shape[1]:4d}, log(1/|U|) = {L:8.2f}, log(1/|U|)/q <= {L/D.shape[1]:.3f}, log(1/|U|)/rank = {L/m:.3f}")

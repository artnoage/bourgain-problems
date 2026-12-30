r"""Section 3.2: transfer operator identity for n = 3, 4, 5 and the norm of K_E U K_E (Galerkin lower bound)."""
import math
import numpy as np

rng = np.random.default_rng(8)
B = 1.0


def rho_cell(e, x, wlo, whi):
    """average over w in [wlo, whi] of rho(e - x - w), rho = 1/2 on [-1,1]: exact cell average"""
    lo = np.maximum(wlo, e - x - B)
    hi = np.minimum(whi, e - x + B)
    return 0.5 * np.maximum(hi - lo, 0) / (whi - wlo)


def EQ_transfer(n, c, y, NE=241, NT=3000):
    # functions tabulated at x = tan(theta); integrals over y are done in the variable w = 1/y = tan(phi), phi = pi/2 - theta,
    # with cells in phi. Grid symmetric under theta -> pi/2 - theta: theta = (k+1/2) pi/NT - pi/2, NT divisible by 4
    k = np.arange(NT)
    th = (k + 0.5) / NT * math.pi - math.pi / 2
    xg = np.tan(th)
    dth = math.pi / NT
    # index map of theta -> pi/2 - theta mod pi: x -> 1/x
    inv = np.array([np.argmin(np.abs(np.arctan(1 / xg[i]) - th)) for i in range(NT)])
    edges = np.tan(np.concatenate([[-math.pi / 2 + 1e-12], (k[1:]) / NT * math.pi - math.pi / 2, [math.pi / 2 - 1e-12]]))
    wlo, whi = edges[:-1], edges[1:]
    tot = []
    Es = np.linspace(-B - 2, B + 2, NE)
    for e in Es:
        phiE = 0.5 * (np.abs(e - xg) <= B)
        K = rho_cell(e, xg[:, None], wlo[None, :], whi[None, :])  # K[x, w-cell]
        # T0 f(x) = int rho(E-x-w) f(1/w) w^{-2} dw;  T1 f(x) = int rho(E-x-w) |w|^{-1} f(1/w) dw
        dw = whi - wlo
        T0 = lambda f: K @ (f[inv] / xg ** 2 * dw)
        T1 = lambda f: K @ (f[inv] / np.abs(xg) * dw)
        f = phiE.copy()
        for _ in range(n - y):
            f = T0(f)
        for _ in range(y - c - 1):
            f = T1(f)
        h = phiE.copy()
        for _ in range(c - 1):
            h = T0(h)
        Uh = h[inv] / np.abs(xg)
        tot.append(np.sum(Uh * f * dw))
    return np.trapezoid(tot, Es)


def EQ_mc(n, c, y, S=400000):
    V = rng.uniform(-1, 1, (S, n))
    H = np.zeros((S, n, n))
    H[:, np.arange(n), np.arange(n)] = V
    H[:, np.arange(n - 1), np.arange(1, n)] = 1
    H[:, np.arange(1, n), np.arange(n - 1)] = 1
    w, U = np.linalg.eigh(H)
    q = np.sum(np.abs(U[:, c - 1, :] * U[:, y - 1, :]), axis=1)
    return round(q.mean(), 5), round(q.std() / math.sqrt(S), 5)


for (n, c, y) in [(3, 1, 3), (4, 2, 4), (5, 2, 4), (5, 1, 5)]:
    print(f"n={n}, c={c}, y={y}: MC =", EQ_mc(n, c, y), " transfer =", round(EQ_transfer(n, c, y, NE=241, NT=3000), 5), flush=True)


# --- norm of K U K: work in x-cells of [-1,1] (M uniform cells), and their images under 1/x subdivided; power iteration ---
def norm_KUK(half, X=60.0, h=0.02):
    """rho uniform on [-half, half]; functions on [-X, X] with step h; h -> K h exact by cumulative sums; U by interpolation; norm by
    power iteration on (K U K)^T (K U K). The cut at X makes this a numerical illustration only."""
    x = np.arange(-X, X + h / 2, h) + h / 2 * 0.123
    N = len(x)
    m = int(round(half / h))

    def conv(f):  # rho * f, uniform average over window
        c = np.concatenate([[0], np.cumsum(f)])
        lo = np.clip(np.arange(N) - m, 0, N)
        hi = np.clip(np.arange(N) + m + 1, 0, N)
        return (c[hi] - c[lo]) / (2 * m + 1)

    # U as sparse map acting on cell averages: (U f)(x) = |x|^{-1} f(1/x); for |x|<1/X outside range -> 0
    # use L2-isometric discretisation on |x|>=1 and |x|<1 through quadrature: represent as matrix with averaging
    import scipy.sparse as sps
    rows, cols, vals = [], [], []
    # fine points
    sub = 40
    t = (np.arange(sub) + 0.5) / sub
    for i in range(N):
        a, b = x[i] - h / 2, x[i] + h / 2
        pts = a + (b - a) * t
        pts = pts[np.abs(pts) > 1 / X]
        if len(pts) == 0:
            continue
        w = 1 / pts
        j = np.floor((w - (x[0] - h / 2)) / h).astype(int)
        good = (j >= 0) & (j < N)
        rows += [i] * int(good.sum())
        cols += list(j[good])
        vals += list(1 / np.abs(pts[good]) / sub)
    U = sps.csr_matrix((vals, (rows, cols)), shape=(N, N))
    U = (U + U.T) / 2
    f = rng.normal(size=N)
    f = conv(conv(f))
    lam = 0
    for it in range(400):
        g = conv(U @ conv(f))
        g2 = conv(U.T @ conv(g))
        lam = np.linalg.norm(g) / np.linalg.norm(f)
        f = g2 / np.linalg.norm(g2)
    return lam


for half in (0.05, 0.2, 1.0, 3.0):
    print("rho uniform on [-%.2f,%.2f]: numerical norm of K U K ~ %.4f" % (half, half, norm_KUK(half)), flush=True)

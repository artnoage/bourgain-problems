# Two-dimensional check of Lemma 6.1 (S): norm of 1_{N(C1,a') cap A} B_h 1_{N(C2,b) cap B'}  (h = 2^-n exactly)
# with cells: a=2^-i, a'=2^-(i+w), b'=2^-(n-i-w), b=2^-(n-i).  C1 has radius rho1=2^-r (i>=r), C2 radius rho2.
# After removing unimodular factors of x and of y the phase is T log|1+U V| (see (8.1) in RESULT.md); the sampling is
# relative to the cells, so h may be tiny.   Floating point; worst direction is searched.
import numpy as np, math, functools
print = functools.partial(print, flush=True)
rng = np.random.default_rng(0)
def op_norm(K, it=40):
    K = K.astype(np.complex64); KH = K.conj().T
    v = (rng.normal(size=K.shape[1]) + 1j * rng.normal(size=K.shape[1])).astype(np.complex64); v /= np.linalg.norm(v); s = 0
    for _ in range(it):
        v = KH @ (K @ v); s = np.linalg.norm(v); v /= s
    return math.sqrt(s)
def block(n, i, w, rho1, rho2, ang1, ang2, os=2):
    a = 2. ** -i; ap = a * 2. ** -w; bp = 2. ** -(n - i - w); b = bp * 2. ** -w; h = 2. ** -n; T = 2 / h
    N = int(2 ** w * 4 * os); M = 2 * os
    # tangential parameter t in (-a/2,a/2), normal parameter in (-a'/2,a'/2)
    t = (np.arange(N) + .5) / N * a - a / 2; z = (np.arange(M) + .5) / M * ap - ap / 2
    def curve(t, z, rho, ang):
        # displacement from the base point along a circle of radius rho (inf = line), tangent direction ang
        if np.isinf(rho): d = t + 1j * z
        else: d = (rho + z) * np.exp(1j * (t / rho - math.pi / 2)) + 1j * rho
        return (d * np.exp(1j * ang)).ravel()
    X = curve(t[:, None], z[None, :], rho1, ang1)
    t2 = (np.arange(N) + .5) / N * bp - bp / 2; z2 = (np.arange(M) + .5) / M * b - b / 2
    Y = curve(t2[:, None], z2[None, :], rho2, ang2)
    # base points x0=0, y0=1: |x-y||x0-y0|/(|x-y0||x0-y|) = |1 - x*y'/((1-x)(1+y'))| for y=1+y'
    W = -(X[:, None] * Y[None, :]) / ((X[:, None] - 1) * (-1 - Y[None, :]))
    ph = T * 0.5 * np.log1p(2 * W.real + np.abs(W) ** 2)  # real log1p: accurate for tiny W
    K = np.exp(1j * ph) / (2 * math.pi * h) * math.sqrt(a / N * ap / M * bp / N * b / M)
    return op_norm(K)
n = 40
def worst(i, w, rho1, rho2, dirs=8):
    return max(block(n, i, w, rho1, rho2, math.pi * k / dirs, 0.) for k in range(dirs))
print('norms for line/line (no gain expected in the orthogonal direction), w=1..5:', [round(worst(10, w, np.inf, np.inf), 3) for w in range(1, 6)])
for lag in [0, 1, 2]:
    i = 12; rho1 = 2. ** -(i - lag)
    v = [worst(i, w, rho1, np.inf) for w in range(1, 6)]
    print('C1 radius 2^%d*a, C2 line: w=1..5:' % lag, [round(x, 3) for x in v], ' slopes log2:', [round(math.log2(v[k] / v[k + 1]), 3) for k in range(len(v) - 1)])
for lag in [0, 1, 2]:
    i = 12
    v = []
    for w in range(1, 6):
        bp = 2. ** -(n - i - w); v.append(worst(i, w, np.inf, bp * 2 ** lag))
    print('C1 line, C2 radius 2^%d*b\': w=1..5:' % lag, [round(x, 3) for x in v], ' slopes log2:', [round(math.log2(v[k] / v[k + 1]), 3) for k in range(len(v) - 1)])

"""Checks for the referee's own additions (evidence only, not part of any proof).
1. pointwise inequality  |k(A+B)-k(A)| <= C (O D^2 + O^{3/2}),  k(y)=y-sin y,
   A = increment of phi_f, B = increment of psi, D=|e^{iA}-1|, O = max(osc_J 2|sin(y/2)|, |increment of p|), p=f(e^{i psi}-1)
2. period q=3, patterns differing on ONE class a, finite exceptional set inside the class: (c u + eta^- s)(w + s^-/c) is a Laurent polynomial.
"""
import numpy as np
rng = np.random.default_rng(0)
K = 4_000_000
a = rng.uniform(-np.pi, np.pi, K)
near = rng.random(K) < 0.5
a[near] = np.pi * rng.integers(0, 2, near.sum()) + rng.choice([-1, 1], near.sum()) * 10 ** rng.uniform(-6, 0, near.sum())
B = rng.choice([-1, 1], K) * 10 ** rng.uniform(-6, 0, K)
A = rng.choice([-1, 1], K) * 10 ** rng.uniform(-6, 0, K)
b = a + B
m = lambda y: 2 * np.abs(np.sin(y / 2))
lo, hi = np.minimum(a, b), np.maximum(a, b)
mx, mn = np.maximum(m(a), m(b)), np.minimum(m(a), m(b))
for k in (-2, -1, 0, 1, 2):
    mn = np.where((lo <= 2 * np.pi * k) & (2 * np.pi * k <= hi), 0.0, mn)
    mx = np.where((lo <= np.pi + 2 * np.pi * k) & (np.pi + 2 * np.pi * k <= hi), 2.0, mx)
def expm1i(y): return 2j * np.sin(y / 2) * np.exp(1j * y / 2)
dp = np.abs(np.exp(1j * A) * expm1i(b) - expm1i(a))
O = np.maximum(mx - mn, dp)
def kap(y): return np.where(np.abs(y) < 0.05, y ** 3 / 6 - y ** 5 / 120 + y ** 7 / 5040, y - np.sin(y))
D = 2 * np.abs(np.sin(A / 2))
ratio = np.abs(kap(A + B) - kap(A)) / (O * D ** 2 + O ** 1.5)
i = np.argmax(ratio)
print("1. sup of ratio over %d samples: %.3f  at a=%.4f B=%.2e A=%.2e" % (K, ratio[i], a[i], B[i], A[i]))

def solve1(M, q, cls, eta, N, pf, pg, it=60):
    n = np.rint(np.fft.fftfreq(M, 1.0 / M)).astype(int)
    lam = np.where((n % q == cls) & (n < 0), eta, 1.0 + 0j)
    con = ~((n % q == cls) & (np.abs(n) < N))
    x = np.arange(M) / M
    F = np.exp(-2j * np.pi * np.outer(n[con], x)) / M
    for _ in range(it):
        f, g = np.exp(1j * pf), np.exp(1j * pg)
        r = F @ g - lam[con] * (F @ f)
        J = np.hstack([-(lam[con][:, None] * F) * (1j * f), F * (1j * g)])
        Jr = np.vstack([J.real, J.imag]); rr = np.concatenate([r.real, r.imag])
        st = np.linalg.lstsq(Jr, -rr, rcond=1e-9)[0]
        h = min(1.0, 0.7 / max(np.abs(st).max(), 1e-12))
        pf = pf + h * st[:M]; pg = pg + h * st[M:]
    f, g = np.exp(1j * pf), np.exp(1j * pg)
    return f, g, np.abs(F @ g - lam[con] * (F @ f)).max(), n

found = 0
for trial in range(60):
    if found >= 4: break
    M, q, N = 192, 3, int(rng.integers(3, 7)); cls = int(rng.integers(0, 3))
    eta = np.exp(2j * np.pi * rng.choice([0.5, 0.5, 0.31]))
    x = np.arange(M) / M
    ph = lambda: sum(rng.normal() * 0.35 / k * np.cos(2 * np.pi * (k * x + rng.random())) for k in range(1, 5))
    f, g, err, n = solve1(M, q, cls, eta, N, ph(), ph())
    if err > 1e-10: continue
    cf, cg = np.fft.fft(f) / M, np.fft.fft(g) / M
    tail = np.abs(cf[80:112]).max()
    if tail > 1e-7: continue
    A_ = (n % q == cls)
    up = lambda c: np.fft.ifft(c) * M
    # f_a = u+v, g_a = u + eta v + s, s supported in |n|<N : put n>=0 in u, n<0 in v
    u = up(np.where(A_ & (n >= 0), cf, 0)); v = up(np.where(A_ & (n < 0), cf, 0)); ga = up(np.where(A_, cg, 0))
    s = ga - u - eta * v; w = np.conj(v); c = np.conj(eta) - 1
    tau = (c * u + np.conj(eta) * s) * (w + np.conj(s) / c)
    ct = np.fft.fft(tau) / M; cs = np.fft.fft(s) / M
    if max(np.abs(v).max(), 0) < 1e-2 or np.abs(u - u.mean()).max() < 1e-2 or np.abs(s).max() < 1e-2: continue
    hi_ = max(np.abs(cf[A_ & (n >= N)]).max(), 0); lo_ = max(np.abs(cf[A_ & (n <= -N)]).max(), 0)
    if min(hi_, lo_) < 1e-4: continue
    found += 1
    print("2. q=3 class %d N=%d eta=%s: residual %.0e tail %.0e, spec(s)>=N: %.0e, spec(tau) outside (-2N,2N): %.1e, max|tau| %.2e, |f^| in class beyond +N %.1e, -N %.1e" % (
        cls, N, np.round(eta, 3), err, tail, np.abs(cs[np.abs(n) >= N]).max(), np.abs(ct[np.abs(n) >= 2 * N]).max(), np.abs(tau).max(), hi_, lo_))
print("found", found)

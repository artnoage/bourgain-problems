import numpy as np, re
src = open('test_add.py').read()
i = src.index('def solve1'); j = src.index('found = 0')
exec(src[i:j])
rng = np.random.default_rng(5)
q = 3; shown = 0
for trial in range(40):
    M, N = 192, int(rng.integers(4, 9)); cls = int(rng.integers(0, 3)); eta = -1.0 + 0j
    x = np.arange(M) / M
    amp = rng.uniform(0.2, 0.9)
    ph = lambda: sum(rng.normal() * amp / k * np.cos(2 * np.pi * (k * x + rng.random())) for k in range(1, 5))
    p0 = ph()
    f, g, err, n = solve1(M, q, cls, eta, N, p0, p0 + 0.7 * ph(), it=80)
    cf, cg = np.fft.fft(f) / M, np.fft.fft(g) / M
    tail = np.abs(cf[80:112]).max(); A_ = (n % q == cls)
    hi_ = np.abs(cf[A_ & (n >= N)]).max(); lo_ = np.abs(cf[A_ & (n <= -N)]).max()
    s = np.where(A_, cg - np.where(n >= 0, 1, eta) * cf, 0)
    print("cls %d N=%d amp %.2f err %.1e tail %.1e  f class beyond +N %.1e  -N %.1e   max|s^| %.2e  |f-g| %.2e" % (cls, N, amp, err, tail, hi_, lo_, np.abs(s).max(), np.abs(f - g).max()), flush=True)

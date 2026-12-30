"""E: the starting function f_0 of Prop. 3.1 on a discrete group Z_Nx x (Z_4)^m0 (parities of nu survive the aliasing).
   check: exact pattern, closeness to W_0.
F: direct construction for Corollary C on the circle: W=w(t(x)), t=0 outside [0,eps1]; P = 1+H'+S conj H'."""
import numpy as np
from math import pi, erf, log, sqrt
rng = np.random.default_rng(3)
grid = np.linspace(0, 2 * pi, 400001); cdf = (grid + np.sin(3 * grid) / 6) / (2 * pi)
w = lambda u: np.exp(1j * np.interp(np.mod(u, 1), cdf, grid))
def step01(x):   # C^infinity step 0->1 on [0,1]
    x = np.clip(x, 0, 1); a = np.where(x > 0, np.exp(-1 / np.where(x > 0, x, 1)), 0); b = np.where(x < 1, np.exp(-1 / np.where(x < 1, 1 - x, 1)), 0)
    return a / (a + b)
Phi = np.vectorize(lambda x: .5 * (1 + erf(x / 2 ** .5)))
print("E: starting function")
m0 = 4; My = 4; ys = np.stack(np.meshgrid(*[np.arange(My) / My] * m0, indexing='ij'), -1).reshape(-1, m0) + 0.0
kap = np.stack(np.meshgrid(*[np.arange(2)] * (m0 - 1), indexing='ij'), -1).reshape(-1, m0 - 1)
nu = np.hstack([np.ones((len(kap), 1)), kap]); a, b = rng.standard_normal((2, len(kap)))
arg = 2 * pi * ys @ nu.T; G0 = (np.cos(arg) @ a + np.sin(arg) @ b) / sqrt(len(kap)); u = Phi(G0)
shape = (My,) * m0
def sites_mean(F):      # mean over y -> y+a/2 ; F has shape (..., My,...,My)
    for ax in range(-m0, 0): F = .5 * (F + np.roll(F, My // 2, axis=ax))
    return F
for lg in (10, 12, 14):
    Nx = 1 << lg; eps1 = 64 / Nx; x = np.arange(Nx) / Nx; tx = step01(x / eps1)
    W0 = w(u[None, :] + tx[:, None]); H = W0 - w(u)[None, :]; Hm = H.mean(0); Hp = H - Hm
    s = rng.choice([-1., 1.], Nx); n = np.fft.fftfreq(Nx, 1 / Nx).astype(int); s = s[np.abs(n)]; s[0] = 1
    Sc = np.fft.ifft(s[:, None] * np.fft.fft(np.conj(Hp), axis=0), axis=0)
    br = (w(u)[None, :] + Hp + Sc).reshape((Nx,) + shape); f0 = br - sites_mean(br)
    c = np.fft.fftn(f0) / f0.size
    # reflected index n -> -n
    idx = np.ix_(*[(-np.arange(k)) % k for k in f0.shape]); cr = np.conj(c[idx])
    nuidx = np.stack(np.meshgrid(*[np.arange(My)] * m0, indexing='ij'), -1).reshape(-1, m0)
    even = np.all(nuidx % 2 == 0, axis=1); S = np.empty((Nx, len(nuidx)))
    S[:] = s[:, None]; S[0] = (-1.) ** nuidx[:, 0]; S[:, even] = -1
    viol = np.abs(cr.reshape(Nx, -1) - S * c.reshape(Nx, -1)).max()
    W0r = W0.reshape(f0.shape); err = np.abs(f0 - W0r).max(); m = np.abs(sites_mean(W0r)).max()
    print(f"  Nx=2^{lg}, eps1={eps1:.4f}: |conj f0^ - S f0^| <= {viol:.1e} (coefficients up to {np.abs(c).max():.2f}); sup|Scal conj H'|={np.abs(Sc).max():.3f}; sup|<W_0>|={m:.3f} (m0={m0} only); sup|f0-W0|={err:.3f}")
print("F: circle, P = 1 + H' + S conj H'")
for lg in (12, 14, 16, 18, 20, 22):
    Nx = 1 << lg; eps1 = 256 / Nx; x = np.arange(Nx) / Nx; W = w(step01(x / eps1)); H = W - 1; Hp = H - H.mean()
    n = np.abs(np.fft.fftfreq(Nx, 1 / Nx).astype(int)); best = None
    for trial in range(3):
        s = rng.choice([-1., 1.], Nx)[n]; s[0] = 1
        P = 1 + Hp + np.fft.ifft(s * np.fft.fft(np.conj(Hp)))
        if best is None or np.abs(np.abs(P) - 1).max() < np.abs(np.abs(best[0]) - 1).max(): best = (P, s)
    P, s = best; c = np.fft.fft(P) / Nx
    # smooth cut-off = Fejer type multiplier (real, even) -> trigonometric polynomial of degree < Nx/4, evaluated on the grid of size Nx
    mult = np.maximum(1 - n / (Nx / 4), 0); cP = c * mult; P = np.fft.ifft(cP) * Nx
    cr = np.conj(cP[(-np.arange(Nx)) % Nx]); viol = np.abs(cr - s * cP).max()
    wind = np.angle(np.roll(P, -1) / P).sum() / (2 * pi)
    print(f"  eps1=2^{int(np.log2(eps1))}: degree < {Nx//4}, sup||P|-1| (grid) = {np.abs(np.abs(P)-1).max():.4f}, winding {wind:+.3f}, |(conj P)^ - S P^| <= {viol:.1e}, sup/(eps1 log(1/eps1))^(1/2) = {np.abs(np.abs(P)-1).max()/sqrt(eps1*log(1/eps1)):.2f}, sum n|P^(n)|^2 = {(np.fft.fftfreq(Nx,1/Nx)*np.abs(cP)**2).sum():.1e}")

# Independent checks for Section 4 of RESULT.md (consistency tests, not proofs).
# (1) identity for dX/dt in Prop. 8(d) on a torus (all functions trigonometric polynomials, spectral derivatives, sigma replaced by a
#     positive trigonometric polynomial): b_sharp(t,x) explicit, w_h solves i w_t + w_xx = a w + b conj(w) + g with a FREE right side f.
# (2) Hoelder inequality |q(z)-q(z')| <= C (|z|+|z'|)^{p-1-gamma} |z-z'|^gamma for q=|z|^{p-1}, |z|^{p-3} z^2: max of the quotient.
# (3) quadratic form inequality xi^2 m^2 + K^2 (1-m)^2 <= xi^2 for |xi|>=K, 0<=m<=1.
import numpy as np
rng = np.random.default_rng(3)

n = 512
x = 2 * np.pi * np.arange(n) / n
k = np.fft.fftfreq(n, 1 / n)
def D(f, m=1): return np.fft.ifft((1j * k) ** m * np.fft.fft(f))
def integ(f): return np.sum(f) * 2 * np.pi / n
def rnd(lo, hi):
    c = np.zeros(n, complex)
    m = (np.abs(k) >= lo) & (np.abs(k) <= hi)
    c[m] = (rng.normal(size=m.sum()) + 1j * rng.normal(size=m.sum()))
    return np.fft.ifft(c) * n / np.sqrt(m.sum())
def Kop(f):
    F = np.fft.fft(f); G = np.zeros_like(F); m = np.abs(k) > 0
    G[m] = -F[m] / k[m] ** 2
    return np.fft.ifft(G)
sig = 1.3 + np.cos(x) + 0.2 * np.sin(2 * x)
b0, b1 = rnd(0, 20), rnd(0, 20)          # b_sharp = b0 + t b1 at t=0
w = rnd(8, 60)                            # frequencies in {8<=|xi|<=60}
f = rnd(8, 60)                            # f_h, same frequency set
wt = 1j * D(w, 2) - 1j * f                # i w_t + w_xx = f
W = Kop(np.conj(w)); Wt = Kop(np.conj(wt))
assert np.max(np.abs(D(W, 2) - np.conj(w))) < 1e-9
lhs = integ(sig * b1 * np.conj(w) * W + sig * b0 * np.conj(wt) * W + sig * b0 * np.conj(w) * Wt)
sb = sig * b0
Rm = integ(sig * b1 * np.conj(w) * W) - 1j * integ((2 * D(sb) * D(W) + D(sb, 2) * W) * np.conj(w)) \
     + 1j * integ(sb * np.conj(f) * W) + 1j * integ(sb * np.conj(w) * Kop(np.conj(f)))
rhs = -2j * integ(sb * np.conj(w) ** 2) + Rm
print("normal form identity: |lhs-rhs|/|lhs| =", abs(lhs - rhs) / abs(lhs))
I = integ(sb * np.conj(w) ** 2)
print("2 Im I - (Re dX/dt - Re R) =", 2 * I.imag - (lhs.real - Rm.real), " (size of 2 Im I:", 2 * I.imag, ")")

for p in (1.2, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 5.25):
    g = min(1.0, p - 1)
    M = 400000
    z = (rng.normal(size=M) + 1j * rng.normal(size=M)) * 10 ** rng.uniform(-3, 0, M)
    dz = (rng.normal(size=M) + 1j * rng.normal(size=M)) * 10 ** rng.uniform(-6, 1, M)
    z2 = z + dz
    q1 = lambda u: np.abs(u) ** (p - 1)
    q2 = lambda u: np.abs(u) ** (p - 1) * (u / np.abs(u)) ** 2
    den = (np.abs(z) + np.abs(z2)) ** (p - 1 - g) * np.abs(z2 - z) ** g
    print(f"p={p}: sup quotient |z|^(p-1): {np.max(np.abs(q1(z)-q1(z2))/den):.3f}   |z|^(p-3)z^2: {np.max(np.abs(q2(z)-q2(z2))/den):.3f}")

xi = np.linspace(1, 20, 2000)[:, None]; m = np.linspace(0, 1, 501)[None, :]
print("max of (xi^2 m^2 + (1-m)^2)/xi^2 for |xi|>=K=1:", np.max((xi ** 2 * m ** 2 + (1 - m) ** 2) / xi ** 2))

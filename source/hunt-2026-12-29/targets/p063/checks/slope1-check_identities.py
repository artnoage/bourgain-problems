"""Finite models of the identities and inequalities in OBJECT 1 (illustration only, not used in any proof).

Z/M replaces R, beta takes integer values, e_M(t) = exp(2 pi i t / M).
"""
import numpy as np

rng = np.random.default_rng(1)
M = 240
idx = np.arange(M)


def e(t):
    return np.exp(2j * np.pi * np.asarray(t) / M)


def rnd():
    v = rng.normal(size=M) + 1j * rng.normal(size=M)
    return v / np.linalg.norm(v)


def T(f, g, w, beta, Y):
    """sum_y f(x+y+beta(y)) g(x+y) w(y)"""
    out = np.zeros(M, complex)
    for y, b, c in zip(Y, beta, w):
        out += c * np.roll(f, -(y + b)) * np.roll(g, -y)
    return out


def Tminus(f, h, w, beta, Y):
    """sum_s f(u+beta(-s)) h(u+s) w(-s), s=-y"""
    out = np.zeros(M, complex)
    for y, b, c in zip(Y, beta, w):
        out += c * np.roll(f, -b) * np.roll(h, y)
    return out


Y = np.arange(0, 60)
beta = rng.integers(-7, 8, size=Y.size)
w = rng.normal(size=Y.size) + 1j * rng.normal(size=Y.size)
f, g, h = rnd(), rnd(), rnd()

# (2.1)
err = abs(np.sum(T(f, g, w, beta, Y) * h) - np.sum(Tminus(f, h, w, beta, Y) * g))
print("(2.1) error", err)
assert err < 1e-12

# (2.3): characters
lam, mu = 37, 101
lhs = T(e(lam * idx), e(mu * idx), w, beta, Y)
rhs = e((lam + mu) * idx) * np.sum(w * e(lam * beta + (lam + mu) * Y))
print("(2.3) error", np.abs(lhs - rhs).max())
assert np.abs(lhs - rhs).max() < 1e-10

# splitting of f and h at N/2: T^-(f1,h1) has frequencies in [-N,N] and pairs to 0 with g
N = 40
freq = np.fft.fftfreq(M, 1.0 / M)


def low(v, L):
    return np.fft.ifft(np.fft.fft(v) * (np.abs(freq) < L))


g_high = g - low(g, N)
val = np.sum(Tminus(low(f, N / 2), low(h, N / 2), w, beta, Y) * g_high)
print("low-low part paired with high g:", abs(val))
assert abs(val) < 1e-12

# Proposition F, Step 2 and the formula for the Fourier transform of Q
worst = 0
for trial in range(200):
    lam, kap, t = rng.integers(0, M, 3)
    if trial % 2:
        mu_ = rng.random(M) ** 4
    else:
        mu_ = np.zeros(M)
        mu_[rng.integers(0, M, rng.integers(1, 6))] = 1
        mu_ = np.convolve(np.r_[mu_, mu_], np.ones(rng.integers(1, 9)), "same")[: M] + 1e-15
    mu_ = mu_ / mu_.sum()
    P = np.sqrt(mu_)
    F = e(lam * idx) * np.roll(P, t)
    G = e((kap - lam) * idx) * P
    TQ = T(F, G, w, beta, Y)
    Q = np.zeros(M, complex)
    for y, b, c in zip(Y, beta, w):
        Q += c * e(lam * b) * np.roll(e(kap * idx) * mu_, -y)
    left = np.sum(np.abs(TQ - Q) ** 2)
    right = np.abs(w).max() ** 2 * sum(np.abs(np.roll(mu_, -(b - t)) - mu_).sum() for b in beta)
    worst = max(worst, left / right if right > 1e-12 else 0)
    Qhat = np.fft.fft(Q)
    k = idx
    muhat = np.fft.fft(mu_)
    form = muhat[(k - kap) % M] * np.array([np.sum(w * e(lam * beta + kk * Y)) for kk in k])
    assert np.abs(Qhat - form).max() < 1e-9
print("Prop. F, Step 2: max of left/right over 200 trials =", worst, "(must be <= 1)")
assert worst <= 1 + 1e-9
print("all identities agree")

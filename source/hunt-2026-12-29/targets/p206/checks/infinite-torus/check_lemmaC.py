"""Numerical check of the continuum lemma on 4-clusters."""
import numpy as np
rng = np.random.default_rng(3)
h = 0.001
X = np.arange(-8000, 8001) * h            # xi grid, symmetric
n = len(X)
def bump(x):
    y = np.zeros_like(x); k = np.abs(x) < 1; y[k] = np.exp(-1 / (1 - x[k]**2)); return y
r = bump(X / 0.5); r /= r.sum() * h
r2 = np.convolve(r, r, 'same') * h
# random rough odd a(psi), |a|<=1, support |cot|<=2
lev = rng.uniform(-1, 1, 400)
a = np.zeros(n)
pos = X > 0
idx = np.minimum((X[pos] / 2 * 400).astype(int), 399)
a[pos] = np.where(X[pos] <= 2, lev[idx], 0)
# natural constraint int a sin2psi dpsi = 0 : int a 2xi/(1+xi^2)^2 dxi = 0
wgt = 2 * X / (1 + X**2)**2
bb = np.where((np.abs(X) <= 2), np.sign(X), 0)
apos = np.where(pos, a, 0)
aodd = apos - apos[::-1]
aodd -= bb * (aodd * wgt).sum() / (bb * wgt).sum()
at = aodd / (np.pi * (1 + X**2)**2)
print("constraint", (X * at).sum() * h, "max|a|", np.abs(aodd).max())
atp = np.maximum(at, 0)
S1 = atp + 2 * (atp.sum() * h) * r + (np.convolve(atp, r2, 'same') * h)[::-1]
hh = np.convolve(at, r2, 'same') * h
I = np.cumsum(hh) * h
I = 0.5 * (I + I[::-1])
print("int I", I.sum() * h, "sup |I|", np.abs(I).max(), "I at ends", I[0], I[-1])
R0 = np.abs(I).max() * 1.1 * np.where(np.abs(X) <= 3, 1, np.where(np.abs(X) >= 4, 0, 0.5 * (1 + np.cos(np.pi * (np.abs(X) - 3)))))
Bp = I + R0; Bm = R0
for eps in (0.2, 0.1, 0.05):
    S2 = np.zeros(n); ks = np.arange(int(eps / h), int(2 * eps / h) + 1, 5)
    for k in ks:
        s = k * h
        S2 += (Bp + np.roll(Bp, -k) + Bm + np.roll(Bm, k)) / (2 * s) / len(ks)
    Sig = S1 + S2
    dif = np.pi * (1 + X**2)**2 * (Sig - Sig[::-1]) - aodd
    e = np.pi * (1 + X**2)**2 * Sig
    print("eps", eps, " sup error of e(psi)-e(-psi)-a:", np.abs(dif).max(), " sup e:", e.max(), " min Sig:", Sig.min())

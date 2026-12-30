"""Numerical sanity checks of identities / elementary inequalities used in RESULT-SLOPE-0.md.
They are NOT part of any proof; they only guard against sign and constant slips in the hand verification."""
import numpy as np
from fractions import Fraction as Fr

rng = np.random.default_rng(1)
ok = True


def report(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + extra if extra else ""))


# --- 1. sin^2 x/x^2 <= 2/(1+x^2) and FT of (2/l) exp(-2|s|/l)
x = np.linspace(1e-6, 200, 2_000_001)
report("symbol bound sin^2x/x^2 <= 2/(1+x^2)", np.all((np.sin(x) / x) ** 2 <= 2 / (1 + x**2) + 1e-15))
l = 0.37
s = np.linspace(-40 * l, 40 * l, 4_000_001)
kap = 2 / l * np.exp(-2 * np.abs(s) / l)
for z in (0.0, 0.3, 1.7, 5.0):
    val = np.trapezoid(kap * np.cos(2 * np.pi * z * s), s)
    report(f"FT kappa at {z}", abs(val - 2 / (1 + np.pi**2 * l**2 * z**2)) < 1e-6, f"{val:.6f}")

# --- 2. cyclic model of (3.1) and of (3.6)
N = 61
phi = rng.integers(0, N, size=N)
Eset = np.array([y for y in range(N) if rng.random() < 0.6])
F = rng.normal(size=N) + 1j * rng.normal(size=N)
G = rng.normal(size=N) + 1j * rng.normal(size=N)
H = rng.normal(size=N) + 1j * rng.normal(size=N)
idx = np.arange(N)
L1 = sum(np.sum(F[(idx + phi[y]) % N] * G[(idx + y) % N] * H) for y in Eset)
L2 = sum(np.sum(G * F[(idx - y + phi[y]) % N] * H[(idx - y) % N]) for y in Eset)
L3 = sum(np.sum(F * G[(idx + y - phi[y]) % N] * H[(idx - phi[y]) % N]) for y in Eset)
report("(3.1) both forms", abs(L1 - L2) < 1e-9 and abs(L1 - L3) < 1e-9)


def D(F, s):
    return F * np.conj(np.roll(F, -s))  # F(u) conj F(u+s)


kappa = rng.random(N)
kappa = kappa + np.roll(kappa[::-1], 1)  # even function on Z_N
lhs = 0
for y in Eset:
    for y2 in Eset:
        s_ = (phi[y2] - phi[y]) % N
        Ds = D(F, s_)
        for sig in range(N):
            lhs += kappa[sig] * np.sum(Ds * np.conj(np.roll(Ds, -sig)))
mu = np.array([np.sum(np.exp(2j * np.pi * z * phi[Eset] / N)) for z in range(N)])
rhs = 0
for sig in range(N):
    hat = np.fft.fft(D(F, sig))
    rhs += kappa[sig] * np.sum(np.abs(hat) ** 2 * np.abs(mu) ** 2) / N
report("(3.6) interchange of s and sigma", abs(lhs - rhs) < 1e-6 * abs(rhs), f"{lhs:.6g} vs {rhs:.6g}")

# --- the expansion of ||T(F,G)||^2 used in Step 1 of Rule 2
T = sum(F[(idx + phi[y]) % N] * G[(idx + y) % N] for y in Eset)
lhs = np.sum(np.abs(T) ** 2)
rhs = 0
inE = set(Eset.tolist())
for t in range(N):
    for y in Eset:
        if (y + t) % N in inE:
            st = (phi[(y + t) % N] - phi[y]) % N
            rhs += np.sum(G * np.conj(np.roll(G, -t)) * D(F, st)[(idx - y + phi[y]) % N])
report("Step 1 of Rule 2 (square, v = x+y)", abs(lhs - rhs) < 1e-6 * lhs)

# --- 3. Lemma 3.2: ratio sum_J sup_J |k^|^2 / (l ||k||^2) for random k on [0,1]
worst = 0
M = 256
tt = (np.arange(M) + 0.5) / M
for trial in range(200):
    kind = trial % 4
    if kind == 0:
        k = rng.normal(size=M)
    elif kind == 1:
        k = np.sign(rng.normal(size=M))
    elif kind == 2:
        k = np.exp(2j * np.pi * rng.uniform(0, 80) * tt**2)
    else:
        k = (tt < rng.uniform(0.01, 1)).astype(float)
    pad = 16
    ks = np.fft.fft(k, M * pad) / M  # samples of k^ at spacing 1/pad (up to a phase)
    p = np.abs(ks) ** 2
    sup = p.reshape(M, pad).max(axis=1).sum()
    worst = max(worst, sup / np.mean(np.abs(k) ** 2))
report("Lemma 3.2 constant <= 2+4 pi^2", worst < 2 + 4 * np.pi**2, f"worst ratio seen {worst:.3f}")

# --- 4. constants of Section 7, exact arithmetic
d = Fr(1, 10**14)
sd = Fr(1, 10**7)
eta = Fr(1, 1000)
report("Step 1: |Y_z| >= 0.05 l", Fr(3) - Fr(29, 10) - d - 3 * d >= Fr(5, 100))
report("Step 1: (2d+2eta)/0.05 <= 0.05", (2 * d + 2 * eta) / Fr(5, 100) <= Fr(5, 100))
report("Step 1: 0.22+0.05 <= 0.3", Fr(22, 100) + Fr(5, 100) <= Fr(3, 10))
report("(7.5): |E'|-2(0.4+0.05) >= 1", 2 - d - 2 * (Fr(4, 10) + Fr(5, 100)) >= 1)
report("Step 2: (4+16pi^2)*6 <= 1000", (4 + 16 * np.pi**2) * 6 <= 1000)
report("Step 2: 80 d + 250 d^2 <= 100 d", 80 * d + 250 * d**2 <= 100 * d)
report("Step 3: 800+12 <= 900", 812 <= 900)
report("Step 3: 3600 sqrt d + 3d <= eta", 3600 * sd + 3 * d <= eta)
report("Lemma 7.2: 6 delta_2 < 1/2 for delta_2 <= 1/20", Fr(6, 20) < Fr(1, 2))
report("Lemma 6.1: sqrt(1-8 eps) > 0.95 for eps = 1/100", (1 - 0.08) ** 0.5 > 0.95)
report("reduction: 2 delta + 1/16 delta + eta <= 2 eta", 2 * d + d / 16 + eta <= 2 * eta)
print("ALL PASS" if ok else "SOMETHING FAILED")

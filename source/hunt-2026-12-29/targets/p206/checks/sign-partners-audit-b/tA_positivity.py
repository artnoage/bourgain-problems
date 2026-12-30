"""5.5, small analogue: e = 4 (P = 81, s = 5) so that Pi_e, g_{e+1} make sense and Lemma 2.6 can be checked by enumeration.
theta >= 0 on T with zero set an interval that meets every 243-fibre at most once.  Smallest eigenvalue of P_V theta P_V (frequencies |n| <= Nmax)
for V = {S_1 = -1}, {S_1 = +1}, with S_1 = S_0 for |n| <= L_1, g_5 beyond, S_0 = pi in Pi_4 for |n| > L_0 and RANDOM for |n| <= L_0.
Claim tested: a lower bound that does not deteriorate when L_1 grows.  (The compression to |n| <= Nmax can only increase the infimum.)"""
import numpy as np
from gad import smoothstep
rng = np.random.default_rng(4)
def ab(n, P): n = np.asarray(n) % P; return np.minimum(n, P - n)
def g(e, n): return np.where(ab(n, 3 ** e) <= 3 ** e / 8, -1, 1)
def Pi(e, n):
    P = 3 ** e; s = P // 16; tw = np.isin(np.asarray(n) % P, [(2 * r) % P for r in range(-s, s + 1)]); a = ab(n, P)
    return [g(e, n), np.where(a <= s, -1, 1), np.where(tw, -1, 1), np.where((a > 0) & (a <= 2 * s), -1, 1)]
# Lemma 2.6 by enumeration for e = 7, 8, 9 (all residues)
for e in (7, 8, 9):
    P = 3 ** e; n = np.arange(3 * P); s = P // 16
    Rm = (n % P > 3 * P / 8) & (n % P < 5 * P / 8); Rp = np.isin(n, 2 * np.arange(1, s // 2 + 1)); R0 = ab(n, P) <= P / 8
    for pi in Pi(e, n) + [g(e + 1, n)]:
        assert not (Rm & (pi == -1)).any() and not (Rp & (pi == 1)).any()
    assert not (R0 & (g(e, n) == 1)).any()
    assert Rm[:P].sum() >= P / 5 and Rp.sum() >= 3 * P / 100 and R0[:P].sum() >= P / 5
print("Lemma 2.6 verified by enumeration for e = 7, 8, 9")

e = 4; Nmax = 1000; G = 1 << 13; t = np.arange(G) / G - .5
theta = np.fft.ifftshift(smoothstep((abs(t) - .0015) / .05))
th = np.fft.fft(theta).real / G                                   # even function: real coefficients
n = np.arange(-Nmax, Nmax + 1)
for L0 in (0, 60):
    low = rng.choice([-1, 1], L0 + 1)
    for ip, pi in enumerate(Pi(e, n)):
        S0 = pi.copy(); m = abs(n) <= L0
        if L0: S0[m] = low[abs(n[m])]
        row = []
        for L1 in (100, 200, 400, 800):
            S1 = np.where(abs(n) <= L1, S0, g(e + 1, n)); r = []
            for sg in (-1, 1):
                V = n[S1 == sg]; A = th[(V[:, None] - V[None, :]) % G]
                r.append(np.linalg.eigvalsh(A)[0])
            row.append("%.1e/%.1e" % tuple(r))
        print("L0=%2d, S_0 = pi^(%d) beyond L0: min eig on {S_1=-1}/{S_1=+1} for L1 = 100, 200, 400, 800:  %s" % (L0, ip, "  ".join(row)))

"""Construction of Lemma 3.4 for P=81, s=5, Y=Y'=point, with a moving frozen set (two families of arcs)."""
import numpy as np
rng = np.random.default_rng(7)
P, s = 81, 5
r = 200; n = P * r                                    # grid; t=(j+tau)/P, tau=i/r
tau = np.arange(r) / r
Ja = np.array([3, 4, 5, 20, 60, 61]); Jb = np.array([5, 7, 33, 70])
assert len(set(Ja) | set(Jb)) <= 2 * s
def inF(i):                                           # F^(i), i=1,2,3
    d = .02 * i; M = np.zeros((P, r), bool)
    M[np.ix_(Ja, (tau >= .2 - d - 1e-12) & (tau <= .5 + d + 1e-12))] = True
    M[np.ix_(Jb, (tau >= .6 - d - 1e-12) & (tau <= .8 + d + 1e-12))] = True
    return M
F1, F2, F3 = inF(1), inF(2), inF(3)
print("nu_P(F3) =", F3.sum(0).max(), "<= 2s =", 2 * s)

def Bs(J):
    G = rng.choice(P, 2 * s - len(J), replace=False)
    z = np.concatenate([np.array(sorted(J), float) / P, (G + 1 / 3) / P]); x = np.arange(P) / P
    B0 = np.prod(2 * np.sin(np.pi * (x[:, None] - z[None])), 1); B1 = np.prod(2 * np.sin(2 * np.pi * (x[:, None] - z[None])), 1)
    B0[list(J)] = 0; B1[list(J)] = 0
    return B0 / np.abs(B0).max(), B1 / np.abs(B1).max()

def linmap(J):
    """matrix phi -> (A0,A1), minimal norm, constraints as in Lemma 3.2"""
    J = sorted(J); Jc = [j for j in range(P) if j not in J]; B0, B1 = Bs(J); m = len(Jc); x = np.array(Jc) / P
    C = np.zeros((m + 2 * (2 * s + 1), 2 * m))
    C[:m, :m] = np.diag(B0[Jc]); C[:m, m:] = np.diag(B1[Jc]); k = m
    for q in range(0, s + 1):
        C[k, :m] = np.cos(2 * np.pi * q * x); k += 1
        if q: C[k, :m] = np.sin(2 * np.pi * q * x); k += 1
    for q in range(0, s + 1):
        C[k, m:] = np.cos(4 * np.pi * q * x); k += 1
        if q: C[k, m:] = np.sin(4 * np.pi * q * x); k += 1
    sv = np.linalg.svd(C, compute_uv=False)
    pin = np.linalg.pinv(C, rcond=1e-12)[:, :m]
    return Jc, B0, B1, pin, (sv > 1e-10 * sv[0]).sum(), C.shape[0]

def alphas(J):
    J = sorted(J); Jc = [j for j in range(P) if j not in J]; B0, _ = Bs(J)
    a2 = B0 ** 2 / np.mean(B0 ** 2)
    x = np.array(Jc) / P; C = [np.ones(len(Jc))]; rhs = [P]
    for q in range(1, 2 * s + 1): C += [np.cos(2 * np.pi * q * x), np.sin(2 * np.pi * q * x)]; rhs += [0, 0]
    sol = np.linalg.lstsq(np.array(C), np.array(rhs, float), rcond=None)[0]
    a1 = np.zeros(P); a1[Jc] = sol
    return a1, a2

def smooth_part(arcs):                                # partition of unity subordinate to arcs in tau (mod 1)
    W = []
    for a, b in arcs:
        c, h = (a + b) / 2, (b - a) / 2; d = np.abs((tau - c + .5) % 1 - .5) / h
        W.append(np.where(d < 1, np.exp(-1 / np.maximum(1e-12, 1 - np.minimum(d, 1) ** 2)), 0))
    W = np.array(W); return W / W.sum(0)
arcs = [(.165, .535), (.525, .575), (.565, .835), (.825, 1.175)]; Jl = [Ja, [], Jb, []]
arcs2 = [(.145, .555), (.5405, .5595), (.545, .855), (.845, 1.155)]; Jl2 = [Ja, [], Jb, []]
mu = smooth_part(arcs); mu2 = smooth_part(arcs2)
assert np.isfinite(mu).all() and np.isfinite(mu2).all()

# phi: smooth, zero on F2, mean zero
t = (np.arange(P)[:, None] + tau[None]) / P
raw = sum(rng.normal() * np.cos(2 * np.pi * (k * t + rng.random())) for k in list(range(1, 12)) + [80, 81, 82, 162, 243])
def cut():
    M = np.ones((P, r))
    def f(a, b): d = np.maximum(np.maximum(a - tau, tau - b), 0); return np.where(d > 0, 1 - np.exp(-(d / .02) ** 2), 0)
    for j in Ja: M[j] *= f(.16, .54)
    for j in Jb: M[j] *= f(.56, .84)
    return M
c = cut(); phi = raw * c; phi -= c * phi.mean() / c.mean(); phi *= 1e-6 / np.abs(phi).max()
assert np.abs(phi[F2]).max() == 0 and abs(phi.mean()) < 1e-20
lam = np.sqrt(np.abs(phi).max())
al = [np.zeros((P, r)), np.zeros((P, r))]
for g, J in enumerate(Jl2):
    a1, a2 = alphas(J); al[0] += a1[:, None] * mu2[g][None]; al[1] += a2[:, None] * mu2[g][None]
pb = phi.mean(0, keepdims=True)
pairs = [(pb * al[0] / lam, lam * al[1], 2)]
psi = phi - pb * al[0] * al[1]
print("psi: max on F2 %.1e, max fibre sum %.1e" % (np.abs(psi[F2]).max(), np.abs(psi.sum(0)).max()))
for be, J in enumerate(Jl):
    Jc, B0, B1, pin, rk, neq = linmap(J)
    on = mu[be] > 0
    A = np.zeros((2, P, r)); sol = pin @ psi[Jc][:, on]
    A[0][np.ix_(Jc, on)] = sol[:len(Jc)]; A[1][np.ix_(Jc, on)] = sol[len(Jc):]
    # mu~: 1 on supp mu, supported in U: on the grid we take the indicator of the support of mu (only the t-smoothness is lost)
    print("  J of size %2d: rank %d of %d equations (one linear relation: sum phi = 0)" % (len(J), rk, neq))
    pairs.append((mu[be] * A[0] / lam, lam * on * B0[:, None], 0)); pairs.append((mu[be] * A[1] / lam, lam * on * B1[:, None], 1))
print("sum of products - phi: %.1e (phi of size %.1e);  max |A|,|B| / sqrt|phi| = %.1f" % (np.abs(sum(a * b for a, b, _ in pairs) - phi).max(), np.abs(phi).max(), max(max(np.abs(a).max(), np.abs(b).max()) for a, b, _ in pairs) / lam))
print("zero on F1: %.1e" % max(max(np.abs(a[F1]).max(), np.abs(b[F1]).max()) for a, b, _ in pairs))
N = np.arange(n); N = np.where(N > n // 2, N - n, N); aP = np.minimum(N % P, P - N % P)
T = np.isin(N % P, [(2 * q) % P for q in range(-s, s + 1)])
G = [np.where(aP <= s, -1, 1), np.where(T, -1, 1), np.where((aP > 0) & (aP <= 2 * s), -1, 1)]
bad = 0
for a, b, i in pairs:
    fa = np.fft.fft(a.reshape(-1)) / n; fb = np.fft.fft(b.reshape(-1)) / n; g = G[i].copy(); ga = g.copy(); gb = g.copy()
    if i == 2: ga[0] = -1; gb[0] = -1
    bad = max(bad, np.abs(fa[ga == -1]).max() / np.abs(fa).max(initial=1e-300), np.abs(fb[gb == 1]).max() / np.abs(fb).max())
print("spectra outside the prescribed classes (relative): %.1e" % bad)

"""Illustration for (2.5)/(2.4) of [B]: the mean lateral slope E|T'| of the law at places on heavy strands and at places far from all strands
(where the density is smaller by a factor 1e-4 .. 1e-5).  One fixed t, Gaussian xi (nu = 8), lacunary vector valued f with |f'| = 1.
usage: far_places.py N A seed nsamples background"""
import sys, numpy as np
from scipy.integrate import solve_ivp
N = int(sys.argv[1]); A = float(sys.argv[2]); seed = int(sys.argv[3]); ns = int(sys.argv[4]); bg = float(sys.argv[5])
rng = np.random.default_rng(seed)
y = np.arange(N) / N
kk = np.fft.fftfreq(N, 1.0 / N)
Fm = np.fft.fft(np.eye(N), axis=0)
k1 = 2j * np.pi * kk; k1n = k1.copy(); k1n[N // 2] = 0
D1 = np.real(np.fft.ifft(k1n[:, None] * Fm, axis=0)); D2 = np.real(np.fft.ifft((k1 ** 2)[:, None] * Fm, axis=0))
RT, AT = 1e-8, 1e-10
kappa, K1 = 0.1, 20.0
A1 = K1 * A
s0, S = 1e-6, 1.0
n0 = np.log(s0); s1 = s0 * np.exp(-3)
lam0 = bg + np.exp(60 * (np.cos(2 * np.pi * (y - 0.2)) - 1)) + 0.3 * np.exp(60 * (np.cos(2 * np.pi * (y - 0.35)) - 1))
K = 4
kj = 2 * np.pi * 2.0 ** np.arange(K); th = rng.uniform(0, 2 * np.pi, K)
f0 = np.concatenate([np.cos(kj[:, None] * y + th[:, None]) / kj[:, None], np.sin(kj[:, None] * y + th[:, None]) / kj[:, None]]) / np.sqrt(K)


def step(x):
    x = np.clip(x, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0); b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)


gx, gw = np.polynomial.legendre.leggauss(16)
Psip = lambda p: 1 - step((np.abs(p) - A) / A)
def Psi(p):
    ap = np.abs(p); ex = np.clip(ap - A, 0, A)
    return np.sign(p) * (np.minimum(ap, A) + (Psip(A + ex[..., None] * (gx + 1) / 2) * gw).sum(-1) * ex / 2)
eta = lambda u: 1 - step((np.abs(u) / A1 - 0.5) / 0.5)
etap = lambda u: (eta(u + 1e-5 * A1) - eta(u - 1e-5 * A1)) / (2e-5 * A1)
solc = solve_ivp(lambda s, c: 0.5 * c * (D2 @ c) - (D1 @ c) ** 2, (0, S), lam0 ** -0.5, method="Radau",
                 jac=lambda s, c: 0.5 * np.diag(D2 @ c) + 0.5 * c[:, None] * D2 - 2 * (D1 @ c)[:, None] * D1, rtol=RT, atol=AT, dense_output=True).sol
J2 = lambda s: (lambda c: c[:, None] * D2 - 2 * (D1 @ c)[:, None] * D1)(solc(s))
hs = [solve_ivp(lambda s, x: J2(s) @ x, (0, S), f0[i], method="Radau", jac=lambda s, x: J2(s), rtol=RT, atol=AT, dense_output=True).sol for i in range(2 * K)]
xs = solve_ivp(lambda s, x: J2(s) @ x - 2 * (D1 @ solc(s)), (0, S), np.zeros(N), method="Radau", jac=lambda s, x: J2(s), rtol=RT, atol=AT, dense_output=True).sol


def fields(s):
    c = solc(s); h = np.array([q(s) for q in hs]); G = (D1 @ h.T).T; al = 1 + D1 @ xs(s)
    return c, h, G, al, (G ** 2).sum(0) / al


Jq = lambda s: (lambda c: D1 @ (c[:, None] * D1) - 2 * (D1 @ np.diag(D1 @ c)) - 24 / s * np.eye(N))(solc(s))
qb = solve_ivp(lambda s, q: Jq(s) @ q + 24 * fields(s)[4] / s, (s1, S), fields(s1)[4], method="Radau", jac=lambda s, q: Jq(s), rtol=RT, atol=AT, dense_output=True).sol


def u_of(P, al, ph, Qs):
    base = al * Psi(ph); u = P - base
    for _ in range(60):
        un = u - (eta(u) * base + 0.5 * kappa * u * Qs + u - P) / (1 + etap(u) * base + 0.5 * kappa * Qs)
        if np.max(np.abs(un - u)) < 1e-14: return un
        u = un
    return u


nn = np.linspace(n0, n0 + 1, 6)
acc = np.zeros(N); accu = np.zeros(N); pb = np.zeros(N)
for q in range(ns):
    xi = rng.normal(size=2 * K)
    def co(s):
        c, h, G, al, Q = fields(s); return c, al, (xi @ G) / al, Q + qb(s)
    def rhs(sg, U):
        c, al, ph, Qs = co(-sg); P = D1 @ U; F = P - u_of(P, al, ph, Qs)
        return c * (D2 @ U) - 2 * c * (D1 @ F) + 2 * (D1 @ c) * F
    def jac(sg, U):
        c, al, ph, Qs = co(-sg); P = D1 @ U; u = u_of(P, al, ph, Qs); Th = etap(u) * al * Psi(ph) + 0.5 * kappa * Qs
        dF = (Th / (1 + Th))[:, None] * D1
        return c[:, None] * D2 - 2 * c[:, None] * (D1 @ dF) + 2 * (D1 @ c)[:, None] * dF
    sol = solve_ivp(rhs, (-S, -s0), xi @ fields(S)[1], method="Radau", jac=jac, rtol=1e-7, atol=1e-9, dense_output=True, max_step=S / 10).sol
    for n in nn:
        s = np.exp(n); c, h, G, al, Q = fields(s); U = sol(-s); P = D1 @ U
        acc += np.abs(P - xi @ G) / len(nn) / ns
        accu += np.abs(u_of(P, al, (xi @ G) / al, Q + qb(s))) / len(nn) / ns
    pb += (np.abs(xi @ (D1 @ f0.T).T) > A) / ns
near = lam0 > 0.05; far = lam0 < 3 * bg
l0 = np.sqrt(s0 * solc(s0))
print(f"N={N} A={A} seed={seed} samples={ns} background={bg}: density ratio {lam0.max()/lam0.min():.1e}, l at n_0: strands {l0[near].min():.1e}, gap {l0[far].max():.1e}")
print(f"  P(|<xi,f'>|>A) mean {pb.mean():.3f}")
print(f"  mean over xi of |T'|: strands mean {acc[near].mean():.4f} max {acc[near].max():.4f};  gap mean {acc[far].mean():.4f} max {acc[far].max():.4f}")
print(f"  mean over xi of |u| : strands mean {accu[near].mean():.4f} max {accu[near].max():.4f};  gap mean {accu[far].mean():.4f} max {accu[far].max():.4f}")

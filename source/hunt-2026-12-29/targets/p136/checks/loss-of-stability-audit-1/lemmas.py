"""Own numerical tests of Lemma 1, Lemma 2, Lemma 3 (independent w), with adversarial points for Lemma 3."""
import numpy as np
from math import log, exp, ceil, sqrt
rng = np.random.default_rng(2026)

# ---------- Lemma 1: parameters that just satisfy the hypothesis ----------
print("Lemma 1")
for mu, Lam, T in ((0.9, 1.0, 50.0), (0.6, 3.0, 40.0), (0.4, 1.0, 300.0)):
    m = 1
    while 4*(1 + 8*Lam*T/mu)*exp(-m*mu*mu/128) >= 1: m = int(m*1.02) + 1
    t = np.arange(4/(mu*Lam), T, 0.02/Lam); worst = 0; fails = 0; N = 40
    for _ in range(N):
        nu = rng.uniform(Lam, 2*Lam, m)
        K = np.zeros(len(t), complex)
        for a in np.array_split(nu, 1 + m//200): K += np.exp(-1j*np.outer(t, a)).sum(axis=1)
        K /= m; mx = np.abs(K).max(); worst = max(worst, mx); fails += mx > mu
    print(f"  mu={mu} Lam={Lam} T'={T}: m={m} (smallest allowed up to 2%), {N} random choices, failures {fails}, largest max|K| = {worst:.3f}")

# ---------- Lemma 2 ----------
worst = 0
for _ in range(20000):
    n, M, d = rng.integers(1, 5), rng.integers(1, 9), rng.integers(1, 6)
    c = (rng.normal(size=(M, n)) + 1j*rng.normal(size=(M, n)))*rng.uniform(0.2, 2, size=(M, 1)); u = rng.normal(size=n) + 1j*rng.normal(size=n)
    if rng.random() < .5: u = c[rng.integers(M)]                      # adversarial: u along one of the vectors
    G = (np.abs(c.conj()@c.T)**d).sum(axis=1).max()
    worst = max(worst, (np.abs(c.conj()@u)**(2*d)).sum()/(G*np.linalg.norm(u)**(2*d)))
print("Lemma 2: largest ratio lhs/rhs in 20000 tests:", worst, "(must be <= 1)")

# ---------- Lemma 3 with independent w ----------
print("Lemma 3 (ratios to the bounds 2 P rho (rho/r)^D, P (rho/r)^D, (2m)^{2s} P D (rho/r)^D; must be <= 1)")
def test3(m, d, M, s, R=1.0, noise=0.02, Lam=100.0, mu=0.5):
    D = 2*d; r = R/4; G = np.arange(m, 2*m); tau = 8/(mu*Lam); nu = rng.uniform(Lam, 2*Lam, m); ti = (np.arange(M) + .5)*tau
    c = r/np.sqrt(m)*np.exp(-1j*np.outer(ti, nu)); e = rng.normal(size=c.shape) + 1j*rng.normal(size=c.shape)
    c = c + noise*r*e/np.linalg.norm(e, axis=1, keepdims=True); th = rng.uniform(-np.pi, np.pi, M)
    Gam = (np.abs(c.conj()@c.T)**d).sum(axis=1).max()/r**D
    if Gam > 2: return None
    w2 = G.astype(float)**(2*s)
    def ratios(z1, w1, u, v):           # u_n = n^s z_n, v_n = n^s w_n; normalised to rho = max norm
        rho = max(sqrt(abs(z1)**2 + np.linalg.norm(u)**2), sqrt(abs(w1)**2 + np.linalg.norm(v)**2))
        q = (c.conj()@u)/r**2; qt = (c@v)/r**2; S = (np.exp(1j*th)*z1 - np.exp(-1j*th)*w1)/2j
        base = (rho/r)**D
        F = abs((q**d*qt**d*S).sum())/(2*rho*base); X1 = 0.5*abs((q**d*qt**d*np.exp(-1j*th)).sum())/base
        XG = np.linalg.norm(w2*d/r**2*((q**d*qt**(d-1)*S)@c))/((2*m)**(2*s)*D*base)
        return np.array([F, X1, XG])
    best = np.zeros(3)
    def normal(z1, w1, u, v):
        a = sqrt(abs(z1)**2 + np.linalg.norm(u)**2); b = sqrt(abs(w1)**2 + np.linalg.norm(v)**2); return z1/a, w1/b, u/a, v/b
    for k in range(3):                  # random hill climbing for each of the three ratios
        for start in range(6):
            i = rng.integers(M); p = rng.uniform(0.05, 0.6)
            x = normal(p*np.exp(-1j*th[i])*1j, -p*np.exp(1j*th[i])*1j, c[i]/np.linalg.norm(c[i]), c[i].conj()/np.linalg.norm(c[i])) if start < 4 else \
                normal(*(rng.normal(size=2) + 1j*rng.normal(size=2)), rng.normal(size=m) + 1j*rng.normal(size=m), rng.normal(size=m) + 1j*rng.normal(size=m))
            f = ratios(*x)[k]; step = 0.3
            for it in range(1500):
                y = normal(x[0] + step*(rng.normal() + 1j*rng.normal())*.5, x[1] + step*(rng.normal() + 1j*rng.normal())*.5,
                           x[2] + step*(rng.normal(size=m) + 1j*rng.normal(size=m))/sqrt(2*m), x[3] + step*(rng.normal(size=m) + 1j*rng.normal(size=m))/sqrt(2*m))
                g = ratios(*y)[k]
                if g > f: x, f = y, g; step *= 1.3
                else: step *= 0.97
                if step < 1e-5: step = 0.05
            best[k] = max(best[k], f)
    return Gam, best
for par in ((40, 4, 30, 0.5), (60, 6, 100, 1.0), (100, 8, 300, 0.2), (30, 5, 20, 2.0)):
    out = test3(*par); print("  m,d,M,s =", par, "->", None if out is None else (f"Gamma/r^D = {out[0]:.3f}", "ratios F, X_1, X_G:", np.round(out[1], 4)))

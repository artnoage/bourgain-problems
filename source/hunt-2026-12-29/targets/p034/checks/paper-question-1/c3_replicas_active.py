"""(a) (3.8) and (3.9) for the true maximisers nu_M, and the formula omega = (1/ell) int phi(x-x') dnu2;
(b) Lemma 3.3 for random and for optimised pairs nu, mu (Nelder-Mead), quasi-independent sets;
(c) (3.11): for arbitrary f > 0 on G:  int int f(z)f(y) f(z+y)^(1/2) f(z-y)^(1/2) <= (int f^(3/2))^2;
(d) Remark 1: cF_A(s) >= K ell log(1 + s^2/(4K^2))."""
import itertools
import numpy as np
from scipy.optimize import minimize
from lib3 import *

rng = np.random.default_rng(2)


def quasi_independent(G, Q):
    for n in itertools.product((-1, 0, 1), repeat=len(Q)):
        if any(n):
            s = G.zero
            for k, e in zip(Q, n):
                if e == 1:
                    s = G.add[s, k]
                elif e == -1:
                    s = G.sub[s, k]
            if s == G.zero:
                return False
    return True


def maximal_qi(G, act):
    Q = []
    for k in rng.permutation(act):
        if quasi_independent(G, Q + [int(k)]):
            Q.append(int(k))
    return Q


print('(a) group, delta: tests, min slack of (3.8), min slack of (3.9) = 4 d^-4 logN(..)-log|U|, max |U|, error of omega')
for mods, delta in [((2, 2, 2), .3), ((2, 2, 2), .1), ((3, 3), .2), ((5,), .2), ((6,), .2), ((4, 2), .2), ((2, 2, 2, 2), .1),
                    ((9,), .15), ((12,), .1), ((3, 3, 2), .1), ((2,) * 5, .08), ((4, 4), .1)]:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    s8 = s9 = np.inf
    Umax, err, cnt = 1, 0, 0
    for rep in range(40):
        A = sorted(rng.choice(nz, size=rng.integers(1, len(nz) + 1), replace=False))
        ell = G.ell
        K = len(A) / ell
        TA = G.T[A]
        phi = TA.real.sum(0) / K
        kap2 = rng.choice([.05, .3, 1.])
        scale = rng.choice([.3, 1., 3.])
        M = scale * np.sqrt(kap2 / K) * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A)))
        h = (M @ TA).real
        nu, lo, up, lam = V(G, h, delta)
        w = np.exp(h - h.max())
        Z = np.exp(h.max()) * w.mean()
        mu = w / w.sum()
        D = (nu * np.log(nu / mu)).sum()
        c = np.abs(G.hat(nu))
        act = [k for k in nz if c[k] >= delta - 1e-8]
        U = G.gen(act)
        Umax = max(Umax, len(U))
        EA, mass = cond_exp(G, nu, U, TA)
        om = (nu * np.abs(EA) ** 2).sum() / len(A)
        lab, k = G.cosets(U)
        nu2 = np.where(lab[:, None] == lab[None, :], np.outer(nu, nu) / mass[lab][:, None], 0)
        om2 = (nu2 * phi[G.sub]).sum() / ell
        err = max(err, abs(om - om2), abs(nu2.sum() - 1))
        rhs = 2 * D + np.log(len(U)) + np.log((np.outer(mu, mu) * np.exp(2 * kap2 * phi[G.sub])).sum())
        s8 = min(s8, rhs - 2 * kap2 * ell * om)
        m4 = (np.abs(G.hat(mu)) ** 4).sum()
        s9 = min(s9, 4 * delta ** -4 * np.log(G.N) * (2 * D + .5 * np.log(m4)) - np.log(len(U)))
        Q = maximal_qi(G, act)
        assert G.gen(Q) == U
        assert delta ** 4 / 4 * len(Q) <= 2 * D + .5 * np.log(m4) + 1e-10
        cnt += 1
    print(mods, delta, cnt, f'{s8:.4f} {s9:.4f} {Umax} {err:.1e}')

print('(b) group, Q, delta: sup of (delta^4/4) n / (2D + log(sum |mu^|^4)/2), found by optimisation (must be <= 1)')
for mods, Q in [((2,), [1]), ((3,), [1]), ((5,), [1]), ((2, 2), [1, 2]), ((3, 3), [1, 3]), ((8,), [1, 3]), ((9,), [1, 3]),
                ((7,), [1, 3]), ((2, 2, 2), [1, 2, 4]), ((13,), [1, 3, 9]), ((4, 4), [1, 4])]:
    G = Grp(mods)
    if not quasi_independent(G, Q):
        print(mods, Q, 'not quasi-independent')
        continue
    best = 0
    for rep in range(12):
        def ratio(p):
            a, b = p[:G.n], p[G.n:]
            nu = np.exp(a - a.max()); nu /= nu.sum()
            mu = np.exp(b - b.max()); mu /= mu.sum()
            d = np.abs(G.hat(nu))[Q].min()
            den = 2 * (nu * np.log(nu / mu)).sum() + .5 * np.log((np.abs(G.hat(mu)) ** 4).sum())
            return -(d ** 4 / 4 * len(Q)) / max(den, 1e-300) if den > 1e-12 else 0
        a0 = sum((G.T[q] * np.exp(1j * rng.uniform(0, 2 * np.pi))).real for q in Q) * rng.choice([.1, .5, 1, 2])
        p0 = np.concatenate([a0, a0 * rng.uniform(.3, 1)]) + .05 * rng.normal(size=2 * G.n)
        r = minimize(ratio, p0, method='Nelder-Mead', options=dict(maxiter=6000, maxfev=6000, xatol=1e-7, fatol=1e-10))
        best = max(best, -r.fun)
    print(mods, Q, f'{best:.4f}')

print('(c) (3.11) for random f: max of left / right (must be <= 1); right side with one Hoelder on three pairs is the same')
for mods in [(2, 2), (2, 2, 2), (3,), (3, 3), (4,), (5,), (6,), (12,), (4, 2)]:
    G = Grp(mods)
    mx = 0
    for rep in range(400):
        f = np.exp(rng.normal(size=G.n) * rng.choice([.1, 1, 4]))
        if rep % 4 == 0:
            f = np.where(rng.random(G.n) < .4, f, 1e-6)
        L = np.mean(f[:, None] * f[None, :] * np.sqrt(f[G.add]) * np.sqrt(f[G.sub]))
        mx = max(mx, L / np.mean(f ** 1.5) ** 2)
    print(mods, f'{mx:.6f}')

print('(d) Remark 1: min over tests of cF_A(s) - K ell log(1+s^2/4K^2) (must be >= 0)')
mn = np.inf
for mods in [(2, 2, 2), (3, 3), (5,), (6,), (4, 2), (2,) * 6, (12,), (16,), (9, 3)]:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    for rep in range(300):
        A = rng.choice(nz, size=rng.integers(1, len(nz) + 1), replace=False)
        U = G.gen(list(A))
        ell = np.log(len(U))
        K = len(A) / ell
        phi = G.T[A].real.sum(0) / K
        s = rng.choice([.01, .1, .5, 1, 3, 10])
        F = np.log(np.exp(s * phi - s * phi.max()).mean()) + s * phi.max()
        mn = min(mn, F - K * ell * np.log1p(s * s / (4 * K * K)))
print(f'{mn:.3e}')

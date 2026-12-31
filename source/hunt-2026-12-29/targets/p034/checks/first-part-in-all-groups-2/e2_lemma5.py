#!/usr/bin/env python3
"""Lemma 5, (4.1) and (4.5) of NOTE-FIRST-PART-IN-ALL-GROUPS.md with computed maximisers nu^M in small groups with torsion.

V(M) = max over nu in P_delta(G) of int H_M dnu - D(nu|dx) is computed by a barrier method; the multipliers give an upper bound from the dual problem
    V(M) = min over eta of log int exp(H_M - sum Re(eta_chi conj chi)) dx + delta sum |eta_chi|,
so V(M) is known up to the printed duality gap.
Test of Lemma 5: for random directions xi and eps -> 0
    R(eps) = V(M + eps xi) - V(M) - int H_{eps xi} dnu^M - 1/2 ||H_{eps xi} - Pi_M H_{eps xi}||^2   must be >= -C eps^3.
Floating point; no proof.
"""
import numpy as np, itertools, math
rng = np.random.default_rng(5)

def setup(ms):
    G = list(itertools.product(*[range(m) for m in ms])); n = len(G)
    chi = np.array([[np.exp(2j * np.pi * sum(a * b / m for a, b, m in zip(s, x, ms))) for x in G] for s in G])
    neg = [G.index(tuple((-a) % m for a, m in zip(s, ms))) for s in G]
    return G, chi, neg

def solve(H, chi, neg, delta, start=None):
    """barrier method (Newton) for the primal problem; returns nu and lower and upper bounds for V(M)"""
    n = len(H); R = [i for i in range(1, n) if i <= neg[i]]; U = np.array([np.real(chi[i]) for i in R]); W = np.array([np.imag(chi[i]) for i in R])
    nu = np.full(n, 1 / n)
    def f(nu, t):
        if nu.min() <= 0: return np.inf
        s = delta ** 2 - (U @ nu) ** 2 - (W @ nu) ** 2
        return np.inf if s.min() <= 0 else t * ((nu * np.log(n * nu)).sum() - H @ nu) - np.log(s).sum()
    t = 1.0
    while t < 3e10:
        for _ in range(60):
            a, b = U @ nu, W @ nu; s = delta ** 2 - a ** 2 - b ** 2; Gm = 2 * (a[:, None] * U + b[:, None] * W) / s[:, None]
            g = t * (np.log(n * nu) + 1 - H) + Gm.sum(0)
            He = np.diag(t / nu) + (U.T * (2 / s)) @ U + (W.T * (2 / s)) @ W + Gm.T @ Gm
            K = np.block([[He, np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
            d = np.linalg.solve(K, np.append(-g, 0))[:n]; dec = -g @ d
            if dec < 1e-9: break
            h = 1.0; f0 = f(nu, t)
            while f(nu + h * d, t) > f0 - .2 * h * dec and h > 1e-12: h /= 2
            nu = nu + h * d
        t *= 8
    p = H @ nu - (nu * np.log(n * nu)).sum()
    # dual bound from the multipliers of the barrier problem
    a, b = U @ nu, W @ nu; s = delta ** 2 - a ** 2 - b ** 2; lam = 2 / (s * (t / 8)); e = lam * a; e2 = lam * b
    E = H - e @ U - e2 @ W; m = E.max(); dv = m + math.log(np.exp(E - m).mean()) + delta * np.sqrt(e ** 2 + e2 ** 2).sum()
    return nu, p, dv

def qmax(S, ms):
    S = [s for s in S if any(s)]; best = 0
    def qi(Y):
        for e in itertools.product((-1, 0, 1), repeat=len(Y)):
            if any(e) and all(sum(c * y[i] for c, y in zip(e, Y)) % m == 0 for i, m in enumerate(ms)): return False
        return True
    for r in range(1, len(S) + 1):
        if any(qi(Y) for Y in itertools.combinations(S, r)): best = r
        else: break
    return best

worst = 0; gap = 0; ncase = 0; nact = 0; ratio45 = 0; mind = 9; order2 = 0
for ms in [(8,), (2, 4), (2, 2, 2), (3, 3), (12,), (2, 6), (4, 4), (2, 2, 4)]:
    G, chi, neg = setup(ms); n = len(G)
    for rep in range(9):
        delta = [0.15, .3, .5][rep % 3]
        A = [i for i in range(1, n) if rng.random() < .6] or [1]; size = rng.choice([1.0, 2.0, 4.0])
        M = size * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))) / math.sqrt(len(A))
        H = np.real(M @ chi[A]); nu, p, dv = solve(H, chi, neg, delta); gap = max(gap, dv - p); ncase += 1
        hat = chi.conj() @ nu; near = [i for i in range(1, n) if delta - abs(hat[i]) < 1e-6]; act = near
        nact += len(act) > 0; order2 += any(neg[i] == i for i in act)
        s = np.sqrt(nu); T = [0] + near; Q, sv, _ = np.linalg.svd((chi[T] * s).T, full_matrices=False); Q = Q[:, sv > 1e-9 * sv[0]]
        numu = np.exp(H - H.max()); Z = numu.mean() * math.exp(H.max()); numu /= numu.sum()
        DM = (nu * np.log(nu / numu)).sum(); mind = min(mind, DM - (math.log(Z) - p), -(DM - (math.log(Z) - p)))
        q = qmax([G[i] for i in near], ms); rhs = 4 / delta ** 4 * (2 * DM + .5 * math.log((np.abs(chi.conj() @ numu) ** 4).sum())); ratio45 = max(ratio45, q / rhs if q else 0)
        for _ in range(3):
            xi = rng.normal(size=len(A)) + 1j * rng.normal(size=len(A)); xi /= np.abs(xi).sum(); out = []
            for eps in (.2, .1, .05, .025):
                hx = eps * np.real(xi @ chi[A]); nu2, p2, d2 = solve(H + hx, chi, neg, delta)
                r = hx * s - Q @ (Q.conj().T @ (hx * s)); R = d2 - p - hx @ nu - .5 * np.real(np.vdot(r, r)); out.append(R / eps ** 3); gap = max(gap, d2 - p2)
            worst = min(worst, min(out)); trend = (out[0], out[-1])
            if out[-1] < -.05: print(ms, 'delta', delta, 'R/eps^3:', ' '.join('%.4f' % v for v in out))
print('cases', ncase, '; with active characters', nact, '; with an active character of order 2', order2, '; largest duality gap %.1e' % gap, '; smallest R(eps)/eps^3 %.4f' % worst, '; error in (4.1) %.1e' % -mind,
      '; largest quotient of the two sides of (4.5) %.4f' % ratio45)

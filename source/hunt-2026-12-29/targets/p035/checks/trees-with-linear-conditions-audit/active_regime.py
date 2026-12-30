"""Lemma 5, (star) and the pointwise estimates of 4.5 in the regime in which the truncation is ACTIVE.

In small examples of (H) the quotients |n(Q)| = |N_xi(Q)|/nu(Q) are at most 2^n, so for lambda >= 4 nothing is truncated.
Here the closed fluxes N are synthetic (they need not come from y_1..y_n): K equally likely values of xi, heavy tails,
N(R) = 0 at the roots, nu = E|N| + kappa_0 |L(Q)|.  Lemma 5 uses only these properties.  theta = 1 - smoothstep (C^2), C_1 explicit.

Checked (lambda = 4, 5, 6):
 (a') E sum nu(Q') B_p(n(Q'),nhat(Q)) <= E sum_b nu(b) p(n(b)) + (C_1/lam) sum beta
 (a") the same sum = (C_1/lam) int_{lam/2}^{3lam} [ E sum_b (|T(b)| - e^t nu(b))^+
                     + sum_Q E{ (|N(Q)|-e^t nu(Q))^+ - (|N(Q)|-e^t S(Q))^+ } ] dt          (second derivation, equality)
 (b') E sum |tau(Q)| <= (sum in a') + (C_1/lam) sum beta
 (c') E sum nu(Q') B_H <= E sum_b nu(b) H(n(b)) + (L^2/2) sum beta,   |dphi|^2 <= max(2 C_1^2, 2) B_H
 (d') pointwise:  |x||dchi|^2 <= (2 e^3 C_1/lam) B_p  (small steps),   |x||dchi| <= C B_p (other steps), the largest C is printed
"""
import numpy as np, sys
from trees import random_tree

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)


def th(u):
    u = np.clip(u, 0, 1)
    return 1 - u ** 3 * (10 - 15 * u + 6 * u * u)


TH1, TH2 = 1.875, 10 / np.sqrt(3)


def lg(n):
    with np.errstate(divide='ignore'):
        return np.log(np.abs(n))


def make(lam):
    C1 = max(1 + TH1 / lam, TH1 + TH2 / lam)
    L = 2 * np.exp(2 * lam)
    a, b = np.exp(lam / 2), np.exp(3 * lam)
    chi = lambda n: th(lg(n) / lam - 1)
    phi = lambda n: n * chi(n)

    def p(n):
        n = np.abs(n)
        m = np.clip(n, a, b)
        return np.where(n <= a, 0, C1 / lam * (n * np.log(m / a) - (m - a)))

    def dp(n):
        m = np.clip(np.abs(n), a, b)
        return np.sign(n) * C1 / lam * np.log(m / a)

    def Bp(x, y):
        # cancellation-free: |int_y^x (x-s) p''(s) ds| split at 0
        def part(x, u, v):          # int over s in [u,v] (0<=u<=v) of |x-s| C1/(lam s), x outside (u,v), clipped to [a,b]
            u = np.clip(u, a, b); v = np.clip(v, a, b)
            return C1 / lam * np.abs(x * np.log(v / u) - (v - u))
        ax, ay = np.abs(x), np.abs(y)
        same = x * y >= 0
        s1 = part(ax, np.minimum(ax, ay), np.maximum(ax, ay))
        # opposite signs: s from 0 to |x| on the side of x, and 0 to |y| on the other side with distance |x|+s
        yy = np.clip(ay, a, b)
        s2 = part(ax, np.zeros_like(ax), ax) + C1 / lam * (ax * np.log(yy / a) + (yy - a))
        return np.where(same, s1, s2)

    H = lambda n: np.where(np.abs(n) <= L, n * n / 2, L * np.abs(n) - L * L / 2)
    dH = lambda n: np.clip(n, -L, L)
    BH = lambda x, y: H(x) - H(y) - dH(y) * (x - y)
    return C1, L, chi, phi, p, Bp, H, BH


worst = dict(a=-9, a2=0, b=-9, c=-9, cphi=0, small=0, large=0)
act = []
K = 60000
for tr in range(12):
    lam = float(rng.choice([4., 5., 6.]))
    C1, L, chi, phi, p, Bp, H, BH = make(lam)
    T = random_tree(rng, int(rng.integers(2, 6)), 1, 3, int(rng.integers(1, 3)), 0.2)
    N = np.zeros((T.N, K))
    leaves = {R: T.L[R] for R in T.roots}
    for loop in range(int(rng.integers(3, 9))):
        R = T.roots[rng.integers(len(T.roots))]
        lv = leaves[R]
        if len(lv) < 2: continue
        b1, b2 = rng.choice(lv, 2, replace=False)
        # heavy tailed amounts on a random part of the probability space
        h = rng.choice([-1., 1.], K) * rng.random(K) ** (-rng.uniform(.6, 1.3)) * (rng.random(K) < rng.choice([1., .1, .003, .0002]))
        h *= rng.uniform(.01, 3)
        N[b1] += h; N[b2] -= h
    for v in reversed(T.order):
        if T.ch[v]: N[v] = N[T.ch[v]].sum(axis=0)
    nl = np.array([len(T.L[v]) for v in range(T.N)], float)
    EN = np.abs(N).mean(axis=1)
    if EN.sum() == 0: continue
    nu = EN + 1e-6 * EN.max() * nl
    n = N / nu[:, None]
    Sa = Sb = Sc = beta = 0.; sm = la = cph = 0.
    births = 0.
    for v in T.inner:
        c = T.ch[v]; S = nu[c].sum(); beta += S - nu[v]; nh = N[v] / S
        tau = nu[v] * phi(n[v])
        for q in c:
            B = Bp(n[q], nh); Sa += nu[q] * B.mean(); tau = tau - nu[q] * phi(n[q])
            bh = BH(n[q], nh); Sc += nu[q] * bh.mean()
            dphi = (phi(n[q]) - phi(nh)) ** 2
            ok = bh > 1e-9 * (1 + n[q] ** 2)
            if ok.any(): cph = max(cph, (dphi[ok] / bh[ok]).max())
            dchi = np.abs(chi(n[q]) - chi(nh)); x = np.abs(n[q])
            use = dchi > 1e-12
            if use.any():
                r = np.abs(lg(n[q][use]) - lg(nh[use])); sgn = n[q][use] * nh[use] > 0
                small = sgn & (r <= 1); q1 = x[use] * dchi[use]
                if small.any(): sm = max(sm, (q1[small] * dchi[use][small] / B[use][small]).max() * lam / C1)
                if (~small).any(): la = max(la, (q1[~small] / B[use][~small]).max())
        Sb += np.abs(tau).mean()
        an = np.abs(N[v]); u0, u1 = nu[v], S
        # exact t-integral of (|N|-e^t nu)^+ - (|N|-e^t S)^+ over [lam/2,3lam]
        def I(u):
            top = np.clip(lg(an / u), lam / 2, 3 * lam)
            return an * (top - lam / 2) - u * (np.exp(top) - np.exp(lam / 2))
        births += (I(u0) - I(u1)).mean()
    lf = T.leaves
    leafp = sum(nu[b] * p(n[b]).mean() for b in lf); leafH = sum(nu[b] * H(n[b]).mean() for b in lf)
    leafint = 0.
    for b in lf:
        an = np.abs(N[b]); top = np.clip(lg(an / nu[b]), lam / 2, 3 * lam)
        leafint += (an * (top - lam / 2) - nu[b] * (np.exp(top) - np.exp(lam / 2))).mean()
    tot = np.abs(N[lf]).mean(axis=1).sum()
    worst['a'] = max(worst['a'], (Sa - leafp - C1 / lam * beta) / tot)
    worst['a2'] = max(worst['a2'], abs(Sa - C1 / lam * (leafint + births)) / tot)
    worst['b'] = max(worst['b'], (Sb - Sa - C1 / lam * beta) / tot)
    worst['c'] = max(worst['c'], (Sc - leafH - L * L / 2 * beta) / (L * L * tot))
    worst['cphi'] = max(worst['cphi'], cph / max(2 * C1 ** 2, 2))
    worst['small'] = max(worst['small'], sm); worst['large'] = max(worst['large'], la)
    act.append((T.N, lam, float(np.abs(n).max()), Sa / tot, leafp / tot, C1 / lam * beta / tot, C1 / lam * births / tot, Sb / tot))
print('seed', seed)
print('nodes  lam   max|n|    E sum nu B_p   leaves term   (C1/lam)sum beta   births part (exact)   E sum|tau|   [all / E sum_b|T(b)|]')
for r in act: print('%4d  %4.0f  %9.0f  %11.4f  %11.4f  %15.4f  %15.4f  %12.4f' % r)
print("(a') max(lhs-rhs)            %.3e  (must be <= 0)" % worst['a'])
print('(a") max|lhs-rhs|            %.3e  (equality)' % worst['a2'])
print("(b') max(lhs-rhs)            %.3e  (must be <= 0)" % worst['b'])
print("(c') max(lhs-rhs)            %.3e  (must be <= 0)" % worst['c'])
print("(c') |dphi|^2/(max(2C1^2,2) B_H)  max %.4f  (must be <= 1)" % worst['cphi'])
print("(d') small steps: max |x||dchi|^2 lam/(C1 B_p) = %.4f  (bound 2e^3 = %.2f)" % (worst['small'], 2 * np.exp(3)))
print("(d') other steps: max |x||dchi|/B_p = %.4f  (an absolute constant)" % worst['large'])

"""Illustration (no proof): Lemma G7(i) of NOTE-LAW-FOR-RARE-LABELS.md for s=1, S={k}: the quotient E°|Z_J - Z°| / (etabar^2 Z°) for q = 2 ... 1000 labels.
Every label m != k is 0 or takes one of a few values (g,d) (= g_J^(m), D g_J^(m), alpha=1), with probabilities such that sum pi |g| <= eta_m, sum pi |d| <= eta_m (rarity, C_1=1).
Z° = |Dg|^2 + b Phi''(g_k)[d_k,d_k],  2|Dg|^2 = sum_m beta_m E d_m^2 (the label k itself and g* are left out: worst case).
The expectation is a Monte Carlo mean over samples with at least one active label, multiplied by the probability of that event."""
import sys
import numpy as np
from phi_lib import phi, r1_, zz
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
r11 = r1_[int(round(1 / (zz[1] - zz[0])))]
s, b = 1, 1 / 6
nS = int(sys.argv[2]) if len(sys.argv) > 2 else 200


def one(q, etabar, mode):
    w = 10.0 ** rng.uniform(-2, 0, q) if mode % 2 else np.ones(q)
    sq = w / w.sum() * etabar                     # eta_m^(1/2), index 0 is the label k
    eta = sq ** 2
    tms = sq / (16 * etabar)
    t0 = min(etabar ** 2, tms.min() ** 2 * r11 / 2)
    beta = 1 / (etabar * sq)
    gk = np.clip(10.0 ** rng.uniform(-1, 1) * tms.max(), 0, 1) * rng.uniform(0.3, 1)
    dk = rng.choice([0.0, 1.0, 0.1, 0.01])
    # values of the labels m>=1: V values each, sizes relative to t_m
    V = 3
    G = np.clip(tms[1:, None] * 10.0 ** rng.uniform(-0.31, 1.3, (q - 1, V)), 0, 1) * rng.choice([-1, 1], (q - 1, V))
    kind = rng.integers(0, 3)
    Dv = (0 * G if kind == 0 else np.abs(G) * 10.0 ** rng.uniform(-1, 1, G.shape) if kind == 1 else 10.0 ** rng.uniform(-3, 0, G.shape))
    Dv = np.clip(Dv, 0, 1) * rng.choice([-1, 1], G.shape)
    fr = rng.dirichlet(np.ones(V), q - 1)
    P = eta[1:, None] * fr / np.maximum(np.abs(G), np.abs(Dv))
    tot = P.sum(1)
    P = P / (np.maximum(1, tot)[:, None] * (1 + 1e-9))   # probabilities at most 1
    pm = P.sum(1)
    Dg2 = 0.5 * (beta[1:, None] * P * Dv ** 2).sum()
    base = phi([gk], tms[:1], s, t0)[2][0, 0]
    Z0 = Dg2 + b * base * dk ** 2
    if Z0 == 0:
        return None
    p0 = np.prod(1 - pm)
    acc = np.zeros(nS)
    # samples conditioned on at least one active label: first active index by its exact law, the later ones free
    surv = np.concatenate([[1], np.cumprod(1 - pm)[:-1]])
    first = rng.choice(q - 1, size=nS, p=surv * pm / (surv * pm).sum())
    for it in range(nS):
        act = rng.uniform(size=q - 1) < pm
        act[:first[it]] = False
        act[first[it]] = True
        idx = np.nonzero(act)[0]
        val = [rng.choice(V, p=P[m] / pm[m]) for m in idx]
        z = np.concatenate([[gk], [G[m, v] for m, v in zip(idx, val)]])
        d = np.concatenate([[dk], [Dv[m, v] for m, v in zip(idx, val)]])
        H = phi(z, np.concatenate([tms[:1], tms[1:][idx]]), s, t0)[2]
        acc[it] = b * abs(d @ H @ d - base * dk ** 2)
    m = acc.mean() * (1 - p0)
    return m / (etabar ** 2 * Z0), acc.std() * (1 - p0) / np.sqrt(nS) / (etabar ** 2 * Z0), dict(q=q, etabar=etabar, gk_t=gk / tms[0], dk=dk, kind=int(kind), Eact=pm.sum())


for q in [int(a) for a in sys.argv[3].split(',')]:
    best = (0, 0, None)
    for etabar in (1.0, 0.3, 0.05):
        for tr in range(40):
            r = one(q, etabar, tr)
            if r and r[0] > best[0]:
                best = r
    print(f"q={q:4d}: largest quotient {best[0]:.2f} (+- {best[1]:.2f}) at {best[2]}", flush=True)

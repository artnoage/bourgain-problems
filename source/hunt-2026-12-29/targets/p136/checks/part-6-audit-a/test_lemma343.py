#!/usr/bin/env python3
"""Lemma 34.3 for random / adversarial Hamiltonians which (nearly) saturate (A2), (A3).
At a fixed X:   H(P) = |P|^2/2 + a(P) - V(P),   V = (sqrt(G) + 0.005 psi(P))^2,  psi 1-Lipschitz, psi(P_i) = 0
so |dV/dP|^2 = 4 V (0.005)^2 |dpsi|^2 <= 1e-4 V (saturates (A3)).
a = sum of c_k cos(q_k.P + f_k); amplitudes are normalised such that sup norms of a, a-V and of the first two
derivatives are <= 0.01 (by the triangle inequality, hence for all P).
Reports  min [L - P_i.v]/[(1-cos phi)+G]  (claimed >= 1/50)  and
         max [L - P_i.v]/[sin^2 phi+G] for cos phi >= 1/2 (claimed <= 2)."""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

class Ham:
    def __init__(s, n, G, nk, share, qscale, psi_on):
        s.n = n; s.G = G
        q = rng.normal(size=(nk, n)); q /= np.linalg.norm(q, axis=1)[:, None]
        s.q = q * (qscale * rng.uniform(0.05, 1, size=(nk, 1)))
        s.f = rng.uniform(0, 2 * np.pi, nk)
        c = rng.uniform(-1, 1, nk)
        qn = np.linalg.norm(s.q, axis=1)
        # V and its derivatives: |V| <= Vmax, |dV| <= 0.01 sqrt(Vmax), |d2V| <= 2*0.005^2 + 2 sqrt(Vmax)*0.005*|q|
        s.psi_on = psi_on
        k = rng.normal(size=n); s.k = k / np.linalg.norm(k)
        Vmax = (np.sqrt(G) + 0.005 * (2.1 if psi_on else 0))**2
        budget = 0.01 - max(Vmax, 0.01 * np.sqrt(Vmax) * psi_on, (5e-5 + 0.01 * np.sqrt(Vmax)) * psi_on)
        tot = max(np.sum(np.abs(c)), np.sum(np.abs(c) * qn), np.sum(np.abs(c) * qn**2))
        s.c = c / tot * budget * share
        s.Pi = np.zeros(n)
    def a(s, P): return s.c @ np.cos(s.q @ P + s.f)
    def da(s, P): return -(s.c * np.sin(s.q @ P + s.f)) @ s.q
    def d2a(s, P): return -(s.q.T * (s.c * np.cos(s.q @ P + s.f))) @ s.q
    # psi(P) = clipped linear -> use sin for smoothness, 1-Lipschitz
    def V(s, P):
        if not s.psi_on: return s.G
        return (np.sqrt(s.G) + 0.005 * np.sin(s.k @ (P - s.Pi)))**2
    def dV(s, P):
        if not s.psi_on: return np.zeros(s.n)
        x = s.k @ (P - s.Pi)
        return 2 * (np.sqrt(s.G) + 0.005 * np.sin(x)) * 0.005 * np.cos(x) * s.k
    def d2V(s, P):
        if not s.psi_on: return np.zeros((s.n, s.n))
        x = s.k @ (P - s.Pi)
        return (2 * (0.005 * np.cos(x))**2 - 2 * (np.sqrt(s.G) + 0.005 * np.sin(x)) * 0.005 * np.sin(x)) * np.outer(s.k, s.k)

def support(Hf, dHf, d2Hf, v, n):
    """argmax of P.v on {H<=1/2}: solve dH = mu v, H = 1/2 by Newton (v unit)"""
    P = v.copy(); mu = 1.0
    for _ in range(60):
        r = np.concatenate([dHf(P) - mu * v, [Hf(P) - 0.5]])
        J = np.zeros((n + 1, n + 1)); J[:n, :n] = d2Hf(P); J[:n, n] = -v; J[n, :n] = dHf(P)
        st = np.linalg.solve(J, -r)
        P = P + st[:n]; mu += st[n]
        if np.linalg.norm(st) < 1e-15: break
    assert mu > 0 and abs(Hf(P) - 0.5) < 1e-12 and np.linalg.norm(dHf(P) - mu * v) < 1e-11
    return P

mina = (9, None); maxb = (0, None); minslack = 9
ntest = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
for t in range(ntest):
    m = int(rng.choice([1, 2, 3, 10])); n = 2 * m + 3
    G = float(rng.choice([0, 1e-6, 1e-4, 1e-3, 0.006])) if rng.random() < .5 else 0.006 * rng.random()**2
    S = Ham(n, G, int(rng.integers(1, 6)), rng.uniform(0.3, 1), float(rng.choice([0.3, 1.0, 3.0])), bool(rng.random() < .7))
    vi = np.concatenate([2.0**-np.arange(m + 1), np.zeros(m + 2)])
    i = int(rng.integers(0, 2**(m - 1) + 1)); th = [i / 2**m]
    for j in range(m + 1): th.append(min(th[-1], 2.0**-j - th[-1]))
    vi[m + 1:] = th; nh = vi / np.linalg.norm(vi)
    h = lambda P: 0.5 * P @ P + S.a(P); dh = lambda P: P + S.da(P); d2h = lambda P: np.eye(n) + S.d2a(P)
    S.Pi = support(h, dh, d2h, nh, n)
    H = lambda P: h(P) - S.V(P); dH = lambda P: dh(P) - S.dV(P); d2H = lambda P: d2h(P) - S.d2V(P)
    for _ in range(4):
        w = rng.normal(size=n); w -= (w @ nh) * nh; w /= np.linalg.norm(w)
        if rng.random() < .3 and S.psi_on:            # adversarial direction: decrease V
            w2 = -S.k + (S.k @ nh) * nh
            if np.linalg.norm(w2) > 1e-6: w = w2 / np.linalg.norm(w2)
        phi = float(rng.choice([0, 1e-3, 1e-2, 0.1, np.pi, np.pi / 2, np.pi / 3])) if rng.random() < .5 else rng.uniform(0, np.pi)
        v = np.cos(phi) * nh + np.sin(phi) * w
        Pv = support(H, dH, d2H, v / np.linalg.norm(v), n)
        L = Pv @ v; ex = L - S.Pi @ v
        den = (1 - np.cos(phi)) + G
        if den > 1e-9:
            r = ex / den
            if r < mina[0]: mina = (r, (m, G, phi))
        if np.cos(phi) >= 0.5 - 1e-12:
            den = np.sin(phi)**2 + G
            if den > 1e-9:
                r = ex / den
                if r > maxb[0]: maxb = (r, (m, G, phi))
        minslack = min(minslack, ex)
print("tests:", 4 * ntest)
print("(a) min of (L - P_i.v)/((1-cos phi)+G) =", mina, " claimed >= 0.02")
print("(b) max of (L - P_i.v)/(sin^2 phi+G)   =", maxb, " claimed <= 2")
print("min excess:", minslack)

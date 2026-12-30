#!/usr/bin/env python3
"""NOT a proof.  One corner of the chain in V_1 (infinitely strong locks) for large m, coordinates (z,y_0..y_m) of (15.14).
Curve from g_i - L vhat_{i-1} to g_i + L vhat_i (both ends on the polygon), action  int |x'|^2/2 + w sum_j (1-cos a_j)(1-cos b_j),
|x'|^2 by the quadratic form (15.15).  Unknown: the deviation xi from the polygon (so nothing is lost by cancellation; the change of
direction is computed with rational numbers).  Damped Newton from xi = 0, block elimination, all pivots positive = strict minimum.
Output: r = max |y_j| at the passage through the section z = z(g_i); Step 1 of 15.10 needs r < 1/10 when 2^-m << w^(1/2)."""
import sys, random
import numpy as np
from fractions import Fraction as Fr

def theta(x, m):
    t = [x]
    for j in range(m + 1): t.append(min(t[-1], Fr(1, 2 ** j) - t[-1]))
    return t

def forms(m):
    """rows of a_j, b_j on (z,y_0,...,y_m) and the Gram matrix of (15.15)"""
    d = m + 2; A = [[Fr(0)] * d for _ in range(m + 1)]; B = [[Fr(0)] * d for _ in range(m + 1)]; G = [[Fr(0)] * d for _ in range(m + 1)]
    for j in range(m + 1):
        if j < m: A[j][j + 2] += 1; B[j][j + 2] += 1; G[j][j + 2] += 1
        A[j][j + 1] -= 1; B[j][j + 1] += 1; B[j][0] -= Fr(1, 2 ** j)
    return A, B, G

def corner(m, i, w, Lf, h0=0.4, verbose=True):
    A, B, G = forms(m); d = m + 2
    dot = lambda r, v: sum(x * y for x, y in zip(r, v) if x)
    v0 = [Fr(1)] + theta(Fr(i - 1, 2 ** m), m)[:m + 1]; v1 = [Fr(1)] + theta(Fr(i, 2 ** m), m)[:m + 1]
    def n2(v): return 10 * sum(dot(A[j], v) ** 2 + dot(B[j], v) ** 2 + dot(G[j], v) ** 2 + Fr(1, 4 ** j) * v[0] ** 2 for j in range(m + 1))
    q0, q1 = n2(v0), n2(v1)
    for v in (v0, v1):
        for j in range(m + 1): assert dot(A[j], v) == 0 or dot(B[j], v) == 0          # the edge lies on the network
    Af = np.array([[float(x) for x in r] for r in A]); Bf = np.array([[float(x) for x in r] for r in B]); Gf = np.array([[float(x) for x in r] for r in G])
    M = 10 * (Af.T @ Af + Bf.T @ Bf + Gf.T @ Gf); M[0, 0] += 10 * sum(4.0 ** -j for j in range(m + 1))
    l0, l1 = float(q0) ** .5, float(q1) ** .5
    # vhat_1 - vhat_0 without cancellation
    dvh = np.array([float(b - a) for a, b in zip(v0, v1)]) / l1 + np.array([float(a) for a in v0]) * (float(q0 - q1) / (l0 * l1 * (l0 + l1)))
    a0 = np.array([float(dot(r, v0)) for r in A]) / l0; b0 = np.array([float(dot(r, v0)) for r in B]) / l0
    a1 = np.array([float(dot(r, v1)) for r in A]) / l1; b1 = np.array([float(dot(r, v1)) for r in B]) / l1
    L = Lf * w ** -.5; N = int(np.ceil(L / .5 / h0)); h = L / .5 / N            # speed 1/2, N steps on each side
    t = np.arange(-N + 1, N) * h; s = .5 * t; nb = len(t); c = N - 1            # c = index of the corner node
    pa = np.where(s[:, None] < 0, s[:, None] * a0, s[:, None] * a1); pb = np.where(s[:, None] < 0, s[:, None] * b0, s[:, None] * b1)
    kick = .5 * (M @ dvh)
    def phases(xi): return pa + xi @ Af.T, pb + xi @ Bf.T
    def oc(x): return 2 * np.sin(x / 2) ** 2
    def act(xi):
        a, b = phases(xi); D = np.diff(np.vstack([np.zeros(d), xi, np.zeros(d)]), axis=0)
        return np.einsum('ni,ij,nj->', D, M, D) / (2 * h) - xi[c] @ kick + h * w * (oc(a) * oc(b)).sum()
    def grad(xi):
        a, b = phases(xi); Z = np.vstack([np.zeros(d), xi, np.zeros(d)])
        g = (2 * Z[1:-1] - Z[:-2] - Z[2:]) @ M / h + h * w * ((np.sin(a) * oc(b)) @ Af + (oc(a) * np.sin(b)) @ Bf)
        g[c] -= kick; return a, b, g
    xi = np.zeros((nb, d)); S = 0.0; a, b, g = grad(xi); Mi = np.linalg.inv(M); W = np.linalg.cholesky(M); Wi = np.linalg.inv(W)
    for it in range(200):
        Ha, Hb, Hc = np.cos(a) * oc(b), oc(a) * np.cos(b), np.sin(a) * np.sin(b)
        K = h * w * (np.einsum('nj,ja,jb->nab', Ha, Af, Af) + np.einsum('nj,ja,jb->nab', Hb, Bf, Bf)
                     + np.einsum('nj,ja,jb->nab', Hc, Af, Bf) + np.einsum('nj,ja,jb->nab', Hc, Bf, Af))
        K = np.einsum('ab,nbc,dc->nad', Wi, K, Wi)                             # metric normal form: kinetic part = identity
        gg = g @ Wi.T; r = np.empty_like(gg); inv = np.empty((nb, d, d)); pos = True; mp = 1e9; prev = None
        for n in range(nb):
            D = K[n] + 2 / h * np.eye(d); rhs = -gg[n]
            if n: D = D - prev / h ** 2; rhs = rhs + prev @ r[n - 1] / h
            ew, ev = np.linalg.eigh(D); mp = min(mp, ew[0] * h)
            if ew[0] <= 0: pos = False; ew = np.maximum(np.abs(ew), 1e-3 / h)
            prev = (ev / ew) @ ev.T; inv[n] = prev; r[n] = rhs
        dx = np.empty((nb, d)); dx[-1] = inv[-1] @ r[-1]
        for n in range(nb - 2, -1, -1): dx[n] = inv[n] @ (r[n] + dx[n + 1] / h)
        dec = -(gg * dx).sum(); dx = dx @ Wi                                    # back to (z,y)
        step = min(1., 1. / max(1e-300, np.abs(dx @ Af.T).max(), np.abs(dx @ Bf.T).max()))
        while True:
            X = xi + step * dx; Sn = act(X)
            if Sn <= S - 1e-4 * step * dec + 1e-15 or step < 1e-8: break
            step /= 2
        xi, S = X, Sn; a, b, g = grad(xi)
        if np.abs(g @ Mi).max() < 1e-13 * max(1, np.abs(xi).max()) and step == 1: break
    z0 = np.where(s < 0, s / l0, s / l1) + xi[:, 0]                              # z - z(g_i) along the curve
    k = np.where(np.diff(np.sign(z0)) != 0)[0]; assert len(k) == 1 and (np.diff(z0) > 0).all()
    k = k[0]; lam = -z0[k] / (z0[k + 1] - z0[k])
    V0 = np.array([float(x) for x in v0[1:]]) / l0; V1 = np.array([float(x) for x in v1[1:]]) / l1
    Y = np.where(s[:, None] < 0, s[:, None] * V0, s[:, None] * V1) + xi[:, 1:]
    y = (1 - lam) * Y[k] + lam * Y[k + 1]
    jump = float(np.sqrt(dvh @ M @ dvh))
    return dict(m=m, i=i, w=w, L=L, r=np.abs(y).max(), jr=int(np.abs(y).argmax()), S=S, pos=pos, mp=mp, it=it + 1, g=np.abs(g @ Mi).max(), jump=jump, steps=2 * N)

if __name__ == '__main__':
    random.seed(5); w = 1e-2
    print("w = 1e-2.  The length L of the arcs is increased until r and the gain no longer change (slow levels relax on the scale 1/(w^(1/2) r)).")
    print("r = max |y_j| at the passage through the section z = z(g_i);  prediction of the order of magnitude: r ~ (|dv|/w^(1/2))^(1/2) -> 0 for m -> infinity")
    for m, LL in ((6, (30, 100)), (8, (30, 100, 300)), (10, (30, 100, 300)), (12, (30, 100, 300, 600)), (14, (100, 300, 1000)), (16, (300, 1000)), (18, (300, 1000, 2000)), (20, (1000, 2000))):
        NN = 2 ** (m - 1)
        for i in (random.randrange(1, NN + 1), NN):
            for Lf in LL:
                R = corner(m, i, w, float(Lf), h0=1.0)
                print(f"m={m:2d} i/N={i/NN:.6f} |dv|={R['jump']:.2e} w/|dv|^2={w/R['jump']**2:.1e} L={R['L']:.0f} r={R['r']:.4f} (j={R['jr']}) r/(|dv|/w^.5)^.5={R['r']/(R['jump']*w**-.5)**.5:.3f} "
                      f"gain={-R['S']:.3e} gain/(|dv| r)={-R['S']/R['jump']/R['r']:.3f} min={R['pos']} it={R['it']} res={R['g']:.0e}", flush=True)

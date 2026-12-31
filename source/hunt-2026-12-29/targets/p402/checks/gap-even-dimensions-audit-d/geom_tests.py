#!/usr/bin/env python3
"""Independent numerical tests (floating point; evidence, not proof) of the geometric steps of Section 6 and of 5.4 to 5.7.
T1  6.1: truncated orbits and planes along them (errors <= C rho).
T2  4.1: inclusions / orthogonality of planes along an orbit do not depend on the time; (4.3).
T3  (6.2a): worst constant of d(r, B(-)g) <= 3 eps/sigma, random + local optimisation; discontinuity of B(-)g.
T4  Lemma 5.10: chords near one line.   T5 Lemma 5.9: p+1 chords determine the (p+1)-plane.
T6  Lemma 5.7(a)/1.1(d): two (p+1)-spheres with orthogonal directions meet near a 2-dimensional subspace.
"""
import numpy as np
rng = np.random.default_rng(7)

def orth(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)))
    return q * np.sign(np.diag(r))
def J(v): return v / (v @ v)
def R(v): return np.eye(len(v)) - 2 * np.outer(v, v) / (v @ v)
def proj(M):
    q, _ = np.linalg.qr(M); return q @ q.T
def dist(A, B): return np.linalg.norm(proj(A) - proj(B), 2)
def subs(j, d): return np.linalg.qr(rng.normal(size=(d, j)))[0]

class Moeb:                       # gamma(x) = p + lam O J(x-q)
    def __init__(s, p, q, lam, O): s.p, s.q, s.lam, s.O = p, q, lam, O
    def __call__(s, x): return s.p + s.lam * s.O @ J(x - s.q)
    def inv(s, y): return s.q + s.lam * s.O.T @ J(y - s.p)
    def o(s, y): return s.O @ R(y - s.q)     # orthogonal part of gamma'(y)

def family(d, m, lam):
    P = []
    while len(P) < 2 * m:
        c = rng.normal(size=d); c *= rng.uniform(.5, 1.5) / np.linalg.norm(c)
        if all(np.linalg.norm(c - q) > .6 for q in P): P.append(c)
    g = []
    for i in range(m):
        a = Moeb(P[2 * i], P[2 * i + 1], lam * rng.uniform(.7, 1.4), orth(d))
        g.append(a)
        b = Moeb(a.q, a.p, a.lam, a.O.T)   # inverse
        g.append(b)
    return g

def T12(p):
    d = 2 * p + 2
    lam = .05
    G = family(d, 3, lam)
    n, K, i1, i2 = 30, 5, 9, 20
    w = [int(rng.integers(6))]
    while len(w) < n:
        a = int(rng.integers(6))
        if a != w[-1] ^ 1: w.append(a)         # no g g^{-1}
    e = [None] + [G[a] for a in w]             # e[1..n]
    y = [None] * n; x = [None] * (n + 1)
    y0 = rng.normal(size=d) * .1 + G[(w[0] ^ 1)].p * 0 + np.ones(d) * .05
    y[0] = y0
    for i in range(1, n): y[i] = e[i].inv(y[i - 1])
    x[n - 1] = e[n].p
    for i in range(n - 2, -1, -1): x[i] = e[i + 1](x[i + 1])
    def Xs(i):
        z = e[i + K].p
        for j in range(i + K - 1, i, -1): z = e[j](z)
        return z
    def Ys(i):
        z = e[i - K + 1].q                     # q of the word e_{i-K+1..i}
        for j in range(i - K + 2, i + 1): z = e[j].inv(z)
        return z
    rho = lam ** K
    yh = {i1: Ys(i1)}; xh = {i2: Xs(i2)}
    for i in range(i1 + 1, i2 + 1): yh[i] = e[i].inv(yh[i - 1])
    for i in range(i2 - 1, i1 - 1, -1): xh[i] = e[i + 1](xh[i + 1])
    r1 = max(np.linalg.norm(yh[i] - y[i]) / (rho * lam ** (i - i1)) for i in range(i1, i1 + 5))
    r2 = max(np.linalg.norm(xh[i] - x[i]) / (rho * lam ** (i2 - i)) for i in range(i2 - 4, i2 + 1))
    # planes along the orbit and the truncated orbit with the same value at a time m
    worst = 0; inc = 0; t43 = 0
    for m in (i1, (i1 + i2) // 2, i2):
        for j in (p, p + 1):
            U = {m: subs(j, d)}; V = {m: U[m]}
            for i in range(m, i2): U[i + 1] = e[i + 1].o(y[i + 1]).T @ U[i]; V[i + 1] = e[i + 1].o(yh[i + 1]).T @ V[i]
            for i in range(m, i1, -1): U[i - 1] = e[i].o(y[i]) @ U[i]; V[i - 1] = e[i].o(yh[i]) @ V[i]
            worst = max(worst, max(dist(U[i], V[i]) for i in U) / rho)
            for i in range(i1, i2 - 3):
                Og = np.eye(d)
                # O_g for g = e_{i+1}...e_{i'} : product formula O_{g1 g2} = O_g1 R_{p_g2 - q_g1} O_g2
                pp, qq = e[i + 1].p, e[i + 1].q; Og = e[i + 1].O
                for l in range(i + 2, i + 4):
                    Og = Og @ R(e[l].p - qq) @ e[l].O
                    qq = e[l].inv(qq)
                Ux = R(x[i] - y[i]) @ U[i]
                t43 = max(t43, dist(Ux, Og @ U[i + 3]) / lam ** 3)
    A, B = {i1: subs(p, d)}, {i1: subs(p + 1, d)}
    for i in range(i1, i2):
        A[i + 1] = e[i + 1].o(y[i + 1]).T @ A[i]; B[i + 1] = e[i + 1].o(y[i + 1]).T @ B[i]
    nn = [np.linalg.norm(proj(B[i]) @ A[i], 2) for i in A]
    return r1, r2, worst, max(nn) - min(nn), t43

def ominus(B, g):
    """B(-)g : orthogonal complement in B of P_B f, f in g with |P_B f| maximal"""
    U, s, Vt = np.linalg.svd(B.T @ g)          # B, g orthonormal bases
    f = B @ U[:, 0]                            # direction of P_B f
    q = np.linalg.qr(np.column_stack([f, B]))[0][:, 1:B.shape[1]]
    return q

def T3(p, trials=4000):
    d = 2 * p + 2; best = 0
    for _ in range(trials):
        eps = 10 ** rng.uniform(-4, -1); sig = min(1, eps * 2 * 10 ** rng.uniform(0, 2))
        B = subs(p + 1, d)
        # g with ||P_B g|| about sigma: g = span(cos*b + sin*c, rest almost anywhere)
        rr = B @ subs(p, p + 1)                             # exact r inside B
        ell = np.linalg.svd(rr.T @ B)[2][-1]; ell = B @ ell  # unit vector of B orthogonal to rr
        Bp = np.linalg.svd(B.T)[2][p + 1:].T                 # B^perp
        c = Bp @ (lambda z: z / np.linalg.norm(z))(rng.normal(size=p + 1))
        f = sig * ell + np.sqrt(max(0, 1 - sig ** 2)) * c
        rest = np.linalg.qr(np.column_stack([c, Bp]))[0][:, 1:p]
        g = np.linalg.qr(np.column_stack([f, rest]))[0] if p > 1 else f[:, None]
        # perturb r and g so that the hypotheses hold with eps
        r = np.linalg.qr(rr + eps * .7 * rng.normal(size=rr.shape) / np.sqrt(d))[0]
        e1 = np.linalg.norm(r - B @ (B.T @ r), 2); e2 = np.linalg.norm(g.T @ r, 2)
        s = np.linalg.norm(B.T @ g, 2); ee = max(e1, e2)
        if ee > s / 2: continue
        q = dist(r, ominus(B, g)) * s / ee
        best = max(best, q)
    return best

def T3b(p):
    """discontinuity of (B,g) -> B(-)g for p>=2: change g by 1e-5"""
    d = 2 * p + 2; B = np.eye(d)[:, :p + 1]
    g = np.eye(d)[:, 1:p + 1]
    a = ominus(B, np.linalg.qr(g + 1e-5 * rng.normal(size=g.shape))[0]); b = ominus(B, np.linalg.qr(g + 1e-5 * rng.normal(size=g.shape))[0])
    return dist(a, b)

def T4(p, trials=2000):
    d = 2 * p + 2; w = 0
    for _ in range(trials):
        U = subs(p + 1, d); Up = np.linalg.svd(U.T)[2][p + 1:].T
        eta = 1e-5; tau = .3
        G = np.linalg.qr(U @ subs(p, p + 1) + tau * Up @ rng.normal(size=(p + 1, p)) / np.sqrt(p + 1))[0]
        if np.linalg.norm(Up.T @ G, 2) > .85: continue
        PG = U @ (U.T @ G); line = np.linalg.svd(np.linalg.qr(PG)[0].T @ U)[2][-1]; line = U @ line
        # b with |P_{U^perp} b| <= eta and |<b,g>| <= eta: take the exact solution set and perturb
        b = line * rng.uniform(.1, 1)
        C = np.vstack([Up.T, G.T]);                       # constraints C b = small
        rhs = rng.normal(size=C.shape[0]); rhs *= eta / np.linalg.norm(rhs)
        b = b + np.linalg.pinv(C) @ (rhs - C @ b)
        w = max(w, np.linalg.norm(b - line * (line @ b)) / eta)
    return w

def T5(p, trials=2000):
    d = 2 * p + 2; w = 0
    for _ in range(trials):
        V = subs(p + 1, d); s = [10 ** rng.uniform(-1, 0) for _ in range(p)] + [10 ** rng.uniform(-3, -1)]
        T = np.triu(rng.normal(size=(p + 1, p + 1)), 1) * .5 + np.diag(s)
        a = V @ T; eta = 1e-9
        a1 = a + eta * rng.normal(size=a.shape)
        w = max(w, dist(V, a1) * np.prod(s) / eta)
    return w

def vv(x): return np.concatenate([x, [x @ x, 1.]])
def sphere(y, x, U):
    d = len(y); D = np.vstack([U, 2 * y @ U, np.zeros(U.shape[1])])
    return np.linalg.qr(np.column_stack([vv(y), D, vv(x)]))[0]

def T6(p, trials=500):
    d = 2 * p + 2; w = 0; dims = set()
    for _ in range(trials):
        y, x = rng.normal(size=d) * .3, rng.normal(size=d) * .3 + np.eye(d)[0]
        O = orth(d); A = sphere(y, x, O[:, :p + 1]); B = sphere(y, x, O[:, p + 1:])
        S = np.linalg.svd(A.T @ B)[1]; dims.add(int((S > 1 - 1e-9).sum()))
        # angle: third largest cosine must be bounded away from 1
        w = max(w, S[2])
    return dims, w

for p in (1, 2, 3):
    t = np.array([T12(p) for _ in range(40)])
    print(f'p={p}: T1 |yh-y|/(rho r^(i-i1)) <= {t[:,0].max():.3g}, |xh-x| ratio <= {t[:,1].max():.3g}, planes/rho <= {t[:,2].max():.3g};'
          f' T2 variation of ||P_B P_A|| along the orbit {t[:,3].max():.1e}, (4.3) ratio <= {t[:,4].max():.3g}')
    print(f'     T3 max d(r,B(-)g) sigma/eps = {T3(p):.3f} (claimed <= 3); jump of B(-)g under a 1e-5 change of g: {T3b(p):.2f}')
    print(f'     T4 dist(b,line)/eta <= {T4(p):.3g};  T5 ratio <= {T5(p):.3g};  T6 dim(A cap B) = {T6(p)[0]}, next cosine <= {T6(p)[1]:.4f}')

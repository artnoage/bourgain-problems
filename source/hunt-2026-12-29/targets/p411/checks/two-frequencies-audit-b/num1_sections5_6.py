"""Sanity checks for Sections 5 and 6 (floating point; not a proof)."""
import numpy as np, itertools
rng = np.random.default_rng(411)

def box(M):
    return [(a, b) for a in range(-M, M + 1) for b in range(-M, M + 1)]

def T_matrix(M, V, E):
    """restriction of Delta+V-E to functions on Q_M(0), values on Q_{M+1}(0)"""
    cols = box(M); rows = box(M + 1); ri = {p: k for k, p in enumerate(rows)}
    T = np.zeros((len(rows), len(cols)))
    for j, (a, b) in enumerate(cols):
        T[ri[(a, b)], j] = V[(a, b)] - E
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            T[ri[(a + d[0], b + d[1])], j] += 1
    e = np.zeros(len(rows)); e[ri[(0, 0)]] = 1
    return T, e

def J_direct(T, e, k2):
    A = np.vstack([T, np.sqrt(k2) * np.eye(T.shape[1])]); r = np.concatenate([e, np.zeros(T.shape[1])])
    g, *_ = np.linalg.lstsq(A, r, rcond=None)
    return np.sum((T @ g - e) ** 2) + k2 * np.sum(g ** 2), g

def J_schur(T, e, k2):
    G = T.T @ T + k2 * np.eye(T.shape[1]); w = T.T @ e
    top = np.block([[np.ones((1, 1)), w[None, :]], [w[:, None], G]])
    s1, l1 = np.linalg.slogdet(top); s2, l2 = np.linalg.slogdet(G)
    return s1 * s2 * np.exp(l1 - l2)

# (5.4)
worst = 0
for trial in range(200):
    M = int(rng.integers(1, 5)); lam = rng.uniform(.5, 6)
    V = {p: lam * 2 * np.cos(2 * np.pi * rng.random()) for p in box(M + 1)}
    E = rng.uniform(-3, 3); g3 = rng.uniform(.05, .5)
    k2 = np.exp(-2 * g3 * M - 2 * M ** .95)
    T, e = T_matrix(M, V, E)
    a, _ = J_direct(T, e, k2); b = J_schur(T, e, k2)
    worst = max(worst, abs(a - b) / max(a, 1e-12))
print("(5.4) Schur formula, 200 random cases, max relative difference:", worst)

# (5.2): choose V so that the site is good, solve for a solution psi with random outer data
bad = 0; cnt = 0; ratio = 0
for trial in range(400):
    M = int(rng.integers(2, 7)); lam = rng.uniform(2, 8)
    V = {p: lam * 2 * np.cos(2 * np.pi * rng.random()) for p in box(M + 1)}
    E = rng.uniform(-3, 3); gM = .15
    k2 = np.exp(-2 * gM * M - 2 * M ** .95)
    T, e = T_matrix(M, V, E); J, g = J_direct(T, e, k2)
    if not (np.linalg.norm(T @ g - e) <= 2 * np.exp(-gM * M) and np.linalg.norm(g) <= 2 * np.exp(M ** .95)):
        continue
    # solutions of (H-E)psi = 0 on Q_M: null space of T^T (acts on values on Q_{M+1})
    U, S, Vt = np.linalg.svd(T.T); N = Vt[T.shape[1]:]
    for _ in range(5):
        psi = rng.normal(size=N.shape[0]) @ N
        lhs = abs(psi @ e); rhs = 2 * (2 * M + 3) * np.exp(-gM * M) * np.abs(psi).max()
        cnt += 1; bad += lhs > rhs * (1 + 1e-9); ratio = max(ratio, lhs / rhs)
print("(5.2): tested", cnt, "violations", bad, "largest lhs/rhs", round(ratio, 4))

# Lemma 6.1: polynomials with zeros placed adversarially, |f| <= e^Xi on D(0,1), |f(z1)| >= e^-Xi
s = np.linspace(-1 / 8, 1 / 8, 200001); viol = 0; tot = 0; mx = 0
circ = np.exp(2j * np.pi * np.arange(2000) / 2000)
for trial in range(300):
    m = int(rng.integers(1, 30))
    kind = trial % 3
    if kind == 0: z = rng.uniform(-1 / 8, 1 / 8, m) + 0j
    elif kind == 1: z = np.full(m, rng.uniform(-1 / 8, 1 / 8)) + 0j
    else: z = np.sqrt(rng.random(m)) * np.exp(2j * np.pi * rng.random(m))
    lf = np.sum(np.log(np.abs(s[:, None] - z[None, :]) + 1e-300), axis=1)
    lmax = np.max(np.sum(np.log(np.abs(circ[:, None] - z[None, :])), axis=1))
    # f = e^a prod(s-z): choose a so that max log|f| on the disc = Xi and max on [-1/8,1/8] = -Xi if possible
    top = lf.max(); Xi = max(1., (lmax - top) / 2); a = Xi - lmax
    for K in (1, 1.5, 2, 3):
        meas = np.mean(lf + a < -30 * K * Xi) * .25
        tot += 1; viol += meas > 2 * np.exp(-K); mx = max(mx, meas / (2 * np.exp(-K)))
print("Lemma 6.1:", tot, "cases, violations", viol, "largest measure/(2e^-K)", mx)

# Lemma 6.2, block inverse with ||A11^{-1}|| <= 2/eta^2, ||A01|| <= eta^2/4 : ||A^{-1}|| <= 4||S^{-1}||+4/eta^2
mx = 0
for trial in range(2000):
    d = int(rng.integers(1, 5)); n = int(rng.integers(1, 12)); eta2 = 10 ** rng.uniform(-6, 0)
    Q, _ = np.linalg.qr(rng.normal(size=(n, n))); D = eta2 / 2 * (1 + rng.exponential(5, n) * (rng.random(n) < .7))
    A11 = Q @ np.diag(D) @ Q.T; A01 = rng.normal(size=(d, n)); A01 *= eta2 / 4 / np.linalg.norm(A01, 2)
    S = rng.normal(size=(d, d)); S = (S + S.T) * 10 ** rng.uniform(-8, 0)
    A00 = S + A01 @ np.linalg.solve(A11, A01.T)
    A = np.block([[A00, A01], [A01.T, A11]])
    mx = max(mx, np.linalg.norm(np.linalg.inv(A), 2) / (4 * np.linalg.norm(np.linalg.inv(S), 2) + 4 / eta2))
print("block inverse: max ratio to the bound of the text:", round(mx, 4))

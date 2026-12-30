# Independent test of Section 1 ((1.1), (1.2)) and of Lemma 2.1 (all intermediate identities + adversarial search).
import numpy as np
rng = np.random.default_rng(12345)

def cyl(L, W):
    n = L * W
    A = np.zeros((n, n))
    for a in range(L):
        for b in range(W):
            i = a * W + b
            j = a * W + (b + 1) % W
            A[i, j] = A[j, i] = 1
            if a + 1 < L:
                k = (a + 1) * W + b
                A[i, k] = A[k, i] = 1
    return A

L, W = 5, 4
n = L * W
A = cyl(L, W)
E = -0.37
e = dict(im=0, res=0, uni=0, zeta=0, Bg=0, schur=0, Qcl=0, Qop=0, m22=0, M2Q=0)
viol = -np.inf
tight = 0

def closed_Q(S, f):
    return 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2)

for tr in range(3000):
    V = rng.uniform(-3, 3, n) * rng.choice([1, 1, 5])
    k = rng.integers(2, 7)
    ports = rng.choice(n, k, replace=False)
    sig = 10 ** rng.uniform(-4, 1.5, k)
    x, sx = ports[0], sig[0]
    f = rng.uniform(0, 1, k) * (1 if tr % 2 else 10)
    d = V.astype(complex) - E
    d[ports] -= 1j * sig
    Lo = A + np.diag(d)
    G = np.linalg.inv(Lo)
    Gam = np.zeros(n); Gam[ports] = sig
    ImG = (G - G.conj().T) / 2j
    e['im'] = max(e['im'], np.abs(ImG - G.conj().T @ np.diag(Gam) @ G).max() / np.abs(G).max(), np.abs(ImG - G @ np.diag(Gam) @ G.conj().T).max() / np.abs(G).max())
    S = np.eye(k) + 2j * np.sqrt(np.outer(sig, sig)) * G[np.ix_(ports, ports)]
    e['uni'] = max(e['uni'], np.abs(S.conj().T @ S - np.eye(k)).max())
    Q = closed_Q(S, f)
    M = np.array([np.sum(np.abs(S[:, a]) ** 2 * (f - f[a]) ** 2) for a in range(k)])
    e['M2Q'] = max(e['M2Q'], abs(M.sum() - 2 * Q) / Q)
    # (2.2)
    t = np.sqrt(sx) * G[ports, x]
    m22 = np.sum(4 * sig[1:] * (f[1:] - f[0]) ** 2 * np.abs(t[1:]) ** 2)
    e['m22'] = max(e['m22'], abs(m22 - M[0]) / M[0])
    keep = np.array([i for i in range(n) if i != x])
    Lx = Lo[np.ix_(keep, keep)]
    Gx = np.linalg.inv(Lx)
    p = A[keep, x]
    zeta = E + p @ Gx @ p
    xi = V[x] - 1j * sx
    q = xi - zeta
    e['zeta'] = max(e['zeta'], abs(q * G[x, x] - 1))
    pos = {i: j for j, i in enumerate(keep)}
    ip = np.array([pos[i] for i in ports[1:]])
    s1 = sig[1:]
    B = np.eye(k - 1) + 2j * np.sqrt(np.outer(s1, s1)) * Gx[np.ix_(ip, ip)]
    g = np.sqrt(s1) * (Gx @ p)[ip]
    e['Bg'] = max(e['Bg'], np.abs(B @ g.conj() - g).max() / np.abs(g).max(), abs(zeta.imag / np.sum(np.abs(g) ** 2) - 1))
    e['schur'] = max(e['schur'], np.abs(S[1:, 1:] - B - 2j * np.outer(g, g) / q).max(), np.abs(S[1:, 0] + 2j * np.sqrt(sx) * g / q).max())
    g2 = np.sum(np.abs(g) ** 2)
    fst = np.sum(np.abs(g) ** 2 * f[1:]) / g2
    F = f[1:] - fst
    eta = np.sum(np.abs(g) ** 2 * F ** 2)
    kap = np.sum(B.conj() * np.outer(g * F, g * F))
    Qinf = closed_Q(B, f[1:])
    Qop = Qinf + 4 * (kap / q).imag - 4 * sx * eta / abs(q) ** 2 + M[0]
    e['Qop'] = max(e['Qop'], abs(Qop - Q) / Q)
    # closed systems with real potential v : direct computation versus the formula, and the inequality for point masses and mixtures
    vs = np.concatenate([zeta.real + zeta.imag * np.tan(rng.uniform(-1.5, 1.5, 3)), [V[x]]])
    Qp = []
    for v in vs:
        d2 = d.copy(); d2[x] = v - E
        G2 = np.linalg.inv(A + np.diag(d2))
        S2 = np.eye(k - 1) + 2j * np.sqrt(np.outer(s1, s1)) * G2[np.ix_(ports[1:], ports[1:])]
        Qd = closed_Q(S2, f[1:]); Qp.append(Qd)
        e['Qcl'] = max(e['Qcl'], abs(Qd - (Qinf + 4 * (kap / (v - zeta)).imag)) / max(Q, Qd))
        z = v - 0.7j   # (1.2) resolvent identity
        d3 = d.copy(); d3[x] = z - E
        G3 = np.linalg.inv(A + np.diag(d3))
        e['res'] = max(e['res'], np.abs(G2 - G3 + (v - z) * np.outer(G3[:, x], G2[x])).max() / np.abs(G2).max(), abs(G2[x, x] * (v - zeta) - 1))
    Qp = np.array(Qp)
    for wt in list(np.eye(len(vs))) + [rng.dirichlet(np.ones(len(vs)))]:
        mu = q ** 2 / sx * (np.sum(wt / (vs - zeta)) - 1 / q)
        lhs = wt @ Qp
        rhs = Q + abs(mu) * M[0]
        viol = max(viol, (lhs - rhs) / rhs)
        tight = max(tight, lhs / rhs)
print("max relative errors of the identities:")
for k_, v_ in e.items():
    print("   %-6s %.1e" % (k_, v_))
print("Lemma 2.1: max (lhs-rhs)/rhs = %.2e (must be <= rounding), max lhs/rhs = %.6f" % (viol, tight))

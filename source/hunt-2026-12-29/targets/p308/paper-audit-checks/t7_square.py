"""The regime 'both outer neighbours resonant' (Step 1 last case and Step 3 of the paper; Steps B and C of the second proof).
It needs environments in which all other neighbours of y1,y2 are (nearly) switched off by huge potentials, so that theta_i = t_i - E + small.
True lattice systems: patch 8x8 of a strip, U in the middle, unit ports at random other sites."""
import numpy as np
rng = np.random.default_rng(7)
viol = {}


def rec(name, lhs, rhs):
    d = (lhs - rhs) / (1 + abs(lhs) + abs(rhs))
    r = lhs / rhs if rhs > 1e-12 else 0
    a = viol.get(name, [-9, 0, 0])
    viol[name] = [max(a[0], d), max(a[1], r), a[2] + 1]


n1 = n2 = 8
idx = {(a, b): a * n2 + b for a in range(n1) for b in range(n2)}
A = np.zeros((64, 64))
for (a, b), k_ in idx.items():
    for q in ((a + 1, b), (a, (b + 1) % n2)):
        if q in idx:
            A[k_, idx[q]] = A[idx[q], k_] = 1
x, xp, xpp, x3 = idx[(3, 3)], idx[(4, 3)], idx[(3, 4)], idx[(4, 4)]
y1, y2 = idx[(2, 3)], idx[(3, 2)]
nb = [k for k in range(64) if (A[y1, k] or A[y2, k]) and k != x]


def env(size):
    v = rng.normal(size=64) * 10 ** rng.uniform(-2, 1.5, size=64)
    v[nb] = size * (1 + rng.random(len(nb))) * rng.choice([-1, 1], len(nb))
    v[[x, xp, xpp, x3, y1, y2]] = 0
    E = rng.uniform(-0.8, 0.8)
    others = [k for k in range(64) if k not in (x, xp, xpp, x3, y1, y2)]
    P = list(rng.choice(others, rng.integers(1, 9), replace=False))
    sites = [x, xp, xpp, x3, y1, y2] + P
    port = [x, xp, xpp, x3] + P
    Up = np.zeros((64, len(port)))
    Up[port, range(len(port))] = 1
    D0 = A + np.diag(v) - E * np.eye(64) - 1j * Up @ Up.T        # t = 0, no ports at y1,y2
    F = [k for k in range(64) if k not in (x, y1, y2)]
    GF = np.linalg.inv(D0[np.ix_(F, F)])
    h = A[np.ix_(F, [x, y1, y2])]
    nu0 = E + 1j + h[:, 0] @ GF @ h[:, 0]
    k = 1 - h[:, 0] @ GF @ h[:, 1:]
    Xi = -E * np.eye(2) - h[:, 1:].T @ GF @ h[:, 1:]
    # 62 sites without y1,y2: a_u, b_u, c for a port j outside U
    L2 = [q for q in range(64) if q not in (y1, y2)]
    G2 = np.linalg.inv(D0[np.ix_(L2, L2)])
    j = L2.index(P[rng.integers(len(P))])
    Ui = [L2.index(q) for q in (x, xp, xpp, x3)]
    H = A[np.ix_(L2, [y1, y2])]
    a = G2[Ui, j]
    b = -G2[Ui] @ H
    c = -H.T @ G2[:, j]
    return E, nu0, k, Xi, a, b, c


ratioC, ratio3 = [], []
hits1 = hitsB = 0
for trial in range(700):
    size = 10 ** rng.uniform(1.5, 5)
    E, nu0, k, Xi, a, b, c = env(size)
    Bst = Xi + np.outer(k, k) / nu0
    V0 = -1 / nu0
    # quasi random points near the resonance (t_i close to -Re Xi_ii) and in the whole square
    m = 4000
    w = 10 ** rng.uniform(-6, 0, size=(m, 2)) * rng.choice([-1, 1], (m, 2))
    T = np.clip(-np.diag(Xi).real + w, -1, 1)
    t1, t2 = T.T
    B11, B22, B12 = t1 + Bst[0, 0], t2 + Bst[1, 1], Bst[0, 1]
    det = B11 * B22 - B12 ** 2
    th1, th2, kap = t1 + Xi[0, 0], t2 + Xi[1, 1], Xi[0, 1]
    det0 = th1 * th2 - kap ** 2
    Z = nu0 - 1j + (k[0] ** 2 * th2 + k[1] ** 2 * th1 - 2 * k[0] * k[1] * kap) / det0
    V = -1 / (Z + 1j)
    G11, G22, G12 = B22 / det, B11 / det, -B12 / det
    r1, r2 = (B22 * c[0] - B12 * c[1]) / det, (B11 * c[1] - B12 * c[0]) / det
    V1, V2 = V0 + b[0, 1] ** 2 / B22, V0 + b[0, 0] ** 2 / B11
    # Step 1 of the paper
    for vr in (11.0, 20.0):
        lam = 100 * vr ** 2
        in1 = (abs(th1) >= 1 / vr) & (abs(kap) <= 2 * abs(th1))
        in2 = (abs(th2) >= 1 / vr) & (abs(kap) <= 2 * abs(th2))
        s = (abs(Z) > lam) & ~in1 & ~in2
        if s.any():
            hits1 += s.sum()
            rec(f'paper Step 1 (rho={vr:.0f}): max|theta_i| < 1/rho', max(abs(th1[s]).max(), abs(th2[s]).max()), 1 / vr)
            # Step 3, (6.15)
            rec(f'paper Step 3 (rho={vr:.0f}): |kappa| < 4/rho', abs(kap), 4 / vr)
            Kp = Bst - np.ones((2, 2)) / nu0 - np.diag(np.diag(Xi).real)
            rec(f'paper (6.15) (rho={vr:.0f}): ||K\'|| <= 6 rho^(-1/2)', np.linalg.norm(Kp, 2), 6 * vr ** -.5)
            # the two bounds (6.16): integrals by quasi Monte Carlo over the square q and over [-1,1]^2
            g = (np.arange(200) + .5) / 200 * 2 - 1
            fine1 = -Xi[0, 0].real + g / vr
            fine2 = -Xi[1, 1].real + g / vr

            def n_of(T1, T2):
                X1, X2 = np.meshgrid(T1, T2, indexing='ij')
                b11, b22 = X1 + Bst[0, 0], X2 + Bst[1, 1]
                dd = b11 * b22 - B12 ** 2
                q1, q2 = (b22 * c[0] - B12 * c[1]) / dd, (b11 * c[1] - B12 * c[0]) / dd
                return sum(abs(a[u] + b[u, 0] * q1 + b[u, 1] * q2) ** 2 for u in range(4))
            inside = np.outer((abs(fine1) <= 1) & (abs(fine1 + Xi[0, 0]) < 1 / vr), (abs(fine2) <= 1) & (abs(fine2 + Xi[1, 1]) < 1 / vr))
            nq = (n_of(fine1, fine2) * inside).mean() * (2 / vr) ** 2
            nn = n_of(g, g).mean() * 4
            sz = np.sum(abs(a) ** 2) + np.sum(abs(c) ** 2)
            rec(f'paper (6.16) upper (rho={vr:.0f}): int_q n/((|a|^2+|e|^2)/rho)', nq / (sz / vr), 1e9)
            rec(f'paper (6.16) lower (rho={vr:.0f}): (|a|^2+|e|^2)/int n', sz / nn, 1e9)
            ratio3.append(nq / nn * vr)
    # Steps B, C of the second proof
    for e in (1e-3, 1e-4):
        eb = e ** .5
        ex = (abs(V) < e) & ~((abs(V1) >= eb) & (abs(G11) >= .2)) & ~((abs(V2) >= eb) & (abs(G22) >= .2))
        if ex.any() and 11 * e <= eb:
            hitsB += ex.sum()
            rec(f'Step B (eps_b={eb:.3f}): |V^(1)|,|V^(2)| < eps_b', max(abs(V1[ex]).max(), abs(V2[ex]).max()), eb)
            rec(f'Step C (eps_b={eb:.3f}): |B12| <= 3', abs(B12), 3)
            rec(f'Step C (eps_b={eb:.3f}): |B_ii(t0)| <= 2', max(abs(B11[ex]).max(), abs(B22[ex]).max()), 2)
            rec(f'Step C (eps_b={eb:.3f}): |det B(t0)| <= 20 eps_b', abs(det[ex]).max(), 20 * eb)
            tt = np.linspace(-1, 1, 40001)
            S2 = abs(V0 + b[0, 1] ** 2 / (tt + Bst[1, 1])) < eb
            S1 = abs(V0 + b[0, 0] ** 2 / (tt + Bst[0, 0])) < eb
            for Si in (S1, S2):
                rec(f'Step B (eps_b={eb:.3f}): |S_i| <= 4 eps_b', Si.mean() * 2, 4 * eb)
                sw = np.flatnonzero(Si)
                rec(f'Step B (eps_b={eb:.3f}): S_i is an interval', 0 if len(sw) == 0 or sw[-1] - sw[0] + 1 == len(sw) else 1, 1e-9)
            g = (np.arange(200) + .5) / 200
            i1, i2 = tt[S1], tt[S2]
            if len(i1) > 3 and len(i2) > 3:
                T1, T2 = i1[0] + g * (i1[-1] - i1[0]), i2[0] + g * (i2[-1] - i2[0])

                def n_of(T1, T2):
                    X1, X2 = np.meshgrid(T1, T2, indexing='ij')
                    b11, b22 = X1 + Bst[0, 0], X2 + Bst[1, 1]
                    dd = b11 * b22 - B12 ** 2
                    q1, q2 = (b22 * c[0] - B12 * c[1]) / dd, (b11 * c[1] - B12 * c[0]) / dd
                    return sum(abs(a[u] + b[u, 0] * q1 + b[u, 1] * q2) ** 2 for u in range(4))
                nq = n_of(T1, T2).mean() * (i1[-1] - i1[0]) * (i2[-1] - i2[0])
                nn = n_of(2 * g - 1, 2 * g - 1).mean() * 4
                ratioC.append(nq / nn / eb)
print('sampled points in the square regime: paper Step 1/3:', hits1, '  second proof Step B/C:', hitsB)
print(f'{"quantity":75s} {"max (lhs-rhs)/scale":>20s} {"max lhs/rhs":>12s} {"cases":>7s}')
for k_, v_ in viol.items():
    if v_[1] < 1e-5 and v_[1] > 0:
        print(f'{k_:75s} {"max value":>20s} {v_[1]*1e9:12.3f} {v_[2]:7d}')
    else:
        print(f'{k_:75s} {v_[0]:20.2e} {v_[1]:12.4f} {v_[2]:7d}')
print('paper Step 3: max of rho * int_q n / int n =', max(ratio3, default=None), ' (claimed bounded)')
print('second proof Step C: max of int_{S1xS2} n / (eps_b int n) =', max(ratioC, default=None), ' (claimed bounded)')

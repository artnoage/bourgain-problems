"""All intermediate inequalities of the two proofs of the two-variable lemma, on random and on near-extremal environments
(near-extremal = matrices S saved by the adversarial search) and on true lattice systems."""
import glob
import numpy as np
from t3_twovar import make_S, complete, xi_vec
rng = np.random.default_rng(42)

viol = {}


def rec(name, lhs, rhs, tol=1e-7):
    """records max of lhs - rhs (should be <= 0) relative to scale, and max lhs/rhs"""
    d = (lhs - rhs) / (1 + abs(lhs) + abs(rhs))
    r = lhs / rhs if rhs > 1e-9 else 0
    a = viol.get(name, [-9, 0, 0])
    viol[name] = [max(a[0], d), max(a[1], r), a[2] + 1]


def lattice_env():
    """a true lattice system: patch of the strip around U with random potentials (also huge ones) and random unit ports."""
    n1, n2 = 8, 8
    idx = {(a, b): a * n2 + b for a in range(n1) for b in range(n2)}
    A = np.zeros((64, 64))
    for (a, b), k in idx.items():
        for q in ((a + 1, b), (a, (b + 1) % n2)):
            if q in idx:
                A[k, idx[q]] = A[idx[q], k] = 1
    x, xp, xpp, x3 = idx[(3, 3)], idx[(4, 3)], idx[(3, 4)], idx[(4, 4)]
    y1, y2 = idx[(2, 3)], idx[(3, 2)]
    v = rng.normal(size=64) * 10 ** rng.uniform(-3, 2.5, size=64)
    v[[x, xp, xpp, x3]] = 0
    E = rng.uniform(-1, 1)
    others = [k for k in range(64) if k not in (x, xp, xpp, x3, y1, y2)]
    P = list(rng.choice(others, rng.integers(1, 9), replace=False))
    sites = [x, xp, xpp, x3, y1, y2] + P
    v[[y1, y2]] = 0
    Up = np.zeros((64, len(sites)))
    Up[sites, range(len(sites))] = 1
    G = np.linalg.inv(A + np.diag(v) - E * np.eye(64) - 1j * Up @ Up.T)
    return np.eye(len(sites)) + 2j * G[np.ix_(sites, sites)], E


def check(S, E, pts):
    M = len(S)
    G0 = (S - np.eye(M)) / 2j                      # resolvent on the ports, unit ports at y1,y2 present, t = 0
    U, Y, j = [0, 1, 2, 3], [4, 5], 6
    # reduced matrix on {x,y1,y2} without the ports at y1,y2, t=0
    R = np.linalg.inv(G0[np.ix_([0, 4, 5], [0, 4, 5])]) + np.diag([0, 1j, 1j])
    nu0, k, Xi = -R[0, 0], R[0, 1:], R[1:, 1:]
    rec('F1a: 1 <= Im nu0', 1, nu0.imag)
    rec('F1b: |nu0| <= 4', abs(nu0), 4)
    GYi = np.linalg.inv(G0[np.ix_(Y, Y)])
    Bst = GYi + 1j * np.eye(2)
    b = (G0[np.ix_(U, Y)] @ GYi)
    a = G0[U, j] - b @ G0[Y, j]
    c = GYi @ G0[Y, j]
    rec('F4: B = B0 + kk^T/nu0 (error)', np.abs(Bst - Xi - np.outer(k, k) / nu0).max(), 1e-7 * (1 + np.abs(Bst).max()))
    rec('F4: b_x = k/nu0 (error)', np.abs(b[0] - k / nu0).max(), 1e-7 * (1 + np.abs(k).max()))
    for _ in range(3):
        w = rng.normal(size=2) + 1j * rng.normal(size=2)
        rec('F2', abs(np.sum(w * (k - 1))) ** 2, -2 * np.imag(np.vdot(w, Xi @ w)))
        rec('(6.11)', np.sum(np.abs(b @ w) ** 2), -np.imag(np.vdot(w, Bst @ w)))
    V0 = -1 / nu0
    rec('2nd: |V0| >= 1/4', 0.25, abs(V0))
    sig = -np.diag(Xi).imag
    kap = Xi[0, 1]
    for t in pts:
        B0 = np.diag(t) + Xi
        B = np.diag(t) + Bst
        GY = np.linalg.inv(B)
        rY = GY @ c
        r = a + b @ rY
        n = np.sum(np.abs(r) ** 2)
        V = V0 + b[0] @ GY @ b[0]
        Z = -1 / V - 1j
        rec('F3 (error)', abs(Z + 1j - nu0 - k @ np.linalg.inv(B0) @ k), 1e-6 * (1 + abs(Z)) * (1 + np.linalg.cond(B0)))
        rhoY = GY @ b[0]                            # G(y_i, x)
        # the five inequalities of the second proof
        for i in (0, 1):
            rec('2nd (1)', abs(GY[0, i] + GY[1, i]), 2 * np.sqrt(max(GY[i, i].imag, 0)))
            rec('2nd (3)', abs(rhoY[i]) ** 2, GY[i, i].imag)
        rec('2nd (2)', abs(rhoY.sum() - 1), 2 * np.sqrt(max(V.imag, 0)))
        rec('2nd (4)', abs(rY.sum()) ** 2, 4 * n)
        for i in (0, 1):                            # delete y_i, keep the other one
            o = 1 - i
            g = 1 / B[o, o]
            rec('2nd (5a): |G^(i)(y_o,y_o)| <= 4', abs(g), 4)
            Vi = V0 + b[0, o] ** 2 * g
            rec('2nd (5b)', abs(b[0, o] * g - 1), 2 * np.sqrt(max(Vi.imag, 0)))
            rec('2nd (5c): |V^(i)| <= 1', abs(Vi), 1)
            rec('2nd: V - V^(i) = rho^2/G (error)', abs(V - Vi - rhoY[i] ** 2 / GY[i, i]), 1e-6 * (1 + np.linalg.cond(B)))
        # Step 2 of the paper
        for i in (0, 1):
            o = 1 - i
            th = np.diag(B0)
            for vr in (11.0, 30.0):
                if abs(th[o]) >= 1 / vr and abs(kap) <= 2 * abs(th[o]):
                    kh = k[i] - k[o] * kap / th[o]
                    nu1 = nu0 + k[o] ** 2 / th[o]
                    Z0 = -Xi[i, i] + kap ** 2 / th[o]
                    Z1 = Z0 - kh ** 2 / nu1
                    rec('Step 2: Im nu1 >= 1', 1, nu1.imag)
                    rec('Step 2: |nu1| <= 3 rho', abs(nu1), 3 * vr)
                    rec('Step 2: |kh/nu1|^2 <= T', abs(kh / nu1) ** 2, Z1.imag)
                    rec('Step 2: |kh-(1-kap/th)|^2 <= 2 Im Z0', abs(kh - (1 - kap / th[o])) ** 2, 2 * Z0.imag)
                    rec('Step 2: |Z1-Z0| <= |kh|^2', abs(Z1 - Z0), abs(kh) ** 2)
                    rec('(6.12) (error)', abs(Z + 1j - nu1 - kh ** 2 / (t[i] - Z0)), 1e-6 * (1 + abs(Z)) * (1 + 1 / abs(t[i] - Z0)))
        # Step 1 of the paper: if both t_i are outside I_i and |Z|>lam then both |theta_i| < 1/rho   (rho = 11, lam = 100 rho^2)
        vr = 11.0
        th = np.diag(B0)
        inI = [abs(th[i]) >= 1 / vr and abs(kap) <= 2 * abs(th[i]) for i in (0, 1)]
        if abs(Z) > 100 * vr ** 2 and not any(inI):
            rec('Step 1: both |theta_i| < 1/rho', max(abs(th)), 1 / vr)
        # Step B/C of the second proof with eps = 1e-4, eps_b = 1e-2
        if abs(V) < 1e-4:
            V1, V2 = V0 + b[0, 1] ** 2 / B[1, 1], V0 + b[0, 0] ** 2 / B[0, 0]
            good = (abs(V1) >= 1e-2 and abs(GY[0, 0]) >= 0.2) or (abs(V2) >= 1e-2 and abs(GY[1, 1]) >= 0.2)
            if not good:
                rec('Step B: |V^(1)| < eps_b', abs(V1), 1e-2)
                rec('Step B: |V^(2)| < eps_b', abs(V2), 1e-2)
                rec('Step B: |B12| <= 3', abs(B[0, 1]), 3)
                rec('Step B: |B_ii| <= 2', max(abs(B[0, 0]), abs(B[1, 1])), 2)
                rec('Step B: |det B| <= 20 eps_b', abs(np.linalg.det(B)), 0.2)


def resonant_points(S, m):
    """points t with small |V|: minimise |V| along random lines, exact roots of Re V in t1"""
    from t3_twovar import reduced
    B0, c, b, a, v0 = reduced(S)
    pts = [rng.uniform(-1, 1, 2) for _ in range(m)]
    for t2 in np.concatenate([rng.uniform(-1, 1, m), np.clip(-B0[1, 1].real + rng.normal(size=m) * 10 ** rng.uniform(-4, 0, m), -1, 1)]):
        B22 = t2 + B0[1, 1]
        z1 = -B0[0, 0] + B0[0, 1] ** 2 / B22
        beta = b[0, 0] - b[0, 1] * B0[0, 1] / B22
        V1 = v0 + b[0, 1] ** 2 / B22
        z0 = z1 - beta ** 2 / V1
        if abs(z0.real) <= 1:
            pts.append(np.array([z0.real + rng.normal() * abs(z0.imag), t2]))
            pts.append(np.array([z0.real, t2]))
    return pts


cnt = 0
for _ in range(1500):
    M = 6 + rng.integers(1, 4)
    E = rng.uniform(-1, 1)
    S = make_S(complete(xi_vec(M, E), rng))
    check(S, E, resonant_points(S, 3))
    cnt += 1
for _ in range(1500):
    S, E = lattice_env()
    check(S, E, resonant_points(S, 3))
    cnt += 1
files = glob.glob('hom_*.npy') + glob.glob('branch_*.npy')
for f in files:
    S = np.load(f)
    check(S, 0, resonant_points(S, 200))
    # small perturbation in the class is not needed: these are exact members of the class
print(f'{cnt} random environments (half of them true lattice systems, potentials from 1e-3 to 1e2.5) and {len(files)} near-extremal ones')
print(f'{"inequality (lhs <= rhs)":48s} {"max (lhs-rhs)/scale":>20s} {"max lhs/rhs":>12s} {"cases":>8s}')
for k_, v_ in viol.items():
    print(f'{k_:48s} {v_[0]:20.2e} {v_[1]:12.4f} {v_[2]:8d}')

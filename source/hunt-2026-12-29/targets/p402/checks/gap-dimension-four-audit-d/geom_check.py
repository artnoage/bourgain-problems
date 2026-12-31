#!/usr/bin/env python3
"""Numerical tests of an auditor (double precision, no proof) of the geometric facts that Section 6 uses.

G1  truncated orbits (6.1): |y^_i-y_i| <= C rho r^{i-i1}, |x^_i-x_i| <= C rho r^{i2-i}; planes along the orbit and along the
    truncated orbit that are close at one time are close at all times (error C rho), also at the right points x_i.
G2  the formula t(R^,R-)=O_k R(J(p_R-q_k)-J(p_R'-q_k)) of (B2) and its mirror image O_g^{-1}R(J(y_u-p_g)-J(y'_u-p_g)) of
    Proposition 6.2: they are the values at x_{i0} resp. y_{i0} of the lines with the values Rb at y_v resp. Ra at x_u.
G3  the linear algebra of (B2), 3.1, 3.2: a line that is in the plane P up to e1 and orthogonal to f up to e2 has distance
    <= C(e1+(e1+e2)/|P_P f|) from the line in P orthogonal to P_P f; and this is false in a 3-space P (so dim P=2 matters).
G4  a synthetic window that is not good: y_u on S^-, x_v on S^+ with dir S^- = N^perp at x_u and dir S^+ = N at y_v.  Then all
    phases <a,O_m b> vanish, and the planes along the orbit have the directions stated in Prop. 5.5(a) and Lemma 5.11.
G5  a common sphere: if y_i,x_i lie on a Gamma-invariant 2-sphere, dir_i(Sigma) is constant along the orbit (4.2).
"""
import numpy as np

rng = np.random.default_rng(402)


def J(v):
    return v / np.dot(v, v)


def R(v):
    return np.eye(4) - 2 * np.outer(v, v) / np.dot(v, v)


def rand_O():
    q, r = np.linalg.qr(rng.normal(size=(4, 4)))
    return q * np.sign(np.diag(r))


class G:
    """g(x)=p+lam*O*J(x-q)"""
    def __init__(s, p, q, lam, O):
        s.p, s.q, s.lam, s.O = p, q, lam, O

    def __call__(s, x):
        return s.p + s.lam * s.O @ J(x - s.q)

    def inv(s, y):
        return s.q + s.lam * s.O.T @ J(y - s.p)

    def oo(s, x):
        return s.O @ R(x - s.q)


def compose(gs):
    """p_g, q_g, O_g of the product gs[0]...gs[-1]"""
    p = gs[-1].p
    for g in reversed(gs[:-1]):
        p = g(p)
    q = gs[0].q
    for g in gs[1:]:
        q = g.inv(q)
    x = q + np.array([.7, -.4, .5, .6])
    M, z = np.eye(4), x
    for g in reversed(gs):
        M = g.oo(z) @ M
        z = g(z)
    return p, q, M @ R(x - q)


def basis(U):
    q, _ = np.linalg.qr(U)
    return q[:, :U.shape[1]]


def dist(U, V):
    A, B = basis(U), basis(V)
    return np.linalg.norm(A @ A.T - B @ B.T, 2)


def sep_points(m, sep=.35):
    pts = []
    while len(pts) < m:
        v = rng.uniform(-1, 1, 4)
        if np.dot(v, v) < 1 and all(np.linalg.norm(v - w) > sep for w in pts):
            pts.append(v)
    return pts


def word(n, r):
    """letters with |p_{e_{j+1}}-q_{e_j}| bounded below, all p,q separated along the word"""
    out = []
    lastq = None
    for _ in range(n):
        while True:
            p, q = rng.uniform(-1, 1, 4), rng.uniform(-1, 1, 4)
            if np.dot(p, p) > 1 or np.dot(q, q) > 1:
                continue
            if lastq is not None and np.linalg.norm(p - lastq) < .5:
                continue
            break
        out.append(G(p, q, r * rng.uniform(.5, 2), rand_O()))
        lastq = q
    return out


def far(p, d=.5):
    while True:
        v = rng.uniform(-1, 1, 4)
        if np.linalg.norm(v - p) > d:
            return v


def orbit(e, y):
    n = len(e)
    ys = [y]
    for g in e:
        ys.append(g.inv(ys[-1]))
    xs = [None] * n
    xs[n - 1] = e[n - 1].p
    for i in range(n - 2, -1, -1):
        xs[i] = e[i](xs[i + 1])            # x_i=e_{i+1}(x_{i+1}); letters are e[0]=e_1,...
    return ys, xs


def g1(r=.02, n=14, Ks=2, trials=300):
    m1 = m2 = m3 = m4 = 0.
    rat = 0.
    for _ in range(trials):
        e = word(n, r)
        y = far(e[0].p)
        ys, xs = orbit(e, y)
        i1, i2 = 4, 9
        Y = compose(e[i1 - Ks:i1])[1]
        X = compose(e[i2:i2 + Ks])[0]
        yh, xh = {i1: Y}, {i2: X}
        for i in range(i1, i2):
            yh[i + 1] = e[i].inv(yh[i])
        for i in range(i2 - 1, i1 - 1, -1):
            xh[i] = e[i](xh[i + 1])
        rho = max(np.linalg.norm(yh[i1] - ys[i1]), np.linalg.norm(xh[i2] - xs[i2]))
        for i in range(i1, i2 + 1):              # contraction factors along the orbit instead of the powers r^(i-i1), r^(i2-i)
            cy = np.prod([e[j].lam / np.dot(ys[j] - e[j].p, ys[j] - e[j].p) for j in range(i1, i)])
            cx = np.prod([e[j].lam / np.dot(xs[j + 1] - e[j].q, xs[j + 1] - e[j].q) for j in range(i, i2)])
            m1 = max(m1, np.linalg.norm(yh[i] - ys[i]) / (rho * cy + 1e-14))
            m2 = max(m2, np.linalg.norm(xh[i] - xs[i]) / (rho * cx + 1e-14))
        for dim in (1, 2):
            U = rng.normal(size=(4, dim))
            V = U.copy()                      # equal at the time j
            j = rng.integers(i1, i2 + 1)
            Us, Vs = {j: U}, {j: V}
            for i in range(j, i2):
                Us[i + 1] = e[i].oo(ys[i + 1]).T @ Us[i]
                Vs[i + 1] = e[i].oo(yh[i + 1]).T @ Vs[i]
            for i in range(j - 1, i1 - 1, -1):
                Us[i] = e[i].oo(ys[i + 1]) @ Us[i + 1]
                Vs[i] = e[i].oo(yh[i + 1]) @ Vs[i + 1]
            for i in range(i1, i2 + 1):
                m3 = max(m3, dist(Us[i], Vs[i]) / rho)
                m4 = max(m4, dist(R(xs[i] - ys[i]) @ Us[i], R(xh[i] - yh[i]) @ Vs[i]) / rho)
    print("G1  rho:=max(|y^-y| at i1, |x^-x| at i2);  max |y^-y|/(rho*contraction) = %.2f,  same for x: %.2f;  planes at y: %.2f rho,  at x: %.2f rho" % (m1, m2, m3, m4))


def g2(trials=300):
    for r in (.05, .02, .01):
        worst_b = worst_a = 0.
        n, u, v, i0 = 12, 3, 9, 6
        for _ in range(trials):
            e = word(n, r)
            y = far(e[0].p)
            ys, xs = orbit(e, y)
            # second right word R' with the same letters e_1..e_v
            while True:
                e2 = word(n - v, r)
                if np.linalg.norm(e2[0].p - e[v - 1].q) > .5 and np.linalg.norm(e2[0].p - e[v].p) > .3:
                    break
            pR, pR2 = compose(e[v:])[0], compose(e2)[0]
            qm = compose(e[u:v])[1]
            b = J(pR - qm) - J(pR2 - qm)
            U = b.reshape(4, 1)                                  # value at y_v
            for i in range(v - 1, i0 - 1, -1):
                U = e[i].oo(ys[i + 1]) @ U
            valx = R(xs[i0] - ys[i0]) @ U                        # value at x_{i0}
            pk, qk, Ok = compose(e[i0:v])
            t = Ok @ (J(pR - qk) - J(pR2 - qk)).reshape(4, 1)
            worst_b = max(worst_b, dist(valx, t) / r**(v - i0))
            # mirror image: second left word l' with the same letters e_{u+1}..
            while True:
                l2 = word(u, r)
                if np.linalg.norm(l2[-1].q - e[u].p) > .5 and np.linalg.norm(l2[-1].q - e[u - 1].q) > .3:
                    break
            y2 = far(l2[0].p)
            for g in l2:
                y2 = g.inv(y2)
            pm = compose(e[u:v])[0]
            a = J(ys[u] - pm) - J(y2 - pm)
            U = R(xs[u] - ys[u]) @ a.reshape(4, 1)               # value at x_u is Ra, so the value at y_u is R_{x_u-y_u}a
            for i in range(u, i0):
                U = e[i].oo(ys[i + 1]).T @ U
            pg, qg, Og = compose(e[u:i0])
            nn = Og.T @ (J(ys[u] - pg) - J(y2 - pg)).reshape(4, 1)
            worst_a = max(worst_a, dist(U, nn) / r**(i0 - u))
        print("G2  r=%.2f: error of t(R^,R-) at x_i0: %.1f r^(v-i0);  mirror image at y_i0: %.1f r^(i0-u)" % (r, worst_b, worst_a))


def g3(trials=200000):
    worst = 0.
    for _ in range(trials // 10):
        P = basis(rng.normal(size=(4, 2)))
        Q = np.linalg.svd(P)[0][:, 2:]
        s = 10**rng.uniform(-3, 0)
        f = P @ (lambda h: h / np.linalg.norm(h))(rng.normal(size=2)) * s
        g = rng.normal(size=2)
        f = f + Q @ g / np.linalg.norm(g) * np.sqrt(1 - s * s)
        f /= np.linalg.norm(f)
        e1, e2 = 10**rng.uniform(-9, -4), 10**rng.uniform(-9, -4)
        fp = P.T @ f
        nl = P @ np.array([-fp[1], fp[0]]) / np.linalg.norm(fp)
        # extremal choice: component e1 orthogonal to P in the worst direction, scalar product with f equal to e2
        h = Q @ (Q.T @ f)
        h = h / np.linalg.norm(h) if np.linalg.norm(h) > 1e-12 else Q[:, 0]
        sg = rng.choice([-1, 1])
        w = sg * e1 * h
        c = (e2 - np.dot(w, f)) / np.linalg.norm(fp)
        tau = nl + c * (P @ fp) / np.linalg.norm(fp) + w
        tau /= np.linalg.norm(tau)
        d = np.linalg.norm(np.outer(tau, tau) - np.outer(nl, nl), 2)
        worst = max(worst, d / (e1 + (e1 + e2) / np.linalg.norm(fp)))
    print("G3  plane: max distance/(e1+(e1+e2)/|P_P f|) = %.3f" % worst)
    P = np.eye(4)[:, :3]
    f = P[:, 0]
    a, b = P[:, 1], P[:, 2]
    print("G3  3-space: two lines, both in P and orthogonal to f, with distance %.1f (no spreading argument possible)" % np.linalg.norm(np.outer(a, a) - np.outer(b, b), 2))


def point_on_sphere(p, V, z3):
    """a point y with J(y-p) in z3+V"""
    while True:
        z = z3 + V @ rng.uniform(-1.5, 1.5, V.shape[1])
        if .5 < np.linalg.norm(z) < 3:
            return p + J(z)


def F(y, U):
    v = np.concatenate([y, [np.dot(y, y), 1.]])
    D = np.vstack([U, 2 * (y @ U).reshape(1, -1), np.zeros((1, U.shape[1]))])
    return v.reshape(6, 1), D


def direction(S, y):
    """dir(S,y): S a j+2-dimensional subspace of R^6 that contains v(y)"""
    v, _ = F(y, np.eye(4)[:, :1])
    Bv = np.concatenate([-2 * y, [1.], [np.dot(y, y)]])          # B(w,v(y)) with B(v(x),v(y))=|x-y|^2
    S = basis(S)
    c = Bv @ S
    N = np.linalg.svd(c.reshape(1, -1))[2][1:].T
    T = S @ N                                                    # S cap v(y)^perp, contains v(y)
    H = T[:4] - np.outer(y, T[5])                                # coefficient h of v(y)*s+D_y h
    u, s, _ = np.linalg.svd(H)
    return u[:, :S.shape[1] - 2]


def g4(trials=200):
    ph = d1 = d2 = d3 = d4 = 0.
    r, n, u, v = .02, 12, 3, 9
    for _ in range(trials):
        m = word(v - u, r)
        pm, qm, Om = compose(m)
        V = basis(rng.normal(size=(4, 2)))                       # dir S^- at p_m, = N^perp
        W = basis(np.linalg.svd(Om.T @ V)[0][:, 2:])             # dir S^+ at q_m, O_m W = V^perp = N(m)
        z3, w3 = (lambda a, b: (a / np.linalg.norm(a), b / np.linalg.norm(b)))(rng.normal(size=4), rng.normal(size=4))
        yu = [point_on_sphere(pm, V, z3) for _ in range(6)]
        xv = [point_on_sphere(qm, W, w3) for _ in range(6)]
        for a in yu:
            for b in xv:
                A = J(a - pm) - J(yu[0] - pm)
                B = J(b - qm) - J(xv[0] - qm)
                ph = max(ph, abs(A @ Om @ B))
        # orbit from u to v with y_u=yu[1], x_v=xv[1]
        ys, xs = [yu[1]], [xv[1]]
        for g in m:
            ys.append(g.inv(ys[-1]))
        for g in reversed(m):
            xs.insert(0, g(xs[0]))
        Nx = np.linalg.svd(V)[0][:, 2:]                          # N(m), value at x_u
        U = R(xs[0] - ys[0]) @ Nx                                # value at y_u
        for i, g in enumerate(m):
            U = g.oo(ys[i + 1]).T @ U                            # value at y_v
        # S^- through p_m and yu[0] with direction V; S^+ through q_m and xv[0] with direction W
        def S(p, V, x):
            vv, D = F(p, V)
            vx, _ = F(x, V)
            return np.hstack([vv, D, vx])
        Sm, Sp = S(pm, V, yu[0]), S(qm, W, xv[0])
        d1 = max(d1, dist(direction(Sm, pm), np.linalg.svd(Nx)[0][:, 2:]))
        d2 = max(d2, dist(direction(Sp, qm), U))
        # membership of the other points
        for y in yu:
            t = F(y, V)[0]
            Q = basis(Sm)
            d3 = max(d3, np.linalg.norm(t - Q @ (Q.T @ t)) / np.linalg.norm(t))
        for x in xv:
            t = F(x, V)[0]
            Q = basis(Sp)
            d4 = max(d4, np.linalg.norm(t - Q @ (Q.T @ t)) / np.linalg.norm(t))
    print("G4  max |<a,O_m b>| = %.1e, dir S^- = N^perp at x_u: %.1e, dir S^+ = N at y_v: %.1e (r^(v-u)=%.1e), y_u in S^-: %.1e, x_v in S^+: %.1e"
          % (ph, d1, d2, r**(v - u), d3, d4))


def g5(trials=200):
    """Moebius maps preserving the 2-plane R^2 x 0 (a 2-sphere through infinity) moved by a Moebius map h to a round sphere"""
    worst = 0.
    for _ in range(trials):
        h = G(np.array([.3, .1, .2, -.1]), np.array([.1, -.2, 1.3, .9]), 1., rand_O())      # q_h is not in the plane
        n, r = 8, .02
        # letters preserving the plane: p,q in the plane, O block diagonal
        e = []
        lastq = None
        for _ in range(n):
            while True:
                p, q = rng.uniform(-1, 1, 2), rng.uniform(-1, 1, 2)
                if lastq is None or np.linalg.norm(p - lastq) > .5:
                    break
            t, s = rng.uniform(0, 2 * np.pi, 2)
            O = np.zeros((4, 4))
            O[:2, :2] = [[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]
            O[2:, 2:] = [[np.cos(s), np.sin(s)], [np.sin(s), -np.cos(s)]]
            e.append(G(np.append(p, [0, 0]), np.append(q, [0, 0]), r, O))
            lastq = q
        y = np.append(far(np.append(e[0].p[:2], [0, 0]))[:2], [0, 0])
        while np.linalg.norm(y - e[0].p) < .5:
            y = np.append(rng.uniform(-1, 1, 2), [0, 0])
        ys, xs = orbit(e, y)
        # conjugate by h: points h(y_i), maps h e h^{-1}; orthogonal part of the derivative of (h e h^{-1}) at h(y)
        hy, hx = [h(a) for a in ys[:n]], [h(a) for a in xs]
        tang = lambda z: h.oo(z)[:, :2]                          # tangent plane of the sphere h(plane) at h(z)
        for i in range(n - 1):
            o = h.oo(ys[i]) @ e[i].oo(ys[i + 1]) @ h.oo(ys[i + 1]).T
            worst = max(worst, dist(tang(ys[i]), o @ tang(ys[i + 1])))
            worst = max(worst, dist(tang(xs[i]), R(hx[i] - hy[i]) @ tang(ys[i])))
    print("G5  invariant 2-sphere: tangent planes are transported into each other, and R_{x-y} maps T_y to T_x: error %.1e" % worst)


g1()
g2()
g3()
g4()
g5()

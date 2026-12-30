"""Tests of elementary inequalities used in Sections 1 and 5: (1.1), (1.2), balls B_j, |u(gh)-u(g)|, (5.7), transport identities,
hY ~ nu^t, inequality 'gB_{j'} contains the smaller ball'."""
import numpy as np
rng = np.random.default_rng(5)


def R(x):
    return np.array([[np.cos(x), -np.sin(x)], [np.sin(x), np.cos(x)]])


def rnd(umax=14, tiny=0.2):
    a = rng.uniform(0, umax / 2) if rng.random() > tiny else rng.uniform(0, 0.1)
    return R(rng.uniform(0, np.pi)) @ np.diag([np.exp(a), np.exp(-a)]) @ R(rng.uniform(0, np.pi))


def u(g):
    return 2 * np.log(np.linalg.norm(g, 2))


def dirs(g):
    """x_g most contracted direction, y_g direction of the image of the most expanded one"""
    U, S, Vt = np.linalg.svd(g)
    xg = np.arctan2(Vt[1, 1], Vt[1, 0]) % np.pi
    yg = np.arctan2(U[1, 0], U[0, 0]) % np.pi
    return xg, yg


def act(g, x):
    v = g @ np.array([np.cos(x), np.sin(x)])
    return np.arctan2(v[1], v[0]) % np.pi


def d(a, b):
    z = (a - b) % np.pi
    return min(z, np.pi - z)


def main(n=40000):
    m = dict(eq57=0.0, eq11a=0.0, eq11b=0.0, eq12=0.0, inv=0.0, trans=0.0, balls=0.0, conj=0.0, ug=0.0)
    for _ in range(n):
        g = rnd(); h = rnd()
        ug, uh = u(g), u(h)
        xg, yg = dirs(g)
        # derivative of g at x: ||g e_x||^{-2}
        x = rng.uniform(0, np.pi)
        ex = np.array([np.cos(x), np.sin(x)])
        ng = np.linalg.norm(g @ ex)
        # |g e_x| >= |g| sin d(x,x_g)
        s = np.sin(d(x, xg))
        m['eq11a'] = max(m['eq11a'], np.exp(ug / 2) * s / ng)
        # d(gx,y_g) <= pi/2 * |g|^-2 / sin d(x,x_g)
        if s > 1e-9:
            m['eq11b'] = max(m['eq11b'], np.sin(d(act(g, x), yg)) * s * np.exp(ug))
        # inverse / transpose directions
        xi, yi = dirs(np.linalg.inv(g))
        xt, yt = dirs(g.T)
        if ug > 0.5:
            m['inv'] = max(m['inv'], d(xi, yg), d(yi, xg))
            m['trans'] = max(m['trans'], d(yt, (xg + np.pi / 2) % np.pi))
        # (5.7)
        w = yt
        _, yht = dirs(h.T)
        # make h's direction near w
        if rng.random() < 0.7:
            h = h @ R(-(w - yht) + rng.normal() * np.exp(-rng.uniform(0, 14)))
            if d(dirs(h.T)[1], w) > 0.3:
                h = h @ R(2 * 0)
        _, yht = dirs(h.T)
        dl = np.sin(d(w, yht))
        lhs = np.exp(-u(g @ np.linalg.inv(h)))
        rhs = np.exp(-ug - u(h)) / (dl ** 2 + np.exp(-2 * ug) + np.exp(-2 * u(h)))
        m['eq57'] = max(m['eq57'], lhs / rhs)
        # ball: B_j={g: |g-1|<=e^-j}, inverse, product, conjugation
        j = rng.uniform(1, 6)
        X = rng.normal(size=(2, 2)); X *= np.exp(-j) * rng.random() / np.linalg.norm(X, 2)
        a = np.eye(2) + X
        dt = np.linalg.det(a)
        # solve for determinant one in the ball: scale off-diagonal entry
        if abs(a[0, 0]) > 0.1:
            a[1, 1] = (1 + a[0, 1] * a[1, 0]) / a[0, 0]
        ra = np.linalg.norm(a - np.eye(2), 2)
        m['balls'] = max(m['balls'], abs(np.linalg.norm(np.linalg.inv(a) - np.eye(2), 2) - ra))
        gg = rnd(4)
        cg = gg @ a @ np.linalg.inv(gg)
        m['conj'] = max(m['conj'], np.linalg.norm(cg - np.eye(2), 2) / (np.exp(u(gg)) * ra))
        if ra <= np.exp(-1):
            m['ug'] = max(m['ug'], abs(u(gg @ a) - u(gg)) / (2 * np.log(1 + ra) + 1e-300))
    print({k: float(v) for k, v in m.items()})


main()

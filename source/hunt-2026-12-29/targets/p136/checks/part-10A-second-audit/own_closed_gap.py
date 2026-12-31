"""Own test of (9.3) with one open gap n=1 and one closed gap n=2 (evidence, not proof).
Left: one-sided differences of H* along (I_1 + t J_1, t J_2), t = 0, eps, ..., 8 eps, with H and the actions
      computed from the hyperelliptic curve with two gaps (t > 0) or one gap (t = 0).
Right: (9.3), all quantities computed from the ONE-gap potential at t = 0:
      -16 [ rh_1 xi_1^2 + rh_2 xi_2^2 ],  xi_2 = J_2,  xi_1 = pi tau_1/(2 m_1) J_1 + T_12 J_2,
      16 rh_2 = 6 + 2 gamma_1^2 rh_1/(mu_2-mu_1)^2.
"""
import sys
from mpmath import mp, mpf, matrix, lu_solve, sqrt, pi, cos, sin, fsum, findroot, quad
import own_theorem1 as o

mp.dps = 50


def nodes(n):
    o.NODES = n
    o.TH = [(2 * j - 1) * pi / (2 * n) for j in range(1, n + 1)]
    o.CO = [cos(t) for t in o.TH]


def solve(idx, I, start):
    """all edges for prescribed actions"""
    N = len(idx)
    D = 2 * N + 1
    e = list(start)
    last = None
    for it in range(60):
        C, A, H, P, c = o.data(e, idx)
        F = C + [A[n] - I[n] for n in range(N)]
        nr = max(abs(v) for v in F)
        if nr < mpf(10) ** (-43):
            return H, e
        J = matrix(D, D)
        st = mpf(10) ** (-25)
        for j in range(D):
            y = list(e)
            y[j] += st
            C2, A2, *_ = o.data(y, idx)
            G = C2 + [A2[n] - I[n] for n in range(N)]
            for i in range(D):
                J[i, j] = (G[i] - F[i]) / st
        dx = lu_solve(J, matrix([-v for v in F]))
        t = mpf(1)
        while True:
            y = [e[j] + t * dx[j] for j in range(D)]
            if all(y[j] < y[j + 1] for j in range(D - 1)):
                break
            t /= 2
        e = y
    raise RuntimeError("no convergence %s" % nr)


def one_gap(I1):
    g = sqrt(8 * pi * I1)
    # continuation in the gap length, then Newton for the action
    e = None
    lo = mpf(1)
    e = o.solve_edges([1], [lo])
    cur = o.data(e, [1])[1][0]
    steps = 14
    for k in range(1, steps + 1):
        target = cur + (I1 - cur) * mpf(k) / steps
        H, e = solve([1], [target], e)
    return H, e


def run(I1, J):
    I1 = mpf(I1)
    J = [mpf(x) for x in J]
    nodes(150)
    H0, e = one_gap(I1)
    l0, a, b = e
    c = o.chi_coeff(e)
    mu1 = -c[0]
    # closed gap: kappa(mu_2) = 2 pi, kappa(b) = pi;  l = b + s^2
    kp = lambda s: (b + s * s - mu1) / sqrt((b + s * s - l0) * (b + s * s - a))
    f = lambda s: quad(kp, [0, s / 2, s]) - pi
    s2 = findroot(f, sqrt(4 * pi ** 2 - b), tol=mpf(10) ** (-40))
    mu2 = b + s2 ** 2
    # quantities of Section 9, n = 1
    g = b - a
    v1 = lambda s: 1 / (2 * sqrt(a + s * g - l0))
    av = lambda f: fsum(f((1 + x) / 2) for x in o.CO) / o.NODES
    m1 = pi * av(v1)
    s1 = av(lambda s: s * v1(s)) / av(v1)
    th1 = av(lambda s: (s - s1) ** 2 * v1(s)) / av(v1)
    ta1 = v1(s1) / sqrt(s1 * (1 - s1))
    N12 = av(lambda s: (s - s1) ** 2 * v1(s) / ((a + s * g - mu2) * (mu1 - mu2))) / av(v1)
    # n = 2 (closed)
    v2 = abs(mu2 - mu1) / (2 * sqrt(mu2 - l0) * sqrt((mu2 - a) * (mu2 - b)))
    ta2, m2 = 2 * v2, pi * v2
    N21 = 1 / (8 * (mu2 - mu1) ** 2)
    r1 = 3 * th1
    r2 = mpf(3) / 8 + N21 * g ** 2 * r1
    xi2 = pi * ta2 / (2 * m2) * J[1]
    xi1 = pi * ta1 / (2 * m1) * J[0] + ta1 / ta2 * g ** 2 * N12 * xi2
    rhs = -16 * (r1 * xi1 ** 2 + r2 * xi2 ** 2)
    print("I_1 =", mp.nstr(I1, 6), " J =", [mp.nstr(x, 4) for x in J], " mu_1 - (l_n(s_1)) =", mp.nstr(mu1 - (a + s1 * g), 4), " mu_2 =", mp.nstr(mu2, 12))
    # one-sided differences
    nodes(900)
    eps = mpf(1) / 4000
    om = [(2 * pi * n) ** 3 for n in (1, 2)]
    val = [H0 - om[0] * I1]
    start = None
    for k in range(1, 9):
        t = k * eps
        A = [I1 + t * J[0], t * J[1]]
        if start is None:
            d = sqrt(4 * pi * A[1])
            start = [l0, a, b, mu2 - d, mu2 + d]
        else:
            d = sqrt(4 * pi * A[1])
            mid = (start[3] + start[4]) / 2
            start = [start[0], start[1], start[2], mid - d, mid + d]
        H, start = solve([1, 2], A, start)
        val.append(H - om[0] * A[0] - om[1] * A[1])
    # second derivative at 0 of the interpolation polynomial through 0..8
    n = len(val)
    V = matrix(n, n)
    for i in range(n):
        for j in range(n):
            V[i, j] = mpf(i) ** j
    co = lu_solve(V, matrix(val))
    lhs = 2 * co[2] / eps ** 2
    print("   one-sided differences of H* :", mp.nstr(lhs, 18))
    print("   (9.3)                       :", mp.nstr(rhs, 18), "  rel. difference", mp.nstr(abs(lhs / rhs - 1), 3))
    print("   direct part of the closed gap -(6+2 r_1/(mu_2-mu_1)^2) J_2^2 =", mp.nstr(-(6 + 2 * r1 * g ** 2 / (mu2 - mu1) ** 2) * J[1] ** 2, 15))
    sys.stdout.flush()


if __name__ == "__main__":
    run(5, ["0", "1"])
    run(40, ["0.5", "1"])
    run(40, ["-1", "0.7"])

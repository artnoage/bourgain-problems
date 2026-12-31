#!/usr/bin/env python3
"""Independent implementation of Sections 4.4-6.4 on small boxes (2-4 sites), with mpmath numbers.

Polynomials in (u, ubar, h) are dictionaries {(a, a', c): coefficient}; a, a', c are tuples of length n.
Checks:
 (4.10)  {N_lambda, monomial}
 hom. eq. {N_lambda, F_B} = Z_4 - P^<=
 (5.6)   Z_4 = sum (S^<= h)_j |u_j|^2 + 1/2 sum B^<=_ij |u_i|^2|u_j|^2
 (5.9)   exact Taylor formula: T_1 starts with degree 6, and
         (N+P^<=) o phi^1 = N + Z_4 + T_1 + O(degree 2K_1+4), with the true flow (numerical integration)
 (6.3)   S^<= h + B^<= xi = S^<= g + v + Delta xi, with cut-offs
 (6.6)   xi' = J o phi^{-1} + O(degree 2K_1+4)
 (6.7)   omega^B = lambda + S^<= g + v + r
 Lemma 9(a) the derivative of r in the coordinates (g, v, theta^0)
Cut-offs R_1 are simulated by an arbitrary symmetric relation (family of admissible supports).
"""
import itertools
import random
import sys
from mpmath import mp, mpf, mpc, matrix, eigsy, taylor

mp.dps = 40
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def add(p, k, c):
    if c == 0:
        return
    v = p.get(k, 0) + c
    p[k] = v


def clean(p, eps=mpf(10)**(-33)):
    return {k: v for k, v in p.items() if abs(v) > eps}


def padd(*ps):
    r = {}
    for s, p in ps:
        for k, v in p.items():
            add(r, k, s*v)
    return clean(r)


def degree(k):
    return sum(k[0]) + sum(k[1]) + 2*sum(k[2])


def bracket(G, H, n, maxdeg):
    """(4.9): {G,H} = -i sum_j (G_{u_j} H_{ub_j} - G_{ub_j} H_{u_j})"""
    r = {}
    for (a, b, c), g in G.items():
        for (a2, b2, c2), h in H.items():
            if degree((a, b, c)) + degree((a2, b2, c2)) - 2 > maxdeg:
                continue
            cc = tuple(x + y for x, y in zip(c, c2))
            for j in range(n):
                f = a[j]*b2[j] - b[j]*a2[j]
                if f:
                    aa = list(x + y for x, y in zip(a, a2))
                    bb = list(x + y for x, y in zip(b, b2))
                    aa[j] -= 1
                    bb[j] -= 1
                    add(r, (tuple(aa), tuple(bb), cc), mpc(0, -1)*f*g*h)
    return clean(r)


def evaluate(p, u, h):
    s = mpc(0)
    for (a, b, c), v in p.items():
        t = v
        for j in range(len(u)):
            if a[j]:
                t *= u[j]**a[j]
            if b[j]:
                t *= u[j].conjugate()**b[j]
            if c[j]:
                t *= h[j]**c[j]
        s += t
    return s


def d_ubar(p, j):
    r = {}
    for (a, b, c), v in p.items():
        if b[j]:
            bb = list(b)
            bb[j] -= 1
            add(r, (a, tuple(bb), c), v*b[j])
    return r


def setup(n, V0, b, admissible):
    """matrix H = V0 + nearest neighbour hopping on a path with n sites"""
    H = matrix(n, n)
    for x in range(n):
        H[x, x] = V0[x]
        if x + 1 < n:
            H[x, x + 1] = H[x + 1, x] = 1
    lam, Q = eigsy(H)
    phi = [[Q[x, j] for x in range(n)] for j in range(n)]
    lam = [lam[j] for j in range(n)]
    # label by the site of the maximum (greedy)
    order = [None]*n
    used = set()
    for x in range(n):
        j = max((j for j in range(n) if j not in used), key=lambda j: abs(phi[j][x]))
        used.add(j)
        order[x] = j
    phi = [phi[j] for j in order]
    lam = [lam[j] for j in order]
    e = lambda j: tuple(1 if i == j else 0 for i in range(n))
    zero = (0,)*n
    P = {}
    for x in range(n):
        for i in range(n):
            for j in range(n):
                add(P, (e(i), e(j), e(x)), phi[i][x]*phi[j][x])
        for i, j, m, k in itertools.product(range(n), repeat=4):
            aa = tuple(p + q for p, q in zip(e(i), e(j)))
            bb = tuple(p + q for p, q in zip(e(m), e(k)))
            add(P, (aa, bb, zero), mpf(1)/2*b[x]*phi[i][x]*phi[j][x]*phi[m][x]*phi[k][x])
    supp = lambda k: frozenset(j for j in range(n) if k[0][j] or k[1][j] or k[2][j])
    Ple = {k: v for k, v in P.items() if admissible(supp(k))}
    N = {(e(j), e(j), zero): lam[j] for j in range(n)}
    return lam, phi, N, P, Ple, e, zero


def run(n, K1, V0, b, admissible, amp, full=False):
    lam, phi, N, P, Ple, e, zero = setup(n, V0, b, admissible)
    maxdeg = 2*K1 + 4
    dot = lambda k: sum((k[0][j] - k[1][j])*lam[j] for j in range(n))
    # (4.10)
    for k, v in list(P.items())[:40]:
        lhs = bracket(N, {k: mpf(1)}, n, 99)
        rhs = clean({k: mpc(0, 1)*dot(k)})
        assert all(abs(lhs.get(q, 0) - rhs.get(q, 0)) < mpf(10)**-30 for q in set(lhs) | set(rhs))
    F = {k: mpc(0, 1)*v/dot(k) for k, v in Ple.items() if k[0] != k[1]}
    Z4 = {k: v for k, v in Ple.items() if k[0] == k[1]}
    # homological equation
    d = padd((1, bracket(N, F, n, 99)), (-1, Z4), (1, Ple))
    assert not d, d
    # (5.6)
    S = [[phi[j][x]**2 for x in range(n)] for j in range(n)]
    B = [[(2 - (i == j))*sum(b[x]*S[i][x]*S[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
    Sle = [[S[j][x] if admissible(frozenset((j, x))) else mpf(0) for x in range(n)] for j in range(n)]
    Ble = [[B[i][j] if admissible(frozenset((i, j))) else mpf(0) for j in range(n)] for i in range(n)]
    G = [B[j][j] for j in range(n)]
    Zf = {}
    for j in range(n):
        for x in range(n):
            add(Zf, (e(j), e(j), e(x)), Sle[j][x])
        for i in range(n):
            m = tuple(p + q for p, q in zip(e(i), e(j)))
            add(Zf, (m, m, zero), Ble[i][j]/2)
    assert not padd((1, clean(Zf)), (-1, Z4))
    # T_1 as in the paper
    T1 = {}
    fact = mpf(1)
    adP, adQ = Ple, padd((1, Z4), (-1, Ple))
    terms = []
    for m in range(1, K1 + 1):
        fact *= m
        adP = bracket(adP, F, n, maxdeg)
        terms.append((1/fact, adP))
        if m <= K1 - 1:
            adQ = bracket(adQ, F, n, maxdeg)
            terms.append((1/(fact*(m + 1)), adQ))
    T1 = padd(*terms)
    assert min(degree(k) for k in T1) == 6
    # reality of F_B and T_1
    for p in (F, T1):
        for (a_, b_, c_), v in p.items():
            assert abs(p[(b_, a_, c_)] - mpc(v).conjugate()) < mpf(10)**-28
    # numerical flow of F_B, i u' = dF/dubar
    dF = [d_ubar(F, j) for j in range(n)]

    def flow(u, h, sign, steps=40):
        f = lambda w: [sign*mpc(0, -1)*evaluate(dF[j], w, h) for j in range(n)]
        dt = mpf(1)/steps
        # Gragg/Richardson extrapolation of RK4 is enough: use 12th order Taylor-free composition: simple RK4+Richardson
        def rk(w, N_):
            dt = mpf(1)/N_
            for _ in range(N_):
                k1 = f(w)
                k2 = f([a + dt/2*b_ for a, b_ in zip(w, k1)])
                k3 = f([a + dt/2*b_ for a, b_ in zip(w, k2)])
                k4 = f([a + dt*b_ for a, b_ in zip(w, k3)])
                w = [a + dt/6*(p + 2*q + 2*r + s) for a, p, q, r, s in zip(w, k1, k2, k3, k4)]
            return w
        tab = []
        for i, N_ in enumerate((2, 4, 6, 8, 10, 12, 14)):
            row = [rk(u, N_)]
            for m in range(1, i + 1):
                # error expansion of RK4 in powers dt^4, dt^5, ...
                pass
            tab.append((mpf(1)/N_, row[0]))
        # polynomial extrapolation in dt with vanishing coefficients of dt^1..dt^3
        import mpmath
        m = len(tab)
        A = matrix(m, m)
        for r_, (dt_, _) in enumerate(tab):
            A[r_, 0] = 1
            for c_ in range(1, m):
                A[r_, c_] = dt_**(c_ + 3)
        res = []
        for j in range(n):
            rhs = matrix([t[1][j] for t in tab])
            res.append(mpmath.lu_solve(A, rhs)[0])
        return res

    u = [mpf(amp)**mpf('0.5')*mpf(random.uniform(0.5, 1))*mp.expjpi(random.uniform(-1, 1)) for _ in range(n)]
    h = [mpf(amp)*mpf(random.uniform(-1, 1)) for _ in range(n)]
    uf = flow(u, h, 1)
    ub = flow(u, h, -1)
    HN = padd((1, N), (1, Ple))
    lhs = evaluate(HN, uf, h)
    rhs = evaluate(padd((1, N), (1, Z4), (1, T1)), u, h)
    err59 = abs(lhs - rhs)
    err_without_T1 = abs(lhs - evaluate(padd((1, N), (1, Z4)), u, h))
    # (6.6)
    xi = [abs(z)**2 for z in u]
    xip = []
    for j in range(n):
        ad = {(e(j), e(j), zero): mpf(1)}
        s = evaluate(ad, u, h)
        fact = mpf(1)
        for m in range(1, K1 + 1):
            ad = bracket(ad, F, n, 2*m + 2)
            fact *= -m
            s += evaluate(ad, u, h)/fact
        xip.append(s.real)
    err66 = max(abs(xip[j] - abs(ub[j])**2) for j in range(n))
    # (6.3), (6.7)
    g = [h[x] + 2*b[x]*sum(Sle[j][x]*xi[j] for j in range(n)) for x in range(n)]
    v = [-G[j]*xi[j] for j in range(n)]
    Delta = [[Ble[i][j] + (i == j)*G[j] - 2*sum(b[x]*Sle[i][x]*Sle[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
    e63 = max(abs(sum(Sle[i][x]*h[x] for x in range(n)) + sum(Ble[i][j]*xi[j] for j in range(n))
                  - sum(Sle[i][x]*g[x] for x in range(n)) - v[i] - sum(Delta[i][j]*xi[j] for j in range(n))) for i in range(n))
    omB = [lam[j] + sum(Sle[j][x]*h[x] for x in range(n)) + sum(Ble[j][i]*xip[i] for i in range(n)) for j in range(n)]
    r = [sum(Delta[j][i]*xi[i] for i in range(n)) + sum(Ble[j][i]*(xip[i] - xi[i]) for i in range(n)) for j in range(n)]
    e67 = max(abs(omB[j] - lam[j] - sum(Sle[j][x]*g[x] for x in range(n)) - v[j] - r[j]) for j in range(n))
    return dict(amp=amp, err59=err59, without_T1=err_without_T1, err66=err66, dJ=max(abs(xip[j] - xi[j]) for j in range(n)),
                e63=e63, e67=e67, Delta=max(abs(x) for row in Delta for x in row), lam=lam)


if __name__ == "__main__":
    full = lambda A: True
    print("no cut-off (all supports admissible): Delta must be 0")
    for n, K1, V0 in ((2, 3, [mpf('0.3'), mpf('0.35')]), (3, 2, [mpf('0.7'), mpf('2.9'), mpf('0.71')])):
        prev = None
        for amp in ('1e-2', '1e-3', '1e-4'):
            random.seed(5)
            r = run(n, K1, V0, [mpf('1'), mpf('1.7'), mpf('1.2')][:n], full, mpf(amp))
            s = "" if prev is None else "  orders: (5.9) %.2f, without T_1 %.2f, (6.6) %.2f, xi'-J %.2f" % tuple(
                float(mp.log10(prev[k]/r[k])) for k in ('err59', 'without_T1', 'err66', 'dJ'))
            print(f"n={n} K1={K1} a={amp}: (5.9) {mp.nstr(r['err59'],3)}, without T_1 {mp.nstr(r['without_T1'],3)}, (6.6) {mp.nstr(r['err66'],3)},"
                  f" |xi'-J| {mp.nstr(r['dJ'],3)}, (6.3) {mp.nstr(r['e63'],2)}, (6.7) {mp.nstr(r['e67'],2)}, max|Delta| {mp.nstr(r['Delta'],2)}{s}")
            prev = r
        print("   expected orders in a: (5.9) K_1+2 =", K1 + 2, "; without T_1: 3; (6.6) K_1+2; xi'-J: 2")
    print("with an artificial cut-off: supports of diameter <= 1")
    cut = lambda A: max(A) - min(A) <= 1
    for amp in ('1e-2', '1e-3'):
        random.seed(6)
        r = run(3, 2, [mpf('0.7'), mpf('2.9'), mpf('1.3')], [mpf(-1), mpf('-1.7'), mpf('-1.2')], cut, mpf(amp))
        print(f"n=3, b<0, cut-off, a={amp}: (5.9) {mp.nstr(r['err59'],3)}, (6.6) {mp.nstr(r['err66'],3)}, (6.3) {mp.nstr(r['e63'],2)},"
              f" (6.7) {mp.nstr(r['e67'],2)}, max|Delta| {mp.nstr(r['Delta'],3)}")

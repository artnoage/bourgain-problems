"""All 'N large' / 'q large' inequalities used in Sections 3-6, tested in logarithmic variables with the worst case lambda = e.
For every inequality: the smallest grid value of log N (resp. log q) from which on it holds on the whole rest of the grid.
A line 'NEVER' would mean that the inequality is false asymptotically."""
import mpmath as mp
mp.mp.dps = 60


def setup(eps, A, M, Cv=mp.mpf(10), e0=mp.mpf(5)):
    ep = min(mp.mpf(eps) / 10, mp.mpf(1) / 40)
    be, si, A1 = 1 - 4 * ep, 1 - 7 * ep, 2 * A + 4
    ka = ep / 8
    d1 = mp.ceil(36 / ka ** 2)
    d = 4 * d1 ** 2
    D = lambda L: mp.ceil((2 * A1 * L) ** 6)              # D(N), L=log N
    D1 = lambda L: mp.ceil((10 * D(L)) ** (1 / si))
    return ep, be, si, A1, ka, d1, d, D, D1


def ineqs_N(eps, A, M):
    ep, be, si, A1, ka, d1, d, D, D1 = setup(eps, A, M)
    Cv, e0 = mp.mpf(10), mp.mpf(5)
    c0 = mp.mpf(1) / (16 * M)
    E = mp.exp
    lg = mp.log
    out = {}
    out['(3.1) D>=1e4'] = lambda L: D(L) >= 10 ** 4
    out['(3.1) D1<=N^{eps/8}'] = lambda L: lg(D1(L)) <= ep / 8 * L
    out['(3.1) N<=lam^{D/20}'] = lambda L: L <= D(L) / 20
    out['A: 2M D <= N^eps'] = lambda L: lg(2 * M * D(L)) <= ep * L
    out['A: LDT radii'] = lambda L: 2 * L + lg(24 * M / c0) + E(si * L) <= c0 * (E(be * L) - 12 * M) / (48 * M)
    # Lemma 10(c)
    ell = lambda L: E((be + ep) * L) + 1
    out['L10: decay'] = lambda L: (mp.mpf(7) / 8 - mp.mpf(1) / 2 - (E(be * L) + 1) / (ell(L) - 2)) * E(L) / 10 > \
        2 * 2 * M * (2 * ell(L) + 1) + 2 + 2 * M + 2 * E(be * L) + 1 + lg(4)
    out['L10: phi small'] = lambda L: lg(36 * M) + 2 * M * (1 + lg(Cv + e0 + 6)) + lg(8) + L / 2 <= E(be * L) / 2
    # Lemma 11
    V = lambda L: 3 * E(ep * L) * D(L)
    out['L11a: 4N lam^{D^beta}<=lam^D'] = lambda L: lg(4) + L + D(L) ** be <= D(L)
    out['L11a: s0<=lam^{2D}'] = lambda L: lg(E(1) * (Cv + e0) + 2 + 4 * E(min(D(L), 10 ** 5))) <= 2 * min(D(L), 10 ** 5)
    l11 = lambda L: E((be + ep) * L)
    out['L11b: tau<=4N^-eps'] = lambda L: (E(be * L) + 1) / (l11(L) - D(L)) <= 4 * E(-ep * L) and l11(L) > D(L)
    out['L11b: |V+|<=20N^{1-2eps}'] = lambda L: V(L) + 2 * (l11(L) + 1) * 3 * E(ep * L) <= 20 * E((1 - 2 * ep) * L)
    out['L11b: 50N^{1-2eps}'] = lambda L: 40 * E((1 - 2 * ep) * L) + D(L) + 3 * E(ep * L) + 2 * E(be * L) + 1 <= 50 * E((1 - 2 * ep) * L)
    out['L11b: gamma margin'] = lambda L: (D(L) ** (-mp.mpf(1) / 2) - E(-L / 2)) / 4 - 8 / D(L) - 504 * E(-ep * L) >= D(L) ** (-mp.mpf(1) / 2) / 8
    out['L11b: 1/8 D^-1/2 N/10>log4'] = lambda L: D(L) ** (-mp.mpf(1) / 2) / 8 * E(L) / 10 > lg(4)
    out['L11b: V nonempty'] = lambda L: lg(18) + 2 * D(L) + lg(8) + L / 2 < E(be * L)
    out['L11b: phi small'] = lambda L: lg(18) + 2 * D(L) + lg(V(L)) + 2 * D(L) * V(L) + lg(8) + L / 2 <= E(be * L) / 2
    # Lemma 12, Prop B
    out['L12: D(D1)<=D-1'] = lambda L: D(lg(D1(L))) <= D(L) - 1
    out['B: D1<=sqrt N'] = lambda L: lg(D1(L)) <= L / 2
    H = lambda L: 6 * E(ep * L) * D(L) * D1(L)
    out['B: H<=N^{2eps}/40'] = lambda L: H(L) <= E(2 * ep * L) / 40
    out['B: exponent>=2N^sigma'] = lambda L: (E(be * L) / 2 - 2 * H(L)) / (4 * H(L)) >= 2 * E(si * L)
    out['B: t>2a'] = lambda L: E(be * L) / 2 > 2 * H(L)
    out['B: sum of radii'] = lambda L: 2 * L + lg(4 * H(L)) <= E(si * L)
    return out


def ineqs_q(eps, A, M):
    ep, be, si, A1, ka, d1, d, D, D1 = setup(eps, A, M)
    lg, E = mp.log, mp.exp
    out = {}
    Lb = lambda l: lg(mp.ceil(E(6 * l)))
    q = lambda l: E(l)
    DD = lambda l: D(Lb(l))
    DD1 = lambda l: D1(Lb(l))
    qp = lambda l: 6 * DD1(l)
    out["C: Phi(q)<q"] = lambda l: lg(qp(l)) < l
    out["C: b'<=sqrt b"] = lambda l: lg(mp.ceil(qp(l) ** 6)) <= Lb(l) / 2
    out["(6.1) 5D+3<=5D1+2"] = lambda l: 5 * DD(l) + 3 <= 5 * DD1(l) + 2
    out["(6.1) 5D1+2<=q^{1/3}"] = lambda l: lg(5 * DD1(l) + 2) <= l / 3
    out["(6.1) (6D1)^{1/3}<=5D"] = lambda l: qp(l) ** (mp.mpf(1) / 3) <= 5 * DD(l)
    n = lambda l: 6 * E(ep * Lb(l)) * DD(l) * DD1(l)
    out["(6.3) n<=q^{1/4}"] = lambda l: lg(n(l)) <= l / 4
    out["S2: 2lam^{-9D}<rho'/(8lam)"] = lambda l: lg(2) - 9 * DD(l) < -5 * DD(l) - 1 - lg(16)
    out["S2: r_x+r_y<=lam^{-5D}"] = lambda l: E(-1) / 8 + E(-5 * DD1(l) + 5 * DD(l)) <= 1
    out["S2: b<=lam^{D1/10}"] = lambda l: Lb(l) <= DD1(l) / 10
    out["S3: |x-x0|<r_x"] = lambda l: -E(l / 3) < -5 * DD(l) - 1 - lg(16)
    V = lambda l: 3 * E(ep * Lb(l)) * DD(l)
    out["S3: D1|V|<=b^beta/4"] = lambda l: DD1(l) * V(l) <= E(be * Lb(l)) / 4
    out["S3: b^beta/(4n)>=q^4"] = lambda l: be * Lb(l) - lg(4) - l / 4 >= 4 * l
    C1 = (d + 1) ** 2
    C = 10 * d * C1
    out["S3: C1^n(1+C)<=lam^{q^3/2}"] = lambda l: E(l / 4) * lg(C1) + lg(1 + C) <= E(3 * l) / 2
    out["S4: C1^n<=lam^{q^2/20}"] = lambda l: E(l / 4) * lg(C1) <= E(2 * l) / 20
    out["S4: measure"] = lambda l: lg(2 * E(2 * l) / 5) - mp.mpf(5) / 2 * E(l) + mp.mpf(1) / 2 < -2 * Lb(l) - E(l)
    out["S5: q^2/(20n)>=q^{3/2}"] = lambda l: 2 * l - lg(20) - l / 4 >= mp.mpf(3) / 2 * l
    out["S6: |E'|>=lam^{-6D1}"] = lambda l: -5 * DD1(l) - 1 - lg(2) - Lb(l) >= -6 * DD1(l)
    out["S6: r_x+b r_y<=lam^{-5D}"] = lambda l: E(-1) / 8 + E(Lb(l) - 5 * DD1(l) + 5 * DD(l)) <= 1
    out["S6: Q' small"] = lambda l: lg(C) + d * lg(1 + E(Lb(l))) - E(mp.mpf(3) / 2 * l) <= -qp(l) ** 3
    return out


def scan(out, grid, name):
    for k, f in out.items():
        good = [bool(f(g)) for g in grid]
        i = len(good)
        while i > 0 and good[i - 1]:
            i -= 1
        print("   %-34s %s" % (k, "NEVER on the grid" if i == len(good) else "holds for all grid values %s >= %s" % (name, mp.nstr(grid[i], 5))))


for eps, A, M in [(0.5, 1, 2), (0.1, 3, 4)]:
    print("eps =", eps, " A =", A, " M =", M)
    gridL = [mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(0, 40 * 9)]
    scan(ineqs_N(eps, A, M), gridL, 'log N')
    gridl = [mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(0, 40 * 5)]
    scan(ineqs_q(eps, A, M), gridl, 'log q')

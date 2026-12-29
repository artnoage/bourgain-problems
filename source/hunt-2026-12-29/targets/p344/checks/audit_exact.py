"""Independent exact checks for the audit of note_lossfree_n_ge_3.tex (P344).

Everything below uses fractions.Fraction (own small linear algebra, no sympy); the symbolic checks are in audit_symbolic.py.
Written without using check_note_identities.py.  A failed assertion stops the script.

T1  (2.1): w(z')-w(z) and the symmetric form  dz_i = -C_i (g+g').dz + C_i dw ; recentring z -> z - z0
T2  start of the recursion: z = (-eta/A^2, xi/A): formulas for w, g, w/(eps s^2) and the three conditions on Lambda
T3  phase identity in Lemma 5.1
T4  (7.1), (7.2) for k != i and for BOTH principal windows, the last change of variables, scaling factors in (W1)-(W3), nst
T5  identity of Section 8, Step 2 (frequencies u = Hz, labels b)
T6  exponents: (5.1), power of S in Section 6, gap conditions and Step 3 of Section 8 (3 <= n <= 60)
T7  five shifted grids: nested, and an interval shorter than 1/5 of the side is cut by at most one of them
T8  Lemma 4.1(b) on random and adversarial trees, with the explicit constants 1, 1, 6/5
"""
import random
from fractions import Fraction as F

random.seed(20261229)
def rq(a=-3, b=3, den=11):
    return F(random.randint(a * den, b * den), den)
def vec(n, sc=F(1)):
    return [sc * rq() for _ in range(n)]
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))
def add(a, b, t=F(1)):
    return [x + t * y for x, y in zip(a, b)]
def scal(t, a):
    return [t * x for x in a]
def mv(M, v):
    return [dot(r, v) for r in M]
def T(M):
    return [list(c) for c in zip(*M)]
def mm(A, B):
    Bt = T(B)
    return [[dot(r, c) for c in Bt] for r in A]
def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]
def inv(M):
    n = len(M)
    A = [list(r) + e for r, e in zip(M, eye(n))]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = scal(1 / A[c][c], A[c])
        for r in range(n):
            if r != c and A[r][c] != 0:
                A[r] = add(A[r], A[c], -A[r][c])
    return [r[n:] for r in A]
def unit(n, i):
    return [F(int(j == i)) for j in range(n)]
def quad(B, z):
    return dot(z, mv(B, z))
def w(z, i, C, gam, B, c):
    return z[i] / C + 2 * dot(gam, z) + quad(B, z) + c
def randB(n, r):
    """B = B_W + B_V with B_W small and B_V near the identity"""
    B = [[F(0)] * n for _ in range(n)]
    for a in range(r):
        for b in range(a, r):
            B[a][b] = B[b][a] = rq() / 50
    for a in range(r, n):
        B[a][a] = 1 + rq() / 20
        for b in range(a + 1, n):
            B[a][b] = B[b][a] = rq() / 40
    return B

# ---------------------------------------------------------------- T1
cnt = 0
for n in range(2, 7):
    for r in range(1, n + 1):
        for i in range(r):
            B, gam, c, C = randB(n, r), vec(n), rq(), F(random.randint(1, 9), 9)
            z, z2 = vec(n), vec(n)
            dz = add(z2, z, F(-1))
            g, g2 = add(mv(B, z), gam), add(mv(B, z2), gam)
            dw = w(z2, i, C, gam, B, c) - w(z, i, C, gam, B, c)
            assert add(g2, g, F(-1)) == mv(B, dz)
            assert dot(add(unit(n, i), g, 2 * C), dz) + C * quad(B, dz) == C * dw
            assert dz[i] == -C * dot(add(g, g2), dz) + C * dw
            z0 = vec(n)                                   # recentring: new gamma, same labels
            gam2, zc = add(gam, mv(B, z0)), add(z, z0, F(-1))
            const = w(z, i, C, gam, B, c) - (zc[i] / C + 2 * dot(gam2, zc) + quad(B, zc))
            zc2 = add(z2, z0, F(-1))
            assert add(mv(B, zc), gam2) == g
            assert w(z2, i, C, gam, B, c) == zc2[i] / C + 2 * dot(gam2, zc2) + quad(B, zc2) + const
            cnt += 1
print("T1 ok:", cnt, "waves")

# ---------------------------------------------------------------- T2
cnt = 0
for n in range(2, 7):
    d = n - 1
    for _ in range(20):
        A, Lam, L, A0 = F(random.randint(5, 40)), F(random.randint(9, 99)), F(random.randint(1, 3)), F(random.randint(1, 5), 2)
        rho, eps = F(1, random.randint(100, 900)), F(1, random.randint(3, 9))
        cc = [F(random.randint(0, 20), 20) for _ in range(d)]
        u, tau = vec(d), rq()
        xi = add(cc, u, rho)
        eta = dot(cc, cc) + 2 * dot(cc, add(xi, cc, F(-1))) + rho**2 * tau
        z = [-eta / A**2] + scal(1 / A, xi)
        B = [[F(int(a == b and a > 0)) for b in range(n)] for a in range(n)]
        ww = w(z, 0, F(1), [F(0)] * n, B, F(0))
        assert ww == (dot(xi, xi) - eta) / A**2 == rho**2 * (dot(u, u) - tau) / A**2
        assert mv(B, z) == [F(0)] + scal(1 / A, xi)
        s = Lam * rho / (2 * A)
        assert ww / (eps * s**2) == 4 * (dot(u, u) - tau) / (eps * Lam**2)
        # conditions: A0 rho^2/A^2 <= eps s^2 iff Lam^2 >= 4 A0/eps ; L rho/A <= lam s iff Lam >= 2L/lam ; separation iff |c-c'| >= 4 L rho
        assert (A0 * rho**2 / A**2 <= eps * s**2) == (Lam**2 >= 4 * A0 / eps)
        lam = F(1, random.randint(2, 20))
        assert (L * rho / A <= lam * s) == (Lam >= 2 * L / lam)
        dist = Lam * rho * F(random.randint(10, 30), 10)
        assert ((dist - 2 * L * rho) / A >= s * dist / (Lam * rho)) == (dist >= 4 * L * rho)
        cnt += 1
print("T2 ok:", cnt, "caps")

# ---------------------------------------------------------------- T3
cnt = 0
for n in range(2, 7):
    for r in range(1, n + 1):
        for i in range(r):
            B, gam, c, C = randB(n, r), vec(n), rq(), F(random.randint(1, 50), 1000)
            R = F(1, random.randint(5, 90))
            z0, z, gA = vec(n), vec(n), vec(n)
            g0 = add(mv(B, z0), gam)
            nA = add(unit(n, i), gA, 2 * C)
            zeta = scal(1 / R, add(z, z0, F(-1)))
            lhs = dot(nA, add(z, z0, F(-1))) / (C * R**2)
            rhs = -2 * dot(scal(1 / R, add(g0, gA, F(-1))), zeta) - quad(B, zeta) \
                  + (w(z, i, C, gam, B, c) - w(z0, i, C, gam, B, c)) / R**2
            assert lhs == rhs
            cnt += 1
print("T3 ok:", cnt, "frequencies")

# ---------------------------------------------------------------- T4
cnt = 0
for n in range(2, 7):
    for r in range(1, n):
        V = range(r, n)
        for i in range(r):
            for rep in range(3):
                B = randB(n, r)
                C = [F(random.randint(1, 20), 20) for _ in range(r)]
                R = F(1, random.randint(5, 50))
                # reference labels; the pair (h,l): d0 = (z'-z)/R with large V part
                g = [vec(n, F(1, 60)) for _ in range(r)]
                d0 = [x + (4 if a in V else 0) for a, x in enumerate(vec(n))]
                gl = add(g[i], mv(B, d0), R)
                N0 = [add(unit(n, k), g[k], 2 * C[k]) if k < r else unit(n, k) for k in range(n)]
                Dg = eye(n); Dg[i][i] = C[i] * R
                U = mm(inv(N0), Dg)
                B0 = mm(mm(T(U), B), U)
                H = [unit(n, k) for k in range(r)] + [add(unit(n, i), mv(T(U), mv(B, d0)), F(2))]
                hV = H[r][r:]
                assert any(x != 0 for x in hV)
                # (Uv)_V = v for v in V ; H_{r+1}.(0,(d0)_V) = 2 d0_V^T B_V (d0)_V + 2 (d0)_W^T B_W (Uv)_W
                v = [F(0)] * r + d0[r:]
                Uv = mv(U, v)
                assert Uv[r:] == d0[r:]
                vW = Uv[:r] + [F(0)] * (n - r)
                assert dot(H[r], v) == 2 * quad(B, v) + 2 * dot(mv(B, d0), vW)
                # basis of ker H inside V : solve hV . x = 0
                piv = next(a for a in range(n - r) if hV[a] != 0)
                ker = []
                for a in range(n - r):
                    if a != piv:
                        x = [F(0)] * n
                        x[r + a] = F(1); x[r + piv] = -hV[a] / hV[piv]
                        ker.append(x)
                assert all(all(y == 0 for y in mv(H, x)) for x in ker) and len(ker) == n - r - 1
                HHt = mm(H, T(H))
                J = mm(T(H), inv(HHt))
                if ker:
                    E1 = T(ker)
                    G = inv(mm(mm(ker, B0), E1))
                    corr = mm(E1, mm(G, mm(mm(ker, B0), J)))
                    J1 = [add(a, b, F(-1)) for a, b in zip(J, corr)]
                    assert all(x == 0 for row in mm(mm(ker, B0), J1) for x in row)
                else:
                    J1 = J
                assert mm(H, J1) == eye(r + 1)
                sig = F(1, random.randint(5, 20))
                Gam = [scal(sig, J1[a]) + ([ker[b][a] for b in range(len(ker))]) for a in range(n)]
                HG = mm(H, Gam)
                assert HG == [scal(sig, unit(n, k)) for k in range(r + 1)]
                Bn = mm(mm(T(Gam), B0), Gam)
                assert all(Bn[a][b] == 0 for a in range(r + 1) for b in range(r + 1, n))
                sB = mm(mm(T(J1), B0), J1)
                assert all(Bn[a][b] == sig**2 * sB[a][b] for a in range(r + 1) for b in range(r + 1))
                iU, iG = inv(U), inv(Gam)
                for k in range(r + 1):
                    fam, base = (i, gl) if k == r else (k, g[k])
                    Ck, Cp = C[fam], (F(1) if fam == i else C[fam] * R)
                    z, dy, tp, c = vec(n), vec(n), vec(n, F(1, 9)), rq()
                    gam = add(add(base, tp, R), mv(B, z), F(-1))       # so that g(z) = base + R t'
                    z2 = add(z, dy, R)
                    dw = w(z2, fam, Ck, gam, B, c) - w(z, fam, Ck, gam, B, c)
                    dY = mv(iU, dy)
                    for kk in range(n):
                        want = dot(N0[kk], dy) / (C[i] * R) if kk == i else dot(N0[kk], dy)
                        assert dY[kk] == want
                    if fam == i:                                       # (7.1)
                        extra = 2 * dot(mv(B, d0), dy) if k == r else F(0)
                        assert dY[i] == -2 * dot(tp, dy) - quad(B, dy) - extra + dw / R**2
                    tpp = mv(T(U), tp)
                    assert dot(add(H[k], tpp, 2 * Cp), dY) + Cp * quad(B0, dY) == Cp * dw / R**2    # (7.2)
                    dtpp = mv(T(U), mv(B, dy))
                    assert dtpp == mv(B0, dY)
                    dZ = scal(1 / sig, mv(iG, dY))
                    gn = scal(1 / sig, mv(T(Gam), tpp))
                    dgn = scal(1 / sig, mv(T(Gam), dtpp))
                    assert dgn == mv(Bn, dZ)
                    dwn = dw / (R**2 * sig**2)
                    assert dot(add(unit(n, k), gn, 2 * Cp), dZ) + Cp * quad(Bn, dZ) == Cp * dwn
                    assert scal(R, mv(U, scal(sig, mv(Gam, dZ)))) == scal(R, dy)                    # dz = R U sigma Gamma dZ
                    # nst: w_new/(eps' s'^2) = w/(eps s^2) * eps/(eps' beta0^2 sigma^2), s' = beta0 s/R
                    s, b0, e1, e2 = F(1, 700), F(1, 9), F(1, 1000), F(1, 7)
                    sp = b0 * s / R
                    assert dwn / (e2 * sp**2) == dw / (e1 * s**2) * e1 / (e2 * b0**2 * sig**2)
                    cnt += 1
print("T4 ok:", cnt, "waves (2<=n<=6, all r<n, all i, both principal windows)")

# ---------------------------------------------------------------- T5
cnt = 0
for n in range(3, 7):
    for rep in range(20):
        B = randB(n, n)
        C = [F(random.randint(1, 20), 20) for _ in range(n)]
        g0 = [vec(n, F(1, 60)) for _ in range(n)]
        H = [add(unit(n, k), g0[k], 2 * C[k]) for k in range(n)]
        HiT = T(inv(H))
        for i in range(n):
            z, z2, gam, c = vec(n), vec(n), vec(n), rq()
            g, g2 = add(mv(B, z), gam), add(mv(B, z2), gam)
            b, b2 = mv(HiT, add(g, g0[i], F(-1))), mv(HiT, add(g2, g0[i], F(-1)))
            du = mv(H, add(z, z2, F(-1)))
            assert du[i] == -C[i] * dot(add(b, b2), du) + C[i] * (w(z, i, C[i], gam, B, c) - w(z2, i, C[i], gam, B, c))
            cnt += 1
print("T5 ok:", cnt, "components")

# ---------------------------------------------------------------- T6
for n in range(2, 61):
    ps = F(2 * n, n - 1)
    for p in [ps - F(k, 100 * n) for k in range(1, 100)]:
        if p <= 2:
            continue
        q = p / 2; qp = q / (q - 1)
        assert 1 < q < 2 and 1 / q + 1 / qp == 1
        assert (p - 2) / p == 1 / qp and 2 / p == 1 / q
        # exponents in (5.1): m(A)^{1-q} (m_h^{q-1}E_h)^{1/q'} (m_l^{q-1}E_l)^{1/q} = (m_h/m(A))^{(q-1)/q'} (m_l E_h/m(A))^{1/q'} E_l^{1/q}
        assert (q - 1) / qp + 1 / qp == q - 1 and (q - 1) / q == 1 / qp
        # discarded part: m_h^{-(q-1)} m_h^{(q-1)/q'} = m_h^{-1/q'}
        assert -(q - 1) + (q - 1) / qp == -1 / qp
        for r in range(1, n + 1):
            a = q / r
            assert (r - 1) * a < 1
            if r < n:
                b = p / (r + 1)
                assert b <= 2 and (r - 1) * b <= 2
                assert q - 2 + 2 - b - (r - 1) * b / 2 == 0
gap = []
for n in range(3, 61):
    ps, top = F(2 * n, n - 1), F(1, 4 * n * n)
    for p in (ps, ps + top / 2, ps + top):
        q = p / 2
        assert q < 2 - F(1, 5)
        for r in range(1, n):
            b = p / (r + 1)
            assert (r - 1) * q / r < 1 and b <= 2 and (r - 1) * b <= 2
            gap.append((1 - (r - 1) * q / r) * n * n)
        # Step 3 of Section 8, exponents of h (h small, so larger exponent = smaller quantity)
        sig = F(1, 30 * n * (n - 1)**2)
        eH, a, as_ = F(-1, 10 * n), p / (2 * n), F(1, n - 1)
        emu = -eH / (n - 1)
        assert n * a == q and as_ == ps / (2 * n)
        assert emu * as_ == 3 * sig
        assert -emu + eH * (2 - p) >= 3 * sig
        assert -n * emu + eH * 2 * n * (1 - a) >= F(-1, 5)
        assert abs((n - 1) * a - 1) == (n - 1) * (p - ps) / (2 * n)
print("T6 ok: exponents and gap conditions, 2<=n<=60; min over r<n of n^2(1-(r-1)q/r) =", min(gap))

# ---------------------------------------------------------------- T7
for k in range(0, 40):
    off = sorted(((2**k * j) % 5) for j in range(5))
    assert off == [0, 1, 2, 3, 4]                     # end points at this scale: side*(Z + j'/5), j' a permutation
for _ in range(20000):
    x, ln = F(random.randint(0, 10**6), 10**6) * 7, F(random.randint(0, 199999), 10**6)     # length < 1/5
    cut = 0
    for j in range(5):
        o = F(j, 5)
        lo, hi = x - o, x + ln - o
        cut += (lo.__floor__() != hi.__floor__())
    assert cut <= 1
print("T7 ok")

# ---------------------------------------------------------------- T8
LOG2 = F(7, 10)            # log 2 < 7/10
def layer(Q):
    w = F(1)
    while Q <= w / 2:
        w /= 2
    return w
def run(depth, kids, chooser, xmode):
    """random tree; returns per layer the three sums of Lemma 4.1(b), normalised by total mass / energy"""
    out, tot = {}, [F(0), F(0)]
    def rec(m, e, Q, dep):
        if dep == 0:
            return
        ms, es = chooser(m, e, kids, dep)
        order = sorted(range(2), key=lambda t: -ms[t])
        carry = random.random() < 0.8 and ms[0] + ms[1] > 0
        if carry:
            p_, m_ = order
            x = ms[m_] / (ms[0] + ms[1])
            lay = layer(Q) if Q > 0 else None
            if lay is not None:
                rec_ = out.setdefault(lay, [F(0), F(0), F(0)])
                rec_[0] += ms[m_]; rec_[1] += es[m_]; rec_[2] += x * es[p_]
        for t in range(kids):
            if ms[t] == 0 and es[t] == 0:
                continue
            Qn = Q
            if carry and t < 2:
                Qn = Q * ((1 - x) if t == p_ else x)
            if Qn > 0:
                rec(ms[t], es[t], Qn, dep - 1)
    rec(F(1), F(1), F(1), depth)
    return out
def ch_random(m, e, kids, dep):
    a = [F(random.randint(0, 9)) for _ in range(kids)]; b = [F(random.randint(0, 9)) for _ in range(kids)]
    a[0] += 1; b[1] += 1
    return [m * x / sum(a) for x in a], [e * x / sum(b) for x in b]
def ch_slow(m, e, kids, dep):
    """x_A = 1/(k+1) along the heavy path, energy always on the heavy side: the case where a logarithm could appear"""
    k = DEP - dep + 1
    a = [F(k), F(1)] + [F(0)] * (kids - 2); b = [F(999), F(1)] + [F(0)] * (kids - 2)
    return [m * x / sum(a) for x in a], [e * x / sum(b) for x in b]
def ch_anti(m, e, kids, dep):
    a = [F(random.randint(5, 60)), F(1)] + [F(0)] * (kids - 2); b = [F(1), F(random.randint(1, 60))] + [F(0)] * (kids - 2)
    return [m * x / sum(a) for x in a], [e * x / sum(b) for x in b]
worst = [F(0)] * 3
for trial in range(300):
    DEP = 7
    for ch, kids in ((ch_random, 3), (ch_random, 2), (ch_anti, 2)):
        o = run(DEP, kids, ch, None)
        for lay, (a, b, c) in o.items():
            assert a <= 1 and b <= 1 and c <= LOG2 + F(1, 2)
            worst = [max(worst[0], a), max(worst[1], b), max(worst[2], c)]
print("T8 ok: random trees, worst normalised sums per layer", [float(x) for x in worst], "(bounds 1, 1, 1.2)")
DEP = 14
random.seed(5)
o = run(DEP, 2, ch_slow, None)
print("   slow decay x_A ~ 1/k, depth 14: third sum per layer", {str(k): round(float(v[2]), 3) for k, v in sorted(o.items(), reverse=True)[:5]},
      "sum over all layers", round(float(sum(v[2] for v in o.values())), 3))
print("ALL EXACT CHECKS PASSED")

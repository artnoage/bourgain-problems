"""Independent exact check of Lemma 31.1 and Lemma 31.2 (Part 5).

(a) Lemma 31.1.  The coefficient of v = v_{n1}..v_{n4} vbar_{m1}..vbar_{m4} in (1/3){{H4,chi},chi}+(1/6){{Z4,chi},chi} is
    computed by the rules of differentiation for monomials: every polynomial is a function (multiset of n, multiset of m) -> coefficient
    of the MONOMIAL (not symmetrized, no chains, no ordered quadruples, no identification of factors), and
        {X,Y} = -i sum_l ( X_{v_l} Y_{vbar_l} - X_{vbar_l} Y_{v_l} ).
    All coefficients are i^k times rational numbers; the power k is known (chi: one i; bracket: one i), so rational numbers suffice.
    Compared with (31.1).  Octets: only sum n = sum m and sum omega_n = sum omega_m are required (the second moments may be different),
    in particular octets for which two whole ends coincide (n contains x,x,x',x' and m contains y,y).
(b) Lemma 31.2.  Tables, partial sums and the result, on a grid of rational points which is large enough to prove the polynomial identity.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter, defaultdict
from math import factorial
import random, sys

def add(u, v): return tuple(a + b for a, b in zip(u, v))
def sub(u, v): return tuple(a - b for a, b in zip(u, v))
def msum(t, d):
    s = (0,) * d
    for x in t: s = add(s, x)
    return s
def key(t): return tuple(sorted(t))

def submultisets(t, k):
    """different sub-multisets of size k, with the complement"""
    seen = {}
    for c in combinations(range(len(t)), k):
        a = key(t[i] for i in c)
        if a not in seen: seen[a] = key(t[i] for i in range(len(t)) if i not in c)
    return seen.items()

class NotAllowed(Exception): pass

def model(G, lam):
    d = len(G); mu = F(lam) / 2
    ip = lambda u, v: sum(G[a][b] * u[a] * v[b] for a in range(d) for b in range(d))
    om = lambda n: ip(n, n)
    def norders(n): return 1 if n[0] == n[1] else 2
    # coefficient of the monomial v_{n1}v_{n2}vbar_{m1}vbar_{m2} (n, m sorted)
    def H4(n, m): return mu * norders(n) * norders(m)
    def Z4(n, m): return mu * norders(n) * norders(m) if n == m else F(0)
    def chi(n, m):                      # divided by i
        if n == m: return F(0)
        O = om(n[0]) + om(n[1]) - om(m[0]) - om(m[1])
        if O == 0: raise NotAllowed
        return mu * norders(n) * norders(m) / O
    def deriv_v(P, n, m, l):            # coefficient of the monomial (n,m) in dP/dv_l
        N = key(n + (l,)); return P(N, m) * N.count(l)
    def deriv_vb(P, n, m, l):
        M = key(m + (l,)); return P(n, M) * M.count(l)
    def bracket(P, degP, Q, degQ):      # divided by -i
        memo = {}
        def R(n, m):
            if (n, m) in memo: return memo[n, m]
            tot = F(0)
            # P_{v_l} has degree (degP-1, degP), Q_{vbar_l} has degree (degQ, degQ-1)
            for A, Ac in submultisets(n, degP - 1):
                for B, Bc in submultisets(m, degP):
                    l = sub(msum(B, d), msum(A, d))
                    tot += deriv_v(P, A, B, l) * deriv_vb(Q, Ac, Bc, l)
            for A, Ac in submultisets(n, degP):
                for B, Bc in submultisets(m, degP - 1):
                    l = sub(msum(A, d), msum(B, d))
                    tot -= deriv_vb(P, A, B, l) * deriv_v(Q, Ac, Bc, l)
            memo[n, m] = tot
            return tot
        return R
    PH = bracket(bracket(H4, 2, chi, 2), 3, chi, 2)
    PZ = bracket(bracket(Z4, 2, chi, 2), 3, chi, 2)
    # factors: (-i)^2 from the brackets, i^2 from chi, chi: product +1
    def lhs(n, m): return PH(n, m) / 3 + PZ(n, m) / 6
    def rhs(n, m):
        fac = [(0, x) for x in n] + [(1, x) for x in m]; tr = []
        for c in combinations(range(8), 3):
            kinds = [fac[i][0] for i in c]
            if len(set(kinds)) == 1: continue
            third = 0 if kinds.count(0) == 1 else 1
            y = [fac[i][1] for i in c if fac[i][0] == third][0]
            x, x1 = [fac[i][1] for i in c if fac[i][0] != third]
            D = ip(sub(x, y), sub(x1, y))
            if D == 0: raise NotAllowed
            tr.append((set(c), D))
        s = sum(1 / (D * E) for (a, D), (b, E) in combinations(tr, 2) if not a & b)
        nu = 1
        for c in list(Counter(n).values()) + list(Counter(m).values()): nu *= factorial(c)
        return 2 * F(lam) ** 3 / nu * s, nu
    return om, ip, lhs, rhs

def coinciding_ends(n, m):
    return any(cn >= 2 and cn1 >= 2 and x != x1 for (x, cn), (x1, cn1) in combinations(Counter(n).items(), 2)) and max(Counter(m).values()) >= 2 \
        or any(cn >= 2 and cn1 >= 2 and x != x1 for (x, cn), (x1, cn1) in combinations(Counter(m).items(), 2)) and max(Counter(n).values()) >= 2 \
        or (max(Counter(n).values()) >= 4 and max(Counter(m).values()) >= 2) or (max(Counter(m).values()) >= 4 and max(Counter(n).values()) >= 2)

def test_a(seed=11, quick=False):
    random.seed(seed)
    stat = Counter(); nus = Counter(); bad = 0
    # examples with coinciding ends: n = (x,x,-x,-x), m = (y,y,-y+w,-y-w), 2<Gx,x> = 2<Gy,y> + <Gw,w>
    fixed = [([[F(1)]], ((9,), (9,), (-9,), (-9,)), ((7,), (7,), (1,), (-15,)))]
    vec = [v for v in product(range(-3, 4), repeat=2) if v != (0, 0)]
    while len(fixed) < 13:
        x, y, w = (random.choice(vec) for _ in range(3)); g12 = F(random.randint(-5, 5), random.randint(1, 4))
        k = 2 * x[1] ** 2 - 2 * y[1] ** 2 - w[1] ** 2
        if k == 0: continue
        g22 = -(2 * x[0] ** 2 - 2 * y[0] ** 2 - w[0] ** 2 + 2 * g12 * (2 * x[0] * x[1] - 2 * y[0] * y[1] - w[0] * w[1])) / F(k)
        if g22 - g12 ** 2 <= 0: continue
        G = [[F(1), g12], [g12, g22]]; mx = (-x[0], -x[1])
        n = (x, x, mx, mx); m = (y, y, (w[0] - y[0], w[1] - y[1]), (-w[0] - y[0], -w[1] - y[1]))
        if set(n) & set(m): continue
        try:
            om, ip, lhs, rhs = model(G, F(3, 2)); rhs(key(n), key(m)); lhs(key(n), key(m)); lhs(key(m), key(n))
        except NotAllowed: continue
        fixed.append((G, n, m))
    for G, n, m in fixed:
        om, ip, lhs, rhs = model(G, F(3, 2)); n, m = key(n), key(m)
        assert sum(map(om, n)) == sum(map(om, m)) and msum(n, len(G)) == msum(m, len(G)) and not set(n) & set(m)
        for N, M in ((n, m), (m, n)):
            a = lhs(N, M); b, nu = rhs(N, M)
            print('  coinciding ends:', coinciding_ends(N, M), ' d =', len(G), ' nu =', nu, ' brackets:', a, ' (31.1):', b, ' equal:', a == b)
            bad += a != b; nus[nu] += 1; stat['octets'] += 1; stat['coinciding ends'] += coinciding_ends(N, M); stat['coefficient not 0'] += b != 0
            stat['different second moments'] += any(sum(x[i] * x[j] for x in N) != sum(x[i] * x[j] for x in M) for i in range(len(G)) for j in range(len(G)))
    # random G, all octets of a box with Omega = 0
    for d, box, trials, per in ((1, 9, 1, 60), (2, 2, 14, 12), (3, 1, 10, 12)):
        done = nonzero = notS = coinc = 0
        for _ in range(trials):
            while True:
                G = [[0] * d for _ in range(d)]
                for i in range(d):
                    for j in range(i, d): G[i][j] = G[j][i] = F(random.randint(-3, 3)) if i != j else F(random.randint(1, 7))
                ok = G[0][0] > 0 and (d < 2 or G[0][0] * G[1][1] - G[0][1] ** 2 > 0)
                if d == 3:
                    det = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] ** 2) - G[0][1] * (G[0][1] * G[2][2] - G[1][2] * G[0][2])
                           + G[0][2] * (G[0][1] * G[1][2] - G[1][1] * G[0][2])); ok = ok and det > 0
                if ok: break
            om, ip, lhs, rhs = model(G, F(3, 2))
            pts = [p for p in product(range(-box, box + 1), repeat=d)] if d < 3 else [p for p in product(range(-1, 2), repeat=3)]
            cls = defaultdict(list)
            for q in combinations_with_replacement(pts, 4):
                cls[msum(q, d) + (sum(map(om, q)),)].append(q)
            groups = [c for c in cls.values() if len(c) > 1]
            cnt = 0; tries = 0
            while cnt < per and tries < 4000:
                tries += 1
                n, m = random.sample(random.choice(groups), 2)
                n, m = key(n), key(m)
                if set(n) & set(m): continue
                want = coinciding_ends(n, m)
                if not want and random.random() < 0.5 and max(list(Counter(n).values()) + list(Counter(m).values())) == 1: continue
                try: b, nu = rhs(n, m); a = lhs(n, m)
                except NotAllowed: continue
                cnt += 1; done += 1; bad += a != b; nus[nu] += 1; nonzero += b != 0; coinc += want
                S = [sum(x[i] * x[j] for x in n) - sum(x[i] * x[j] for x in m) for i in range(d) for j in range(d)]
                notS += any(S)
        print(f'  d={d}: {done} random octets, coefficient != 0: {nonzero}, different second moments: {notS}, coinciding ends: {coinc}')
        stat['octets'] += done; stat['coefficient not 0'] += nonzero; stat['different second moments'] += notS; stat['coinciding ends'] += coinc
    print('  altogether:', dict(stat)); print('  wrong:', bad, '  values of nu:', dict(sorted(nus.items())))
    return bad == 0

def test_b():
    # n = (0,2q,p+q,p+q), m = (q,q,p,p+2q); coordinates with respect to (p,q)
    n = [(0, 0), (0, 2), (1, 1), (1, 1)]; m = [(0, 1), (0, 1), (1, 0), (1, 2)]
    def ip(A, B, C, u, v): return A * u[0] * v[0] + B * (u[0] * v[1] + u[1] * v[0]) + C * u[1] * v[1]
    def forms(A, B, C):
        T1 = {(1, 2): [-C, -C, A - 2 * B, A + 2 * B], (3, 4): [A, A, C, C], (1, 3): [-B, -B, -B, B + 2 * C], (2, 3): [B, B, 2 * C - B, B]}
        T1[1, 4] = T1[1, 3]; T1[2, 4] = T1[2, 3]
        T2 = {(1, 2): [C, C, A, A], (3, 4): [A + 2 * B, A - 2 * B, -C, -C], (1, 3): [B, 2 * C - B, B, B], (1, 4): [B + 2 * C, -B, -B, -B]}
        T2[2, 3] = T2[1, 3]; T2[2, 4] = T2[1, 4]
        return T1, T2
    pairs = list(combinations(range(1, 5), 2)); ok = Counter()
    # Degrees: all sums are sums of c/(D D') with the 7 forms A,B,C,A-2B,A+2B,2C-B,2C+B; times the squares of the 7 forms they are
    # homogeneous polynomials of degree 12 in (A,B,C).  A grid of 13 x 13 values of (A,B) with C=1 (no form 0) decides equality.
    As = []; Bs = []; x = F(1, 7)
    while len(As) < 13: As.append(3 + len(As) + x)
    while len(Bs) < 13: Bs.append(F(len(Bs) + 1, 11) + F(1, 100))
    C = F(1); npts = 0
    for A in As:
        for B in Bs:
            L = [A, B, C, A - 2 * B, A + 2 * B, 2 * C - B, 2 * C + B]
            assert all(L); npts += 1
            T1, T2 = forms(A, B, C)
            D1 = {P: [ip(A, B, C, sub(n[P[0] - 1], m[k]), sub(n[P[1] - 1], m[k])) for k in range(4)] for P in pairs}
            D2 = {P: [ip(A, B, C, sub(m[P[0] - 1], n[i]), sub(m[P[1] - 1], n[i])) for i in range(4)] for P in pairs}
            U = A * A - 4 * B * B; W = 4 * C * C - B * B
            comp = lambda P: tuple(x for x in range(1, 5) if x not in P)
            half = [(1, 2), (1, 3), (1, 4)]
            ss = lambda T, P: sum(1 / (T[P][k] * T[comp(P)][l]) for k in range(4) for l in range(4) if k != l)
            S1 = -2 / (A * C) - 4 / C ** 2 + 4 / U + 2 * A / (C * U) - 14 / B ** 2 - 6 / W
            t = lambda i, k: sum(1 / D2[Q][i - 1] for Q in pairs if k not in Q)
            mix = {P: sum(1 / D1[P][k - 1] * t(i, k) for k in range(1, 5) for i in range(1, 5) if i not in P) for P in pairs}
            S2 = 8 / C ** 2 + 24 / B ** 2 - 24 / U + 16 * C / (A * W) + 8 / W
            t1 = [1 / B + 1 / (B + 2 * C) + 1 / (A + 2 * B)] * 2 + [1 / C + 2 / (B + 2 * C), 1 / C + 2 / B]
            t2 = [-1 / B + 1 / (2 * C - B) + 1 / (A - 2 * B)] * 2 + [1 / C - 2 / B, 1 / C + 2 / (2 * C - B)]
            t3 = [-1 / C] * 2 + [1 / A - 2 / B, 1 / A + 2 / B]
            checks = {'table 1': D1 == T1, 'table 2': D2 == T2,
                      '12|34': ss(D1, (1, 2)) == -2 / (A * C) - 4 / C ** 2 + 4 / U + 2 * A / (C * U),
                      '13|24, 14|23': ss(D1, (1, 3)) == ss(D1, (1, 4)) == -7 / B ** 2 - 3 / W,
                      'S1 (v v)': sum(ss(D1, P) for P in half) == S1, 'S1 (vb vb)': sum(ss(D2, P) for P in half) == S1,
                      'table t': all(t(i, k) == T[k - 1] for i, T in ((1, t1), (2, t2), (3, t3), (4, t3)) for k in range(1, 5)),
                      'mixed 12': mix[1, 2] == 4 / C ** 2 - 12 / U, 'mixed 34': mix[3, 4] == 8 * C / (A * W) + 4 / U + 4 / C ** 2 + 8 / W,
                      'mixed 13+24, 14+23': mix[1, 3] + mix[2, 4] == mix[1, 4] + mix[2, 3] == 12 / B ** 2 - 8 / U + 4 * C / (A * W),
                      'S2': sum(mix.values()) == S2,
                      'result': 2 * S1 + S2 == -16 * (A * C + B * B) * (A * C - B * B) ** 2 / (A * B * B * C * U * W),
                      'coefficient': F(1, 2) * (2 * S1 + S2) == 8 * (A * C - B * B) ** 2 * (A * C + B * B)
                                     / (A * B * B * C * (A * A - 4 * B * B) * (B * B - 4 * C * C))}
            for k, v in checks.items(): ok[k] += bool(v)
    for k, v in ok.items(): print(f'  {k}: true at {v} of {npts} points')
    return all(v == npts for v in ok.values())

if __name__ == '__main__':
    print('(b) Lemma 31.2'); rb = test_b()
    print('(a) Lemma 31.1'); ra = test_a()
    print('all correct:', ra and rb)

"""High-precision test of (3.7)-(3.9) and of Lemma 3.2 (a),(b),(c) for products of
many letters.  The data of a "bad window" are produced artificially: the chords on
the two sides are orthogonal up to a prescribed number E, and the wedge products in
(T2) have a prescribed size w.  We print the worst constants; they must not depend
on r, on the number of letters or on the position of the times.
No proof, a protection against wrong powers of r.  Written by an AI agent.
"""
import sys
import mpmath as mp
import random

mp.mp.dps = 260
random.seed(7)
R = lambda a, b: mp.mpf(random.uniform(a, b))


def dot(a, b): return mp.fsum(x * y for x, y in zip(a, b))
def nn(a): return dot(a, a)
def add(a, b, s=1): return [x + s * y for x, y in zip(a, b)]
def scal(s, a): return [s * x for x in a]
def J(a): return scal(1 / nn(a), a)
def matvec(M, x): return [dot(row, x) for row in M]
def transpose(M): return [list(c) for c in zip(*M)]
def matmul(A, C):
    Ct = transpose(C)
    return [[dot(row, col) for col in Ct] for row in A]


def rand_vec(d, rad=0.9):
    while True:
        x = [R(-1, 1) for _ in range(d)]
        if nn(x) < 1:
            return scal(rad, x)


def rand_orth(d):
    M = [[mp.mpf(int(i == j)) for j in range(d)] for i in range(d)]
    for _ in range(4):
        u = [mp.mpf(random.gauss(0, 1)) for _ in range(d)]
        H = [[mp.mpf(int(i == j)) - 2 * u[i] * u[j] / nn(u) for j in range(d)] for i in range(d)]
        M = matmul(M, H)
    return M


def refl(u):
    d = len(u)
    return [[mp.mpf(int(i == j)) - 2 * u[i] * u[j] / nn(u) for j in range(d)] for i in range(d)]


class Mob:
    def __init__(s, p, q, lam, O): s.p, s.q, s.lam, s.O = p, q, lam, O
    def __call__(s, x): return add(s.p, scal(s.lam, matvec(s.O, J(add(x, s.q, -1)))))
    def inv(s): return Mob(s.q, s.p, s.lam, transpose(s.O))
    def __mul__(g, h):
        u = add(h.p, g.q, -1)
        return Mob(g(h.p), h.inv()(g.q), g.lam * h.lam / nn(u), matmul(matmul(g.O, refl(u)), h.O))


def v_(x): return list(x) + [nn(x), mp.mpf(1)]
def B(a, b):
    d = len(a) - 2
    return a[d] * b[d + 1] + a[d + 1] * b[d] - 2 * dot(a[:d], b[:d])


def lift(g):
    """matrix of g~ with g~ v(x)=|g'(x)|^-1 v(gx)"""
    d = len(g.p)
    cols = []
    for c in range(d + 2):
        w = [mp.mpf(int(i == c)) for i in range(d + 2)]
        wx, s, t = w[:d], w[d], w[d + 1]
        h = s - 2 * dot(g.q, wx) + nn(g.q) * t
        y = matvec(g.O, add(wx, scal(t, g.q), -1))
        col = add(scal(h / g.lam, v_(g.p)), list(y) + [2 * dot(g.p, y), mp.mpf(0)])
        col[d] += g.lam * t
        cols.append(col)
    return transpose(cols)


def wedge(a, b):
    n = len(a)
    return [[a[i] * b[j] - b[i] * a[j] for j in range(n)] for i in range(n)]
def Ad(M, W): return matmul(matmul(M, W), transpose(M))
def norm2(W): return mp.sqrt(mp.fsum(x * x for row in W for x in row) / 2)


def kappa(W, Z):
    n = len(W); d = n - 2
    def GM(M):   # G*M, G gram matrix
        return [scal(-2, M[i]) for i in range(d)] + [M[d + 1], M[d]]
    A, C = GM(W), GM(Z)
    # (1/2) tr(W^T G Z G) = (1/2) sum_{ij} (GW)_{ij} (Z G)_{ij},  (ZG)=-(GZ)^T
    return -mp.fsum(A[i][j] * C[j][i] for i in range(n) for j in range(n)) / 2


def gs_min(vs):
    """|v_1^...^v_k|"""
    out, basis = mp.mpf(1), []
    for v in vs:
        w = v
        for b in basis:
            w = add(w, scal(dot(w, b), b), -1)
        l = mp.sqrt(nn(w)); out *= l
        basis.append(scal(1 / l, w))
    return out


def letter(d, r, avoid=None):
    """a letter with |p-q| and |p-avoid| not small"""
    while True:
        p, q = rand_vec(d), rand_vec(d)
        if nn(add(p, q, -1)) > 0.25 and (avoid is None or nn(add(p, avoid, -1)) > 0.25):
            return Mob(p, q, r * R(0.6, 1.6), rand_orth(d))


def test(d, p, r, nlet, E, w):
    letters = []
    last = None
    for _ in range(nlet):
        g = letter(d, r, last); letters.append(g); last = g.q
    pre = [None] * (nlet + 1); suf = [None] * (nlet + 1)
    for i in range(1, nlet + 1):
        pre[i] = letters[0] if i == 1 else pre[i - 1] * letters[i - 1]
    for i in range(nlet - 1, -1, -1):
        suf[i] = letters[nlet - 1] if i == nlet - 1 else letters[i] * suf[i + 1]
    m = pre[nlet]
    P, Q = m.p, m.q
    # chords: z_j=z_0+a_j, a_j in span(e_1..e_p) (rotated), size w in the last direction
    U = rand_orth(d)
    def frame(k): return U[k]
    r0, r0p = p, min(p, d - p)
    while True:
        z0 = scal(R(0.6, 1.5), J(rand_vec(d)))
        ys_z = [z0]
        for j in range(r0):
            a = [mp.mpf(0)] * d
            for k in range(j + 1):
                a = add(a, scal(R(-1, 1) if k < j else (w if j == r0 - 1 else R(0.4, 1)), frame(k)))
            ys_z.append(add(z0, a))
        ze0 = scal(R(0.6, 1.5), J(rand_vec(d)))
        xs_z = [ze0]
        for j in range(r0p):
            a = [mp.mpf(0)] * d
            for k in range(j + 1):
                a = add(a, scal(R(-1, 1) if k < j else (w if j == r0p - 1 else R(0.4, 1)), frame(p + k)))
            for k in range(p):
                a = add(a, scal(E * R(-1, 1), frame(k)))   # defect of orthogonality
            xs_z.append(add(ze0, a))
        allz = ys_z + xs_z
        if all(0.35 < nn(z) < 30 for z in allz):
            break
    ys = [add(P, J(z)) for z in ys_z]
    xs = [add(Q, J(matvec(transpose(m.O), z))) for z in xs_z]
    E0 = max(abs(dot(add(ys_z[j], z0, -1), add(xs_z[l], ze0, -1))) for j in range(1, r0 + 1) for l in range(1, r0p + 1))
    wl = gs_min([v_(P)] + [v_(y) for y in ys]); wr = gs_min([v_(Q)] + [v_(x) for x in xs])
    res = dict(a=0, low=mp.inf, c=0, b=0)
    cs = [mp.mpf(random.choice((-1, 1))) if j == random.randrange(r0) else R(-1, 1) for j in range(r0)]
    cs[random.randrange(r0)] = mp.mpf(1)
    ct = [R(-1, 1) for _ in range(r0p)]; ct[random.randrange(r0p)] = mp.mpf(1)
    s = [mp.mpf(0)] * (d + 2)
    for c, y in zip(cs, ys[1:]): s = add(s, scal(c, v_(y)))
    st = [mp.mpf(0)] * (d + 2)
    for c, x in zip(ct, xs[1:]): st = add(st, scal(c, v_(x)))
    W0, W0p = wedge(v_(ys[0]), s), wedge(v_(xs[0]), st)
    for i in range(0, nlet):
        Gi = lift(pre[i].inv()) if i else None
        om = Ad(Gi, W0) if i else W0
        n1 = norm2(om)
        res['low'] = min(res['low'], n1 * r ** i / wl)                      # (3.8)
        # Lemma 3.2(c): |B(v(y_i),w1)| = |sum c_j |y0-y^j|^2| <= C r^i |om|/wl
        val = abs(mp.fsum(c * nn(add(ys[0], y, -1)) for c, y in zip(cs, ys[1:])))
        res['c'] = max(res['c'], val * wl / (n1 * r ** i))
        for i2 in range(max(i, 1), nlet + 1):
            omp = Ad(lift(suf[i2]), W0p) if i2 < nlet else W0p
            n2 = norm2(omp)
            if i2 == i:
                k = kappa(om, omp)
            else:
                h = letters[i]
                for t in range(i + 1, i2): h = h * letters[t]
                k = kappa(om, Ad(lift(h), omp))
            res['a'] = max(res['a'], abs(k) * r ** (i2 - i) * wl * wr / ((E0 + r ** nlet) * n1 * n2))   # (a)
            res['low'] = min(res['low'], n2 * r ** (nlet - i2) / wr)
    # Lemma 3.2(b): x^0,x^1 = w(x~0),w(x~1) with a word w of 2 letters
    wd = letter(d, r, last); wd = wd * letter(d, r, wd.q)
    xt = [wd.inv()(xs[0]), wd.inv()(xs[1])]
    # the points x~ have to be away from q_w: true if x^0,x^1 are close to p_w; we only use the exact identity
    lhs = Ad(lift(wd), wedge(v_(xt[0]), v_(xt[1])))
    f = [wd.lam / nn(add(t, wd.q, -1)) for t in xt]
    rhs = wedge(v_(xs[0]), v_(xs[1]))
    res['b'] = max(abs(lhs[i][j] * f[0] * f[1] - rhs[i][j]) for i in range(d + 2) for j in range(d + 2))
    return res


tab = []
for (d, p) in ((5, 2), (7, 2), (8, 3)):
    for r in (mp.mpf('1e-2'), mp.mpf('1e-4'), mp.mpf('1e-7')):
        for nlet in (3, 6):
            for (E, w) in ((mp.mpf('1e-9'), mp.mpf('0.5')), (mp.mpf('1e-9'), mp.mpf('1e-2'))):
                acc = None
                for _ in range(2):
                    q = test(d, p, r, nlet, E, w)
                    acc = q if acc is None else dict(a=max(acc['a'], q['a']), low=min(acc['low'], q['low']),
                                                     c=max(acc['c'], q['c']), b=max(acc['b'], q['b']))
                tab.append(acc)
                print(f"d={d} p={p} r={mp.nstr(r,2)} letters={nlet} E=1e-9 w={mp.nstr(w,2)}:"
                      f" C(3.2a)={mp.nstr(acc['a'],4)}  c(3.8)={mp.nstr(acc['low'],4)}"
                      f"  C(3.2c)={mp.nstr(acc['c'],4)}  err(b)={mp.nstr(acc['b'],2)}")
                sys.stdout.flush()
print("max C(3.2a) =", mp.nstr(max(t['a'] for t in tab), 5), " min c(3.8) =", mp.nstr(min(t['low'] for t in tab), 5),
      " max C(3.2c) =", mp.nstr(max(t['c'] for t in tab), 5))

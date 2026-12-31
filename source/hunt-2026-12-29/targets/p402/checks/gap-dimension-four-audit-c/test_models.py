"""T4/T5: model windows without cancellation.

Model A (u free, v pure):  S = R^2 x {0}  (a 2-sphere), C = {0} x unit circle, linked with S and orthogonal to it.
   m = l k, l = word of S-letters, k = word of C-letters, y_u in S, x_v in C.
   Lemma 5.4 predicts: <a,O_m b>=0, V(m)=T_pS, N=(TS)^perp (type N on [u,c]),
   the lines n(q_l,RR) lie in P=(T_{q_l}S)^perp and spread.
Model B (u pure, v free): m = l k with l = C-letters, k = S-letters (Lemma 5.4'): W=T_qS, N = TS (type T).
Model C: all letters S-letters: no orthogonality (good window).
Model D: two planes S=<e1,e2>, S'=<e3,e4>: orthogonality only near special points.
"""
from geom import *
from test_transport import orbit, planes_along

I4 = mp.eye(4)


def block(theta, phi, f1=1, f2=1):
    A = mp.matrix(4, 4)
    c, s = mp.cos(theta), mp.sin(theta)
    A[0, 0], A[0, 1], A[1, 0], A[1, 1] = c, -s * f1, s, c * f1
    c, s = mp.cos(phi), mp.sin(phi)
    A[2, 2], A[2, 3], A[3, 2], A[3, 3] = c, -s * f2, s, c * f2
    return A


def S_letter(p, q, lam):
    """preserves R^2 x 0"""
    return G(vec([p[0], p[1], 0, 0]), vec([q[0], q[1], 0, 0]), lam, block(rnd.uniform(0, 6), rnd.uniform(0, 6)))


c0 = vec([0, 0, mp.mpf(3) / 5, mp.mpf(4) / 5])
KAP = G(c0, c0, 1, I4)
# KAP maps the unit circle C={0}x S^1 to a line: direction = tangent of C at c0
tC = vec([0, 0, -mp.mpf(4) / 5, mp.mpf(3) / 5])


def on_line(s):
    # points kappa(C): kappa(-c0) + s tC
    return KAP(-1 * c0) + s * tC


def C_letter(sp, sq, lam):
    """preserves C: kappa o h o kappa with h preserving the line"""
    # orthogonal matrix preserving tC: random rotation of tC^perp
    B_ = comp([tC])
    M = orth([rvec(1, 3) for _ in range(3)])
    O = tC * tC.T * rnd.choice([1, -1])
    for i in range(3):
        for j in range(3):
            O += M[i][j] * (B_[i] * B_[j].T)
    h = G(on_line(sp), on_line(sq), lam, O)
    return mul(mul(KAP, h), KAP)


def TC(x):
    """tangent line of C at x in C (x=(0,0,c,s))"""
    return vec([0, 0, -x[3], x[2]])


def dot_n(a, b):
    return abs(dot(a, b)) / (nrm(a) * nrm(b))


E = [vec([1 if i == j else 0 for i in range(4)]) for j in range(4)]
TS = [E[0], E[1]]
TSp = [E[2], E[3]]


def words(lets, n):
    return [lets[rnd.randrange(len(lets))] for _ in range(n)]


if __name__ == "__main__":
    lam = mp.mpf("1e-3")
    SL = [S_letter(p, q, lam) for p, q in (((1.0, 0.2), (-0.3, 0.9)), ((-0.9, -0.5), (0.2, -0.9)), ((0.1, 0.35), (-1.2, 0.3)))]
    CL = [C_letter(sp, sq, lam) for sp, sq in ((0.0, 1.0), (-1.1, 0.45), (2.2, -0.5))]
    # checks: letters preserve S and C
    x = vec([0.3, -0.7, 0, 0])
    y = vec([0, 0, mp.cos(1), mp.sin(1)])
    print("S-letters preserve S:", mp.nstr(max(abs(g(x)[2]) + abs(g(x)[3]) for g in SL), 3),
          " C-letters preserve C:", mp.nstr(max(abs(g(y)[0]) + abs(g(y)[1]) + abs(nrm(g(y)) - 1) for g in CL), 3))

    print("== Model A: l in S-letters, k in C-letters ==")
    wl, wk = words(SL, 5), words(CL, 5)
    l, k = prod(wl), prod(wk)
    m = mul(l, k)
    ys = [vec([rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0, 0]) for _ in range(6)]
    ys = [y for y in ys if nrm(y - m.p) > 0.3]
    Rs = [prod(words(CL, 8)).p for _ in range(8)]
    Rs = [x for x in Rs if nrm(x - m.q) > 0.2]
    aa = [J(y - m.p) - J(ys[0] - m.p) for y in ys[1:]]
    bb = [J(x - m.q) - J(Rs[0] - m.q) for x in Rs[1:] if nrm(x - Rs[0]) > 0.05]
    worst = max(dot_n(a, m.O * b) for a in aa for b in bb)
    print("  #a,#b =", len(aa), len(bb), " max |<a,O_m b>|/|a||b| =", mp.nstr(worst, 3), " (r^5 =", mp.nstr(lam ** 5, 2), ")")
    print("  distance V=span(a) to T_pS:", mp.nstr(dsub(aa[:2], TS, 4), 3))
    # spreading lines n(q_l, RR)
    ns = []
    for _ in range(6):
        kk = prod(words(CL, 5))
        r1, r2 = prod(words(CL, 6)).p, prod(words(CL, 6)).p
        if nrm(r1 - r2) < 0.05 or nrm(r1 - kk.q) < .2 or nrm(r2 - kk.q) < .2:
            continue
        t = kk.O * (J(r1 - kk.q) - J(r2 - kk.q))
        n_ = Rf(kk(r1) - l.q) * t
        ns.append(n_ / nrm(n_))
    print("  lines n(q_l,RR): max component in T_{q_l}S:", mp.nstr(max(mp.sqrt(n_[0] ** 2 + n_[1] ** 2) for n_ in ns), 3))
    print("  their angles in P=(TS)^perp (degrees):", [mp.nstr(mp.degrees(mp.atan2(n_[3], n_[2])) % 180, 6) for n_ in ns])
    # type: along the S-part, N has value (T_{y_i}S)^perp at y_i
    w = wl + wk + words(CL, 6)
    yy, xx = orbit(w, ys[0])
    vals = planes_along(w, yy, 5, TSp, 0, 9)
    print("  N transported: d(N_i,(T_{y_i}S)^perp), i=0..4:", mp.nstr(max(dsub(vals[i], TSp, 4) for i in range(0, 5)), 3))
    # at y_i in C, i>5: value of N contains the tangent of C (t_v in N)
    out = []
    for i in range(6, 10):
        yi = yy[i]
        t = TC(yi)
        P = proj(vals[i], 4)
        out.append(nrm(t - P * t) / nrm(t))
    print("  after the change: dist(T_{y_i}C, N_i), i=6..9:", [mp.nstr(o, 3) for o in out])

    print("== Model B: l in C-letters, k in S-letters ==")
    wl, wk = words(CL, 5), words(SL, 5)
    l, k = prod(wl), prod(wk)
    m = mul(l, k)
    ys = [vec([0, 0, mp.cos(t), mp.sin(t)]) for t in (0.3, 1.1, 2.0, 3.0, 4.1, 5.2)]
    ys = [y for y in ys if nrm(y - m.p) > 0.3]
    Rs = [vec([rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0, 0]) for _ in range(6)]
    Rs = [x for x in Rs if nrm(x - m.q) > 0.3]
    aa = [J(y - m.p) - J(ys[0] - m.p) for y in ys[1:]]
    bb = [J(x - m.q) - J(Rs[0] - m.q) for x in Rs[1:]]
    print("  max |<a,O_m b>|/|a||b| =", mp.nstr(max(dot_n(a, m.O * b) for a in aa for b in bb), 3))
    w = wl + wk + words(SL, 6)
    yy, xx = orbit(w, ys[0])
    vals = planes_along(w, yy, 10, TS, 0, 10)
    print("  N (value T_qS at y_v): d(N_i,T_{y_i}S), i=6..10:", mp.nstr(max(dsub(vals[i], TS, 4) for i in range(6, 11)), 3))
    out = []
    for i in range(0, 5):
        t = TC(yy[i])
        P = proj(vals[i], 4)
        out.append(nrm(P * t) / nrm(t))
    print("  before the change: |P_{N_i} T_{y_i}C|, i=0..4:", [mp.nstr(o, 3) for o in out])

    print("== Model C: only S-letters ==")
    m = prod(words(SL, 10))
    ys = [vec([rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0, 0]) for _ in range(5)]
    aa = [J(y - m.p) - J(ys[0] - m.p) for y in ys[1:]]
    bb = [J(x - m.q) - J(ys[0] - m.q) for x in ys[1:]]
    print("  min over a of max over b of |cos(a,O_m b)| =", mp.nstr(min(max(dot_n(a, m.O * b) for b in bb) for a in aa), 3))

    print("== Model D: y in S=<e1,e2>, x in S'=<e3,e4>: |P_{TS} R_{x-y}T_xS'| for random x,y ==")
    vals = []
    for _ in range(2000):
        y = vec([rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0, 0])
        x = vec([0, 0, rnd.uniform(-1, 1), rnd.uniform(-1, 1)])
        R = Rf(x - y)
        M = mp.matrix(2, 2)
        for a in range(2):
            for b in range(2):
                M[a, b] = R[a, 2 + b]
        vals.append(float(mp.sqrt(sum(M[a, b] ** 2 for a in range(2) for b in range(2)))))
    vals.sort()
    print("  quantiles 0.1%,1%,10%,50%:", [f"{vals[int(len(vals) * q)]:.3f}" for q in (0.001, 0.01, 0.1, 0.5)],
          " exact: 2|x||y|/(|x|^2+|y|^2)")

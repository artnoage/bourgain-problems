"""High-precision test (mpmath) of the identities in Section 2 of NOTE-SPHERES-OF-HALF-DIMENSION.md along a whole chain
   b = b1 c_1 ... c_L b3, L = d+3, d = 1..5, and of the matrix used in the second derivation of Step 3.
   No part of a proof.   Independent of the author's script (own composition by point images)."""
import mpmath as mp, random, sys
mp.mp.dps = 420
random.seed(20261230)
R = mp.mpf

def dot(a, b): return mp.fsum(x*y for x, y in zip(a, b))
def sub(a, b): return [x-y for x, y in zip(a, b)]
def add(a, b): return [x+y for x, y in zip(a, b)]
def sc(t, a): return [t*x for x in a]
def nrm2(a): return dot(a, a)
def J(v):
    n = nrm2(v); return [x/n for x in v]
def matvec(O, v): return [dot(row, v) for row in O]
def matmul(A, B):
    Bt = list(zip(*B)); return [[dot(r, c) for c in Bt] for r in A]
def transpose(A): return [list(c) for c in zip(*A)]
def refl(v):
    n = nrm2(v); d = len(v)
    return [[(1 if i == j else 0)-2*v[i]*v[j]/n for j in range(d)] for i in range(d)]
def rnd_vec(d, s=1): return [R(random.uniform(-s, s)) for _ in range(d)]
def rnd_orth(d, k=None):
    # product of k random reflections: both orientations occur
    if k is None: k = random.randint(0, d+1)
    O = [[R(1 if i == j else 0) for j in range(d)] for i in range(d)]
    for _ in range(k): O = matmul(refl(rnd_vec(d)), O)
    return O

class Mob:
    """x -> p + lam*O*J(x-q)."""
    def __init__(s, p, q, lam, O): s.p, s.q, s.lam, s.O = p, q, lam, O
    def __call__(s, x): return add(s.p, sc(s.lam, matvec(s.O, J(sub(x, s.q)))))
    def inv(s): return Mob(s.q, s.p, s.lam, transpose(s.O))
    def der(s, x): return s.lam/nrm2(sub(x, s.q))

def compose_by_images(g, h):
    """product g h determined only from images of points: p = g(h(inf)), q = h^-1(g^-1(inf)), lam and O from
       differences of images (does not use formula (1.2))."""
    d = len(g.p)
    p = g(h.p); q = h.inv()(g.inv().p)
    # images of q+e_i: p + lam O e_i
    cols = []
    for i in range(d):
        x = list(q); x[i] = x[i]+1
        y = g(h(x)); cols.append(sub(y, p))
    lam = mp.sqrt(nrm2(cols[0]))
    O = transpose([sc(1/lam, c) for c in cols])
    return Mob(p, q, lam, O)

def vec(x): return list(x)+[nrm2(x), R(1)]
def B(a, b):
    d = len(a)-2
    return a[d]*b[d+1]+a[d+1]*b[d]-2*dot(a[:d], b[:d])
def lin(g):
    """linear map g~ : columns from the elementary maps (translation, similarity, J, translation), [E,(1.3)]"""
    d = len(g.p); n = d+2
    I = [[R(1 if i == j else 0) for j in range(n)] for i in range(n)]
    def trans(b):   # (x,s,t)->(x+tb, s+2<x,b>+t|b|^2, t)
        M = [row[:] for row in I]
        for i in range(d): M[i][d+1] = b[i]; M[d][i] = 2*b[i]
        M[d][d+1] = nrm2(b); return M
    Jm = [row[:] for row in I]; Jm[d][d] = R(0); Jm[d+1][d+1] = R(0); Jm[d][d+1] = R(1); Jm[d+1][d] = R(1)
    S = [[R(0)]*n for _ in range(n)]
    for i in range(d):
        for j in range(d): S[i][j] = g.O[i][j]
    S[d][d] = g.lam; S[d+1][d+1] = 1/g.lam
    return matmul(trans(g.p), matmul(S, matmul(Jm, trans(sc(-1, g.q)))))
def matinv(A): 
    M = mp.matrix(A)**-1
    return [[M[i, j] for j in range(M.cols)] for i in range(M.rows)]

def rnd_far(points, d, sep):
    while True:
        x = rnd_vec(d)
        if all(mp.sqrt(nrm2(sub(x, y))) >= sep for y in points): return x

def run(d, rho, vs, verbose=False):
    L = d+3          # the identities hold for every scale vs; vs = rho^a is used in the proof only for sizes
    tau = rho**6
    sep = R('0.35')
    # choose p,q of all letters such that neighbouring p's and q's are separated (as in (2.1), (2.3))
    b1 = Mob(rnd_vec(d), rnd_vec(d), rho**2*R(random.uniform(.5, 2)), rnd_orth(d))
    c = {}
    prevq = [b1.q]
    for i in range(1, L+1):
        p0 = rnd_far(prevq, d, sep); p1 = rnd_far(prevq+[p0], d, sep)
        q0 = rnd_vec(d); q1 = rnd_far([q0], d, sep)
        c[i, 0] = Mob(p0, q0, vs*R(random.uniform(.5, 2)), rnd_orth(d))
        c[i, 1] = Mob(p1, q1, vs*R(random.uniform(.5, 2)), rnd_orth(d))
        prevq = [q0, q1]
    t3 = tau*rho**-2*vs**-L
    b3 = Mob(rnd_far(prevq, d, sep), rnd_vec(d), t3*R(random.uniform(.5, 2)), rnd_orth(d))
    M = compose_by_images
    err = {}
    def upd(k, v): err[k] = max(err.get(k, R(0)), abs(v))
    # words g_{i,j}, h_i'
    g = {(0, 0): b1}
    for i in range(1, L+1):
        for j in range(0, i): g[i, j] = M(g[i-1, j], c[i, 0])
        g[i, i] = M(g[i-1, 0], c[i, 1])
    tail = {L: b3}                       # tail[i] = c_{i+1}^0 ... c_L^0 b3
    for i in range(L-1, -1, -1): tail[i] = M(c[i+1, 0], tail[i+1])
    hp = {i: M(c[i+1, 1], tail[i+1]) for i in range(L)}
    k_ = {L-1: c[L, 0]}
    for i in range(L-2, -1, -1): k_[i] = M(c[i+1, 0], k_[i+1])
    # (1.2): lam, |p_h-q_g|^2 = lam_g lam_h/lam_gh ; O
    for (i, j), G in g.items():
        if i < L and j <= i:
            h = hp[i]; gh = M(G, h); e = sub(h.p, G.q)
            upd('(1.2) lambda', gh.lam*nrm2(e)/(G.lam*h.lam)-1)
            OO = matmul(G.O, matmul(refl(e), h.O))
            upd('(1.2) O', max(abs(OO[r][s]-gh.O[r][s]) for r in range(d) for s in range(d)))
            upd('(1.2) |p_gh-p_g|', mp.sqrt(nrm2(sub(gh.p, G.p)))*mp.sqrt(nrm2(e))/G.lam-1)
            upd('(1.2) |q_gh-q_h|', mp.sqrt(nrm2(sub(gh.q, h.q)))*mp.sqrt(nrm2(e))/h.lam-1)
    F = {(i, j): g[i, j].lam/(rho**2*vs**i) for (i, j) in g}
    w = {(i, j): sc(1/F[i, j], vec(g[i, j].q)) for (i, j) in g}
    for i in range(L):
        ci = c[i+1, 0]; Cinv = matinv(lin(ci))
        for j in range(i+1):
            r = matvec(Cinv, w[i, j]); r = sc(vs, r)
            upd('(2.5)', mp.sqrt(nrm2(sub(r, w[i+1, j]))/nrm2(w[i+1, j])))
        u = hp[i].p; z = ci.inv()(u); der = ci.lam/nrm2(sub(u, ci.p))
        for j in range(i+1):
            lhs = B(vec(z), w[i+1, j])
            r1 = vs*der*nrm2(sub(u, g[i, j].q))/F[i, j]
            gh = M(g[i, j], hp[i])
            r2 = vs*der*rho**2*vs**i*hp[i].lam/gh.lam      # exact form of G_i(h_i')(1+O(rho))
            upd('B(v(z),w_{i+1,j})', lhs/r1-1); upd('same, by lambda of the word', lhs/r2-1)
    # second derivation: matrix 1/lambda(g_j h^(i)), h^(i) = k_i^{-1} h_i'
    H = {i: M(k_[i].inv(), hp[i]) for i in range(L)}
    Mx = mp.matrix(L, L+1)
    for i in range(L):
        for j in range(L+1):
            Mx[i, j] = 1/M(g[L, j], H[i]).lam
            ex = B(vec(H[i].p), vec(g[L, j].q))/(g[L, j].lam*H[i].lam)
            upd('1/lam(gh)=B(v(p_h),v(q_g))/(lam_g lam_h)', Mx[i, j]/ex-1)
            if j <= i:
                upd('g_j h^(i) = g_{i,j} h_i\'', Mx[i, j]*M(g[i, j], hp[i]).lam-1)
    # rank <= d+2: normalise rows and columns, singular values
    N = mp.matrix(L, L+1)
    lamref = M(g[L, 0], b3).lam
    for i in range(L):
        for j in range(L+1): N[i, j] = Mx[i, j]*lamref*vs**(2*(j-i))
    sv = sorted([abs(x) for x in mp.svd_r(N, compute_uv=False)], reverse=True)
    if verbose:
        print("  sizes 1/lambda * lambda_ref (rows i=0..L-1, columns j=0..L), log_vs:")
        for i in range(L):
            print("   ", [mp.nstr(mp.log(Mx[i, j]*lamref)/mp.log(vs), 3) for j in range(L+1)])
    return err, sv

for d in range(1, 6):
    tot = {}
    svr = []
    for rep in range(6):
        err, sv = run(d, R(10)**(-30), R(10)**(-random.choice([2, 4, 6])), verbose=(rep == 0 and d == 2))
        for k in err: tot[k] = max(tot.get(k, 0), err[k])
        svr.append((sv[d+1]/sv[0], sv[d+2]/sv[0]))
    print("d =", d, " L =", d+3)
    for k in tot: print("   %-46s %s" % (k, mp.nstr(tot[k], 3)))
    print("   sing. values: smallest s_{d+2}/s_1 =", mp.nstr(min(x[0] for x in svr), 3), "  largest s_{d+3}/s_1 =", mp.nstr(max(x[1] for x in svr), 3))

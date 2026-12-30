"""
Exact test (Gaussian rationals, no rounding) of the algebraic identities behind the two perturbative schemes:
  [M, (2.10)]  j + dU/dt = (j-J_0) + J_{K+1} + sum_j (F_j + G_j)
  [G, (6.11)]  d/dt (N_I + sum U_j) = J_{K+1} + (J-J_1) + sum_j (F_j+G_j) + E_0
and of: antisymmetry under the swap, absence of resonant monomials, locality of J_{j+1}, norm bounds.
The modes are an exact rational orthogonal matrix (Cayley transform), the energies random rationals,
the amplitudes, the boundary terms e_i and lambda random (Gaussian) rationals.
"""
import random, sys, itertools
from fractions import Fraction as Fr

class Q:
    __slots__ = ("r", "i")
    def __init__(s, r=0, i=0):
        s.r = r if isinstance(r, Fr) else Fr(r); s.i = i if isinstance(i, Fr) else Fr(i)
    def __add__(s, o):
        o = q(o); return Q(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __sub__(s, o):
        o = q(o); return Q(s.r - o.r, s.i - o.i)
    def __neg__(s): return Q(-s.r, -s.i)
    def __mul__(s, o):
        o = q(o); return Q(s.r*o.r - s.i*o.i, s.r*o.i + s.i*o.r)
    __rmul__ = __mul__
    def conj(s): return Q(s.r, -s.i)
    def zero(s): return s.r == 0 and s.i == 0
    def __eq__(s, o): o = q(o); return s.r == o.r and s.i == o.i
    def abs1(s): return abs(s.r) + abs(s.i)          # l1 modulus; equals |.| for purely real or purely imaginary numbers
    def __repr__(s): return f"({s.r}+{s.i}i)"
def q(x): return x if isinstance(x, Q) else Q(x)
I = Q(0, 1); MI = Q(0, -1)

# ---------- polynomials: dict {(alpha,beta): Q}
def padd(A, B, c=Q(1)):
    R = dict(A)
    for k, v in B.items():
        w = R.get(k); w = v*c if w is None else w + v*c
        if w.zero(): R.pop(k, None)
        else: R[k] = w
    return R
def pscale(A, c): return {k: v*c for k, v in A.items() if not (v*c).zero()}
def pmul(A, B):
    R = {}
    for (a, b), v in A.items():
        for (c, d), w in B.items():
            k = (tuple(x+y for x, y in zip(a, c)), tuple(x+y for x, y in zip(b, d)))
            z = R.get(k); R[k] = v*w if z is None else z + v*w
    return {k: v for k, v in R.items() if not v.zero()}
def swap(A): return {(b, a): v for (a, b), v in A.items()}
def norm1(A): return sum((v.abs1() for v in A.values()), Fr(0))
def da(A, i):
    R = {}
    for (a, b), v in A.items():
        if a[i]:
            aa = list(a); aa[i] -= 1; k = (tuple(aa), b); R[k] = R.get(k, Q(0)) + v*a[i]
    return R
def db(A, i):
    R = {}
    for (a, b), v in A.items():
        if b[i]:
            bb = list(b); bb[i] -= 1; k = (a, tuple(bb)); R[k] = R.get(k, Q(0)) + v*b[i]
    return R
def ev(A, z):
    n = len(z); zb = [w.conj() for w in z]
    P = [[Q(1)] for _ in range(n)]; Pb = [[Q(1)] for _ in range(n)]
    def pw(T, w, i, e):
        while len(T[i]) <= e: T[i].append(T[i][-1]*w[i])
        return T[i][e]
    s = Q(0)
    for (a, b), v in A.items():
        t = v
        for i in range(n):
            if a[i]: t = t*pw(P, z, i, a[i])
            if b[i]: t = t*pw(Pb, zb, i, b[i])
        s = s + t
    return s

def rat(rng, d=7, m=9):
    return Fr(rng.choice([-1, 1])*rng.randint(1, m), rng.randint(1, d))     # never 0, so no accidental vanishing
def orth(n, rng):
    # Cayley transform (1-A)^{-1}(1+A), A antisymmetric rational
    A = [[Fr(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            A[i][j] = Fr(rng.randint(-3, 3), rng.randint(1, 4)); A[j][i] = -A[i][j]
    M = [[(1 if i == j else 0) - A[i][j] for j in range(n)] + [(1 if i == j else 0) + A[i][j] for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        f = M[c][c]; M[c] = [x/f for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f*y for x, y in zip(M[r], M[c])]
    O = [row[n:] for row in M]
    for i in range(n):
        for j in range(n):
            assert sum(O[i][k]*O[j][k] for k in range(n)) == (1 if i == j else 0)
    return O           # O[i][y] = phi_i(y)

def lin(n, coeffs):    # linear form sum c_i a_i
    R = {}
    for i, c in enumerate(coeffs):
        if c != 0:
            e = [0]*n; e[i] = 1; R[(tuple(e), (0,)*n)] = Q(c)
    return R

def h_restricted(n, phi, i, p, allowed):
    """sum over y of phi_i(y) |u|^{2p} u, all 2p+1 modes in 'allowed'."""
    R = {}
    for y in range(n):
        if phi[i][y] == 0: continue
        u = lin(n, [phi[l][y] if l in allowed else 0 for l in range(n)])
        ub = swap(u); t = u
        for _ in range(p): t = pmul(pmul(t, u), ub)
        R = padd(R, t, Q(phi[i][y]))
    return R

def scheme_bond(n, p, K, rng, seed, sabotage=None):
    phi = orth(n, rng)
    while True:
        E = [Fr(rng.randint(-10**6, 10**6), 10**5) for _ in range(n)]
        if len(set(E)) == n: break
    lam = Fr(rng.randint(1, 9), rng.randint(1, 9))*rng.choice([-1, 1])
    a = [Q(rat(rng), rat(rng)) for _ in range(n)]
    e = [Q(rat(rng), rat(rng)) for _ in range(n)]
    # nested sets N_0 in N_1 in ...
    order = list(range(n)); rng.shuffle(order)
    sizes = [min(n, 2 + j) for j in range(K+2)]
    N = [set(order[:s]) for s in sizes]
    b, x = 0, 1
    # full current and near part, (2.7)
    def current(idx):
        R = {}
        for i in idx:
            for l in idx:
                c = phi[i][b]*phi[l][x] - phi[l][b]*phi[i][x]
                if c != 0:
                    al = [0]*n; be = [0]*n; al[l] = 1; be[i] = 1
                    k = (tuple(al), tuple(be)); R[k] = R.get(k, Q(0)) + MI*Q(c)
        return {k: v for k, v in R.items() if not v.zero()}
    jfull = current(range(n)); J0 = current(N[0])
    u = [sum((a[i]*phi[i][y] for i in range(n)), Q(0)) for y in range(n)]
    zz = u[b].conj()*u[x]; assert ev(jfull, a) == Q(2*zz.i)
    allm = set(range(n))
    hfull = [h_restricted(n, phi, i, p, allm) for i in range(n)]
    hv = [ev(h, a) for h in hfull]
    for i in range(n):         # h_i as polynomial = sum phi_i |u|^{2p} u
        s = Q(0)
        for y in range(n):
            m2 = (u[y]*u[y].conj()); t = u[y]
            for _ in range(p): t = t*m2
            s = s + t*phi[i][y]
        assert s == hv[i]
    adot = [MI*(a[i]*E[i] + hv[i]*lam + e[i]) for i in range(n)]
    f = lambda al, be: sum(((x_-y_)*E_ for x_, y_, E_ in zip(al, be, E)), Fr(0))
    J = [J0]; U = []; rest = Q(0); checks = 0
    for j in range(K+1):
        Jj = J[j]
        assert swap(Jj) == pscale(Jj, Q(-1)), "antisymmetry"
        assert all(al != be for (al, be) in Jj), "resonant monomial"
        for (al, be) in Jj:
            assert sum(al) == sum(be) == p*j+1
            assert all(i in N[j] for i in range(n) if al[i] + be[i] > 0), "locality"
        Uj = {}
        for (al, be), v in Jj.items():
            w = f(al, be); assert w != 0
            Uj[(al, be)] = MI*v*Q(1/w)
        if sabotage == "sign" and j == K: Uj = pscale(Uj, Q(-1))
        assert sabotage or swap(Uj) == Uj
        U.append(Uj)
        Jn = {}
        for i in N[j]:
            hi = h_restricted(n, phi, i, p, N[j+1])
            d1, d2 = da(Uj, i), db(Uj, i)
            Jn = padd(Jn, padd(pmul(d1, hi), pmul(d2, swap(hi)), Q(-1)), MI*Q(lam))
            dh = ev(padd(hfull[i], hi, Q(-1)), a)
            v1, v2 = ev(d1, a), ev(d2, a)
            rest = rest + MI*Q(lam)*(v1*dh - v2*dh.conj()) + MI*(v1*e[i] - v2*e[i].conj())
        J.append(Jn); checks += len(Jn)
        # norm bound (2.9), all coefficients purely imaginary or real, so abs1 = modulus
        assert norm1(Jn) <= 2*(p*j+1)*abs(lam)*Fr(n)**(p+1)*norm1(Uj)
    Udot = Q(0)
    for Uj in U:
        for i in range(n):
            Udot = Udot + ev(da(Uj, i), a)*adot[i] + ev(db(Uj, i), a)*adot[i].conj()
    lhs = ev(jfull, a) + Udot
    rhs = ev(jfull, a) - ev(J0, a) + ev(J[K+1], a) + rest
    return lhs == rhs, checks

def scheme_set(n, p, K, rng, sabotage=None, r=1):
    """[G, Lemma 8] with random centres in a small part of Z^2 and an inner set."""
    phi = orth(n, rng)
    E = [Fr(rng.randint(-10**6, 10**6), 10**5) for _ in range(n)]; assert len(set(E)) == n
    lam = Fr(rng.randint(1, 9), rng.randint(1, 9))*rng.choice([-1, 1])
    a = [Q(rat(rng), rat(rng)) for _ in range(n)]; e = [Q(rat(rng), rat(rng)) for _ in range(n)]
    cen = [(rng.randint(-3, 3), rng.randint(-2, 2)) for _ in range(n)]
    Iset = {(s, t) for s in range(-9, 1) for t in range(-9, 10)}       # half plane piece; the boundary is the line s = 1 (and far lines)
    if all(c in Iset for c in cen) or not any(c in Iset for c in cen): return None, 0
    dI = {(s+u, t+v) for (s, t) in Iset for u in (-1, 0, 1) for v in (-1, 0, 1)} - Iset
    dist = lambda x, y: max(abs(x[0]-y[0]), abs(x[1]-y[1]))
    supp = lambda al, be: [i for i in range(n) if al[i] + be[i] > 0]
    local = lambda al, be, j: any(all(dist(cen[i], b) < 2*j*r for i in supp(al, be)) for b in dI)
    inI = [c in Iset for c in cen]
    allm = set(range(n))
    hfull = [h_restricted(n, phi, i, p, allm) for i in range(n)]
    hv = [ev(h, a) for h in hfull]
    adot = [MI*(a[i]*E[i] + hv[i]*lam + e[i]) for i in range(n)]
    # J of (6.4)
    Jfull = {}
    for y in range(n):
        u = lin(n, [phi[l][y] for l in range(n)]); ub = swap(u)
        uI = lin(n, [phi[l][y] if inI[l] else 0 for l in range(n)]); uO = padd(u, uI, Q(-1))
        t = {((0,)*n, (0,)*n): Q(1)}
        for _ in range(p): t = pmul(pmul(t, u), ub)
        Jfull = padd(Jfull, pmul(t, padd(pmul(swap(uI), uO), pmul(uI, swap(uO)), Q(-1))), MI*Q(lam))
    E0 = sum((Q(2*(a[i].conj()*e[i]).i) for i in range(n) if inI[i]), Q(0))
    Ndot = sum((Q(2*(a[i].conj()*adot[i]).r) for i in range(n) if inI[i]), Q(0))
    assert Ndot == ev(Jfull, a) + E0, "(6.4)"
    J1 = {k: v for k, v in Jfull.items() if local(k[0], k[1], 1)}
    J = [None, J1]; U = [None]; rest = Q(0); mon = 0
    hdot = []
    for i in range(n):
        near = {l for l in range(n) if dist(cen[l], cen[i]) < 2*r}
        hdot.append(h_restricted(n, phi, i, p, near))
    for j in range(1, K+1):
        Jj = J[j]
        assert swap(Jj) == pscale(Jj, Q(-1)); assert all(al != be for (al, be) in Jj)
        assert all(local(al, be, j) for (al, be) in Jj), "locality"
        Uj = {}
        for (al, be), v in Jj.items():
            w = sum(((x_-y_)*E_ for x_, y_, E_ in zip(al, be, E)), Fr(0)); assert w != 0
            Uj[(al, be)] = MI*v*Q(1/w)
        if sabotage == "sign" and j == K: Uj = pscale(Uj, Q(-1))
        U.append(Uj); Jn = {}
        for i in range(n):
            d1, d2 = da(Uj, i), db(Uj, i)
            if not d1 and not d2: continue
            Jn = padd(Jn, padd(pmul(d1, hdot[i]), pmul(d2, swap(hdot[i])), Q(-1)), MI*Q(lam))
            dh = ev(padd(hfull[i], hdot[i], Q(-1)), a); v1, v2 = ev(d1, a), ev(d2, a)
            rest = rest + MI*Q(lam)*(v1*dh - v2*dh.conj()) + MI*(v1*e[i] - v2*e[i].conj())
        J.append(Jn); mon += len(Jn)
        assert norm1(Jn) <= 2*(p*j+1)*abs(lam)*Fr(n)**(p+1)*norm1(Uj)
    assert all(local(al, be, K+1) for (al, be) in J[K+1])
    Udot = Q(0)
    for Uj in U[1:]:
        for i in range(n): Udot = Udot + ev(da(Uj, i), a)*adot[i] + ev(db(Uj, i), a)*adot[i].conj()
    if any(len(z) == 0 for z in J[1:]): return None, 0      # vacuous case, do not count
    lhs = Ndot + Udot
    rhs = ev(J[K+1], a) + ev(Jfull, a) - ev(J1, a) + rest + E0
    return lhs == rhs, mon

if __name__ == "__main__":
    rng = random.Random(20261230)
    print("bond scheme [M, (2.10)]: (n,p,K) -> exact equality, number of monomials in J_1..J_{K+1}")
    for (n, p, K, rep) in [(3,1,1,6),(4,1,2,4),(5,1,2,2),(4,1,3,1),(3,2,1,4),(4,2,1,2),(3,2,2,1),(3,3,1,2)]:
        res = []
        while len(res) < rep:
            z = scheme_bond(n, p, K, rng, 0)
            if z[1]: res.append(z)
        print((n, p, K), [r[0] for r in res], [r[1] for r in res]); sys.stdout.flush()
        assert all(r[0] for r in res)
    ctl = [scheme_bond(4,1,2,rng,0,"sign")[0] for _ in range(8)]
    print("negative control (wrong sign of the last U_j), must all be False:", ctl); assert not any(ctl)
    print("inner-set scheme [G, (6.11)]:")
    for (n, p, K, rep) in [(4,1,1,6),(4,1,2,5),(5,1,1,4),(5,1,2,2),(4,2,1,3)]:
        out = []
        while len(out) < rep:
            ok, mon = scheme_set(n, p, K, rng)
            if ok is None: continue
            out.append((ok, mon))
        print((n, p, K), [o[0] for o in out], [o[1] for o in out]); sys.stdout.flush()
        assert all(o[0] for o in out)
    bad = []
    while len(bad) < 8:
        ok, mon = scheme_set(4, 1, 2, rng, "sign")
        if ok is not None and mon: bad.append(ok)
    print("negative control, must all be False:", bad); assert not any(bad)
    print("ALL CHECKS PASSED")

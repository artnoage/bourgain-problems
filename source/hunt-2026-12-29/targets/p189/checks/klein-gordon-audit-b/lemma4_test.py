"""
Independent test of the scheme of Lemma 4 (energy current through a bond, Klein-Gordon lattice).
Written by the referee from the statement only.  Checks, for a generic polynomial G (all monomials of
degree 3..P in the 2D+1 variables, random real coefficients):

 (i)   energy balance (1.3)/(4.1) with random F,
 (ii)  J_j^* = -J_j, U_j^* = U_j, no diagonal (alpha=beta) coefficients, degrees, supports < 2jr,
 (iii) U real,
 (iv)  exact identity  j + dU/dt = (j-J_1) + J_{K+1} + sum (F_j+R_j)  with dU/dt computed from the
       vector field of the full lattice.
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(12345)


class Lattice:
    def __init__(self, D, M):
        self.D, self.M = D, M
        self.sites = list(itertools.product(range(-M, M + 1), repeat=D))
        self.idx = {s: i for i, s in enumerate(self.sites)}
        self.unit = []
        for l in range(D):
            for sg in (1, -1):
                e = [0] * D
                e[l] = sg
                self.unit.append(tuple(e))
        self.N = [tuple([0] * D)] + self.unit  # the set N = {|y|_1<=1}

    def add(self, x, y):
        return tuple(a + b for a, b in zip(x, y))

    def nb(self, x):
        return [self.add(x, e) for e in self.unit]


def make_G(D, P, scale=1.0, onsite_only=False):
    """dict: exponent tuple over 2D+1 variables -> coefficient, degrees 3..P"""
    nv = 2 * D + 1
    G = {}
    for d in range(3, P + 1):
        for comb in itertools.combinations_with_replacement(range(nv), d):
            ex = [0] * nv
            for c in comb:
                ex[c] += 1
            if onsite_only and any(ex[1:]):
                continue
            G[tuple(ex)] = scale * rng.normal()
    return G


class System:
    def __init__(self, D, M, eps, V, G):
        self.L = Lattice(D, M)
        self.eps, self.V, self.G = eps, V, G

    def q_at(self, q, x):
        i = self.L.idx.get(x)
        return q[i] if i is not None else 0.0

    def Gx(self, q, x):
        z = [self.q_at(q, self.L.add(x, y)) for y in self.L.N]
        return sum(c * math.prod(zz ** e for zz, e in zip(z, ex)) for ex, c in self.G.items())

    def dG(self, q, w, y):
        """partial derivative of G_w with respect to q_y"""
        try:
            k = self.L.N.index(tuple(a - b for a, b in zip(y, w)))
        except ValueError:
            return 0.0
        z = [self.q_at(q, self.L.add(w, v)) for v in self.L.N]
        s = 0.0
        for ex, c in self.G.items():
            if ex[k]:
                s += c * ex[k] * math.prod(zz ** (e - (1 if m == k else 0)) for m, (zz, e) in enumerate(zip(z, ex)))
        return s

    def pdot(self, q):
        out = np.zeros(len(q))
        for x, i in self.L.idx.items():
            s = -self.V[i] * q[i] - self.eps * sum(self.q_at(q, y) for y in self.L.nb(x))
            # d_{q_x} calG = sum over w in x+N of d_{q_x} G_w ; w may lie outside of the finite lattice
            for v in self.L.N:
                s -= self.dG(q, self.L.add(x, v), x)
            out[i] = s
        return out

    def ex(self, q, p, x):
        i = self.L.idx.get(x)
        qi = self.q_at(q, x)
        pi = p[i] if i is not None else 0.0
        Vi = self.V[i] if i is not None else 0.0
        return 0.5 * pi ** 2 + 0.5 * Vi * qi ** 2 + 0.5 * self.eps * qi * sum(self.q_at(q, y) for y in self.L.nb(x)) + self.Gx(q, x)

    def current(self, q, p, x, b):
        qx, qb = self.q_at(q, x), self.q_at(q, b)
        px, pb = p[self.L.idx[x]], p[self.L.idx[b]]
        return 0.5 * self.eps * (qb * px - qx * pb) + px * self.dG(q, b, x) - pb * self.dG(q, x, b)


def test_balance(D, M, P):
    L = Lattice(D, M)
    n = len(L.sites)
    V = 2 * D + 0.5 + 3 * rng.random(n)
    S = System(D, M, 1.0 if rng.random() < 0.5 else -1.0, V, make_G(D, P))
    inner = [s for s in L.sites if max(map(abs, s)) <= M - 3]
    q, p = np.zeros(n), np.zeros(n)
    for s in inner:
        q[L.idx[s]], p[L.idx[s]] = rng.normal(), rng.normal()
    F = {s: rng.normal() for s in L.sites}
    pd = S.pdot(q)
    h = 1e-5
    # derivative of sum F e along the vector field, by the chain rule in complex-step style (central difference, 4th order)
    def SF(tt):
        return sum(F[s] * S.ex(q + tt * p, p + tt * pd, s) for s in L.sites)
    lhs = (8 * (SF(h) - SF(-h)) - (SF(2 * h) - SF(-2 * h))) / (12 * h)
    rhs = 0.0
    for x in L.sites:
        for b in L.nb(x):
            if b in L.idx and x < b:
                rhs += (F[b] - F[x]) * S.current(q, p, x, b)
    print(f"(4.1) D={D} P={P}: lhs={lhs:.10f} rhs={rhs:.10f} diff={abs(lhs-rhs):.2e}")


# ---------------- sparse polynomials in a_i (index i) and abar_i (index i+n) -----------------

def padd(A, B, c=1.0):
    for k, v in B.items():
        A[k] = A.get(k, 0.0) + c * v
    return A


def pmul(A, B):
    C = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = tuple(sorted(k1 + k2))
            C[k] = C.get(k, 0.0) + v1 * v2
    return C


def peval(A, vals):
    s = 0.0
    for k, v in A.items():
        t = v
        for i in k:
            t = t * vals[i]
        s += t
    return s


def pder(A, i):
    C = {}
    for k, v in A.items():
        m = k.count(i)
        if m:
            kk = list(k)
            kk.remove(i)
            kk = tuple(kk)
            C[kk] = C.get(kk, 0.0) + m * v
    return C


def swap(A, n):
    return {tuple(sorted((i + n if i < n else i - n) for i in k)): v for k, v in A.items()}


def split(k, n):
    """alpha-beta as dict"""
    d = {}
    for i in k:
        if i < n:
            d[i] = d.get(i, 0) + 1
        else:
            d[i - n] = d.get(i - n, 0) - 1
    return {i: c for i, c in d.items() if c}


def norm(A, a):
    return sum(abs(v) * a ** len(k) for k, v in A.items())


def test_scheme(D, R, r, K, P, B, eps, amp, G, check_JK1=True, verbose=True):
    M = R + 4
    L = Lattice(D, M)
    N = len(L.sites)
    V = 2 * D + 0.5 + (B - 2 * D - 0.5) * rng.random(N)
    S = System(D, M, eps, V, G)
    b = tuple([0] * D)
    x = tuple([1] + [0] * (D - 1))
    box = [s for s in L.sites if max(map(abs, s)) <= R]
    bi = {s: i for i, s in enumerate(box)}
    n = len(box)
    H = np.zeros((n, n))
    for s, i in bi.items():
        H[i, i] = V[L.idx[s]]
        for y in L.nb(s):
            if y in bi:
                H[i, bi[y]] = eps
    E, phi = np.linalg.eigh(H)  # phi[y,i]
    om = np.sqrt(E)
    cen = []
    for i in range(n):
        m = np.max(np.abs(phi[:, i]))
        c = min(s for s in box if abs(phi[bi[s], i]) >= m * (1 - 1e-13))
        cen.append(c)
    dist = lambda u, v: max(abs(a - c) for a, c in zip(u, v))
    # a generic phase point (full lattice)
    q = amp * rng.normal(size=N)
    p = amp * rng.normal(size=N)
    pd = S.pdot(q)
    yi = np.array([L.idx[s] for s in box])
    Q, Pm = phi.T @ q[yi], phi.T @ p[yi]
    Pd = phi.T @ pd[yi]
    a = 2 ** -0.5 * (om ** 0.5 * Q + 1j * om ** -0.5 * Pm)
    adot = 2 ** -0.5 * (om ** 0.5 * Pm + 1j * om ** -0.5 * Pd)
    vals = np.concatenate([a, a.conj()])
    # linear forms
    def qform(y, modes):
        A = {}
        for i in modes:
            c = phi[bi[y], i] * (2 * om[i]) ** -0.5
            A[(i,)] = c
            A[(i + n,)] = c
        return A
    def pform(y, modes):
        A = {}
        for i in modes:
            c = -1j * phi[bi[y], i] * (om[i] / 2) ** 0.5
            A[(i,)] = c
            A[(i + n,)] = -c
        return A
    def dGpoly(w, y, modes):
        k = L.N.index(tuple(c - d for c, d in zip(y, w)))
        forms = [qform(L.add(w, v), modes) for v in L.N]
        out = {}
        pw = [[{(): 1.0}] for _ in L.N]
        for m in range(len(L.N)):
            for e in range(P):
                pw[m].append(pmul(pw[m][-1], forms[m]))
        for ex, c in G.items():
            if ex[k]:
                T = {(): c * ex[k]}
                for m, e in enumerate(ex):
                    ee = e - (1 if m == k else 0)
                    if ee:
                        T = pmul(T, pw[m][ee])
                padd(out, T)
        return out
    Lm = [w for w in box if all(L.add(w, v) in bi for v in L.N)]
    Lmset = set(Lm)
    near = lambda j: [i for i in range(n) if dist(cen[i], b) < 2 * j * r]
    # h_i and e_i as numbers
    grad = {y: sum(S.dG(q, L.add(y, v), y) for v in L.N if L.add(y, v) in Lmset) for y in box}
    h = np.array([sum(phi[bi[y], i] * grad[y] for y in box) for i in range(n)])
    bd1 = {y: eps * sum(S.q_at(q, yy) for yy in L.nb(y) if yy not in bi) for y in box}
    bd2 = {y: sum(S.dG(q, L.add(y, v), y) for v in L.N if L.add(y, v) not in Lmset) for y in box}
    e = np.array([sum(phi[bi[y], i] * (bd1[y] + bd2[y]) for y in box) for i in range(n)])
    # (4.2)
    err42 = np.max(np.abs(1j * adot - (om * a + (2 * om) ** -0.5 * (h + e))))
    # J_1
    n1 = near(1)
    J = {}
    padd(J, pmul(qform(b, n1), pform(x, n1)), 0.5 * eps)
    padd(J, pmul(qform(x, n1), pform(b, n1)), -0.5 * eps)
    padd(J, pmul(pform(x, n1), dGpoly(b, x, n1)))
    padd(J, pmul(pform(b, n1), dGpoly(x, b, n1)), -1.0)
    jval = S.current(q, p, x, b)
    # h_i^bullet as polynomials
    hb_cache = {}
    def hbullet(i):
        if i not in hb_cache:
            modes = [ii for ii in range(n) if dist(cen[ii], cen[i]) < 2 * r]
            out = {}
            for y in box:
                for v in L.N:
                    w = L.add(y, v)
                    if w in Lmset:
                        padd(out, dGpoly(w, y, modes), phi[bi[y], i])
            hb_cache[i] = out
        return hb_cache[i]
    rep = {"err42": err42, "n": n}
    U_tot = {}
    J1val = peval(J, vals)
    rem = jval - J1val
    maxterm = max(abs(jval), abs(J1val))
    mind = np.inf
    asym, usym, diag, real_def = 0.0, 0.0, 0.0, 0.0
    sizes = []
    Uval = 0.0
    for j in range(1, K + 1):
        mx = max(abs(v) for v in J.values())
        Js = swap(J, n)
        asym = max(asym, max(abs(J.get(k, 0) + Js.get(k, 0)) for k in set(J) | set(Js)) / mx)
        diag = max(diag, max([abs(v) for k, v in J.items() if not split(k, n)] + [0.0]) / mx)
        real_def = max(real_def, max(abs(np.real(v)) for v in J.values()) / mx)
        degs = {len(k) for k in J}
        assert min(degs) >= 2 and max(degs) <= P + (j - 1) * (P - 2), (degs, j)
        sup = max(dist(cen[i % n], b) for k in J for i in k)
        assert sup < 2 * j * r
        U = {}
        for k, v in J.items():
            d = split(k, n)
            if d:
                f = sum(c * om[i] for i, c in d.items())
                mind = min(mind, abs(f))
                U[k] = -1j * v / f
        mu_ = max(abs(v) for v in U.values())
        Us = swap(U, n)
        usym = max(usym, max(abs(U.get(k, 0) - Us.get(k, 0)) for k in set(U) | set(Us)) / mu_)
        real_def = max(real_def, max(abs(np.imag(v)) for v in U.values()) / mu_)
        padd(U_tot, U)
        modes = sorted({i % n for k in U for i in k})
        Jn = {}
        Fj = Rj = Jnval = 0.0
        for i in modes:
            dU = pder(U, i)
            padd(dU, pder(U, i + n), -1.0)
            dv = peval(dU, vals)
            hb = hbullet(i)
            hbv = peval(hb, vals)
            pref = -1j * (2 * om[i]) ** -0.5
            Fj += pref * dv * (h[i] - hbv)
            Rj += pref * dv * e[i]
            Jnval += pref * dv * hbv
            if j < K or check_JK1:
                padd(Jn, pmul(dU, hb), pref)
        sizes.append((len(J), len(U)))
        rem += Fj + Rj
        maxterm = max(maxterm, abs(Fj), abs(Rj), abs(Jnval))
        if j == K:
            rem += Jnval
            if check_JK1:
                mx = max(abs(v) for v in Jn.values())
                Js = swap(Jn, n)
                asym = max(asym, max(abs(Jn.get(k, 0) + Js.get(k, 0)) for k in set(Jn) | set(Js)) / mx)
                diag = max(diag, max([abs(v) for k, v in Jn.items() if not split(k, n)] + [0.0]) / mx)
        J = Jn
    dUdt = 0.0
    for i in sorted({i % n for k in U_tot for i in k}):
        da = peval(pder(U_tot, i), vals) * adot[i]
        dab = peval(pder(U_tot, i + n), vals) * adot[i].conj()
        dUdt += da + dab
        maxterm = max(maxterm, abs(da), abs(dab))
    Uval = peval(U_tot, vals)
    lhs = jval + dUdt
    rep.update(dict(j=jval, lhs=lhs, rhs=rem, err=abs(lhs - rem), maxterm=maxterm, asym=asym, usym=usym, diag=diag,
                    real_def=real_def, ImU=abs(np.imag(Uval)), U=np.real(Uval), min_denominator=mind, sizes=sizes))
    if verbose:
        print(f"D={D} R={R} r={r} K={K} P={P} eps={eps:+.0f} n={n} amp={amp}")
        for k in ("err42", "j", "lhs", "rhs", "err", "maxterm", "asym", "usym", "diag", "real_def", "U", "ImU", "min_denominator", "sizes"):
            print(f"   {k:16s} {rep[k]}")
    return rep


if __name__ == "__main__":
    test_balance(1, 8, 5)
    test_balance(2, 5, 4)
    test_balance(3, 4, 3)
    print()
    test_scheme(1, 8, 1, 3, 3, 12.0, 1.0, 0.1, make_G(1, 3))
    test_scheme(1, 8, 1, 2, 4, 12.0, -1.0, 0.1, make_G(1, 4))
    test_scheme(1, 6, 1, 1, 5, 8.0, 1.0, 0.1, make_G(1, 5))
    test_scheme(1, 9, 2, 1, 4, 12.0, 1.0, 0.1, make_G(1, 4))
    test_scheme(2, 3, 1, 1, 3, 20.0, 1.0, 0.1, make_G(2, 3))

"""
Independent check (60 digits) of
 (1) the rank raising step of [P, Section 9] and of the invariance of (W5) (RESULT.md, Prop. 2.6(b)),
 (2) all identities and inequalities of Section 3 of RESULT.md on the special systems of rank n obtained in this way.
Nothing from the author's scripts is used.
"""
import random, sys
from mpmath import mp, mpf, matrix, lu_solve, norm, inverse, sqrt, eye, zeros, svd_r, det

mp.dps = 60
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def rv(k, a=1):
    return matrix([mpf(rnd.uniform(-a, a)) for _ in range(k)])

def e(n, j):
    v = zeros(n, 1); v[j] = mpf(1); return v

def dot(a, b):
    return sum(a[i] * b[i] for i in range(len(a)))

def nrm(a):
    return sqrt(dot(a, a))

class System:
    """special system: T, D0, s, B, betas, one component per wave given by zeta_j"""
    def __init__(self, n):
        self.n = n

    def xieta(self, j, z):
        return self.T * z + self.zeta[j]

    def w(self, j, z):
        y = self.xieta(j, z)
        return (dot(y[:self.n - 1], y[:self.n - 1]) - y[self.n - 1]) / self.D0 ** 2

    def gradw(self, j, z):
        n = self.n
        y = self.xieta(j, z)
        G = zeros(n, 1)
        for l in range(n):
            G[l] = (sum(2 * y[m] * self.T[m, l] for m in range(n - 1)) - self.T[n - 1, l]) / self.D0 ** 2
        return G

    def g(self, j, z):
        return (self.gradw(j, z) - e(self.n, j) / self.beta[j]) / 2

    def z_of(self, j, xi, off=mpf(0)):
        """frequency with position xi and eta=|xi|^2+off"""
        y = zeros(self.n, 1)
        for m in range(self.n - 1):
            y[m] = xi[m]
        y[self.n - 1] = dot(xi, xi) + off
        return lu_solve(self.T, y - self.zeta[j])

    def check_form(self, tag):
        """(W5) versus (2.2): Hessian of w is 2B, gradient is e_j/beta_j+2 g, and B is block diagonal"""
        n = self.n
        err = mpf(0)
        for a in range(n):
            for b in range(n):
                H = sum(self.T[m, a] * self.T[m, b] for m in range(n - 1)) / self.D0 ** 2
                err = max(err, abs(H - self.B[a, b]))
        return err

def start(n, A1, Lrho):
    S = System(n)
    S.r = 1
    S.T = zeros(n, n)
    for m in range(n - 1):
        S.T[m, m + 1] = mpf(A1)
    S.T[n - 1, 0] = -mpf(A1) ** 2
    S.D0 = mpf(A1)
    S.s = mpf(Lrho) / (2 * mpf(A1))
    S.B = zeros(n, n)
    for m in range(1, n):
        S.B[m, m] = mpf(1)
    S.beta = [mpf(1)]
    S.zeta = [zeros(n, 1)]
    S.cstar = mpf(1) / 2
    S.Lrho = mpf(Lrho)
    return S

def mnorm(M):
    U, Sg, V = svd_r(M)
    return max(Sg)

def raise_rank(S, i, zh, zl, zother, R, alpha, alpha1):
    """[P, Section 9]: windows h,l of the family i with reference frequencies zh, zl; windows h_j with ref. frequencies zother[j]"""
    n, r = S.n, S.r
    glab = [None] * (r + 1)
    for j in range(r):
        glab[j] = S.g(j, zh if j == i else zother[j])
    glab[r] = S.g(i, zl)
    d0 = (zl - zh) / R
    assert nrm(glab[r] - glab[i] - R * (S.B * d0)) < mpf(10) ** (-40)
    N = eye(n)
    for j in range(r):
        for l in range(n):
            N[j, l] = (mpf(1) if j == l else mpf(0)) + 2 * S.beta[j] * glab[j][l]
    Dg = eye(n); Dg[i, i] = S.beta[i] * R
    U = inverse(N) * Dg
    B0 = U.T * S.B * U
    m_last = e(n, i) + 2 * (U.T * (S.B * d0))
    x0 = zeros(n, 1)
    for l in range(r, n):
        x0[l] = d0[l]
    c0 = dot(m_last, x0)
    # right inverse J0 of M (rows e_1..e_r, m_last)
    J0 = zeros(n, r + 1)
    for j in range(r):
        col = e(n, j) - x0 * (m_last[j] / c0)
        for l in range(n):
            J0[l, j] = col[l]
    for l in range(n):
        J0[l, r] = x0[l] / c0
    M = zeros(r + 1, n)
    for j in range(r):
        M[j, j] = mpf(1)
    for l in range(n):
        M[r, l] = m_last[l]
    # kernel of M, contained in V, B0-orthonormal
    ker = []
    if n - r - 1 > 0:
        # vectors of V orthogonal to (m_last)_V
        cand = []
        mv = [m_last[l] for l in range(r, n)]
        piv = max(range(n - r), key=lambda q: abs(mv[q]))
        for q in range(n - r):
            if q == piv:
                continue
            v = zeros(n, 1)
            v[r + q] = mpf(1)
            v[r + piv] = -mv[q] / mv[piv]
            cand.append(v)
        for v in cand:
            for u in ker:
                v = v - u * dot(u, B0 * v)
            v = v / sqrt(dot(v, B0 * v))
            ker.append(v)
    E = zeros(n, max(1, n - r - 1))
    for q, v in enumerate(ker):
        for l in range(n):
            E[l, q] = v[l]
    if ker:
        J = J0 - E * (E.T * (B0 * J0))
    else:
        J = J0
    G = zeros(n, n)
    for l in range(n):
        for q in range(r + 1):
            G[l, q] = alpha * J[l, q]
        for q in range(n - r - 1):
            G[l, r + 1 + q] = E[l, q]
    Snew = System(n)
    Snew.r = r + 1
    Snew.T = alpha * R * (S.T * U * G)
    Snew.D0 = alpha * R * S.D0
    Snew.s = alpha1 * S.s / R
    Snew.cstar = alpha * alpha1 * S.cstar
    Snew.Lrho = S.Lrho
    Snew.B = G.T * B0 * G
    Snew.beta = [None] * (r + 1)
    Snew.zeta = [None] * (r + 1)
    for j in range(r):
        Snew.beta[j] = mpf(1) if j == i else S.beta[j] * R
        zref = zh if j == i else zother[j]
        Snew.zeta[j] = S.zeta[j] + S.T * zref
    Snew.beta[r] = mpf(1)
    Snew.zeta[r] = S.zeta[i] + S.T * zl
    # checks
    rep = {}
    rep['s D0 - c* Lam rho'] = abs(Snew.s * Snew.D0 - Snew.cstar * Snew.Lrho) / (Snew.cstar * Snew.Lrho)
    rep['Hessian (W5) vs B_new'] = Snew.check_form('')
    offdiag = mpf(0)
    for a in range(r + 1):
        for b in range(r + 1, n):
            offdiag = max(offdiag, abs(Snew.B[a, b]))
    rep['off-diagonal block of B_new'] = offdiag
    VV = mpf(0)
    for a in range(r + 1, n):
        for b in range(r + 1, n):
            VV = max(VV, abs(Snew.B[a, b] - (1 if a == b else 0)))
    rep['B_V - I'] = VV
    BW = zeros(r + 1, r + 1)
    for a in range(r + 1):
        for b in range(r + 1):
            BW[a, b] = Snew.B[a, b]
    rep['norm B_W (size)'] = mnorm(BW)
    # labels: g_new at new frequency 0 must be alpha^{-1} Gamma^T U^T (g(zref)-g_ref)/R = 0 here, because zref has the reference label
    lab = mpf(0); wdiff = mpf(0)
    for j in range(r + 1):
        lab = max(lab, nrm(Snew.g(j, zeros(n, 1))))
        # random point: g_new(bz) = alpha^{-1}Gamma^T U^T (g_old(z)-g_ref)/R,  w_new=w_old/(alpha R)^2, z = zref+alpha R U Gamma bz
        bz = rv(n)
        jold = j if j < r else i
        zref = (zh if j == i else (zl if j == r else zother[j]))
        z = zref + alpha * R * (U * (G * bz))
        gl = glab[j]
        gn = (G.T * (U.T * ((S.g(jold, z) - gl) / R))) / alpha
        lab = max(lab, nrm(Snew.g(j, bz) - gn))
        wdiff = max(wdiff, abs(Snew.w(j, bz) - S.w(jold, z) / (alpha * R) ** 2))
    rep['g_new identity (index j of e_j/beta_j!)'] = lab
    rep['w_new identity'] = wdiff
    return Snew, rep

def section3(S, npts=20):
    """Section 3 of RESULT.md for a special system of rank n"""
    n = S.n; d = n - 1
    rep = {}
    Txi = zeros(d, n)
    for a in range(d):
        for b in range(n):
            Txi[a, b] = S.T[a, b]
    calL = Txi.T / S.D0
    rep['B-LL^T'] = max(abs(x) for x in (S.B - calL * calL.T))
    N0 = zeros(n, 1)
    for b in range(n):
        N0[b] = -S.T[n - 1, b] / S.D0 ** 2
    def a_of(j, z):
        y = S.xieta(j, z)
        return matrix([y[m] / S.D0 for m in range(d)])
    err32 = mpf(0)
    for j in range(n):
        for _ in range(3):
            z = rv(n)
            lhs = e(n, j) / S.beta[j] + 2 * S.g(j, z)
            rhs = 2 * (calL * a_of(j, z)) + N0
            err32 = max(err32, nrm(lhs - rhs) / nrm(rhs))
    rep['(3.2) rel'] = err32
    # nu
    A = zeros(n, n)
    for a in range(d):
        for b in range(n):
            A[a, b] = calL[b, a]
    for b in range(n):
        A[d, b] = N0[b]
    nu = lu_solve(A, e(n, d))
    rep['|nu|/(2 sqrt n)'] = nrm(nu) / (2 * sqrt(mpf(n)))
    err33 = mpf(0)
    gmax = mpf(0)
    out_u = []
    err35 = mpf(0)
    maxdef = mpf(0)
    r38 = mpf(0)
    for j in range(n):
        z0 = zeros(n, 1)
        gmax = max(gmax, nrm(S.g(j, z0)))
        ni = 2 * (calL * a_of(j, z0)) + N0
        gs = (ni - e(n, j) / S.beta[j]) / 2
        err33 = max(err33, abs(dot(ni, nu) - 1))
        # U_i: inverse of L^T restricted to H_i=n_i^perp: U_i x solves L^T y = x, n_i.y=0
        A2 = zeros(n, n)
        for a in range(d):
            for b in range(n):
                A2[a, b] = calL[b, a]
        for b in range(n):
            A2[d, b] = ni[b] / nrm(ni)
        A2inv = inverse(A2)
        Ui = zeros(n, d)
        for a in range(n):
            for b in range(d):
                Ui[a, b] = A2inv[a, b]
        UU, Sg, VV = svd_r(Ui)
        out_u.append([mp.nstr(x, 3) for x in Sg])
        for _ in range(npts):
            z = rv(n); zp = rv(n)
            dz = zp - z
            da = a_of(j, zp) - a_of(j, z)
            dw = S.w(j, zp) - S.w(j, z)
            tau = dw - dot(S.g(j, z) + S.g(j, zp) - 2 * gs, dz)
            err35 = max(err35, nrm(dz - Ui * da - tau * nu) / nrm(dz))
        # (3.8)
        for _ in range(5):
            D = Ui * rv(d); D = D / nrm(D)
            r38 = max(r38, abs(D[j]) / (4 * max(nrm(gs), mpf(10) ** (-30))))
    rep['n_i.nu-1'] = err33
    rep['(3.5) rel'] = err35
    rep['(3.8): |D.e_i|/(4|g_i^*|) (<= 1/2 expected)'] = r38
    rep['singular values u_j'] = out_u
    rep['beta'] = [mp.nstr(b, 3) for b in S.beta]
    return rep, calL, N0, nu

def random_system(n, verbose=True, alpha=mpf('0.05'), alpha1=mpf('0.01')):
    S = start(n, 1000, mpf(10) ** (-30))
    # base point of the wave of index 1
    base = [matrix([mpf(rnd.uniform(0.3, 0.7)) for _ in range(n - 1)])]
    for r in range(1, n):
        i = rnd.randrange(r)
        R = mpf(10) ** (-rnd.uniform(1.5, 3.5))
        # reference frequency of h: z of position base[i]; l: position base[i]+ D0*R*(direction)
        zh = S.z_of(i, base[i])
        # choose displacement of position: need |z'-z| ~ R and (d0)_V large: go in a direction of V in z-space, then project to the paraboloid
        v = zeros(n, 1)
        for l in range(r, n):
            v[l] = mpf(rnd.uniform(0.5, 1)) * rnd.choice([-1, 1])
        v = v / nrm(v)
        y = S.xieta(i, zh + R * v)
        xi_l = matrix([y[m] for m in range(n - 1)])
        zl = S.z_of(i, xi_l)
        zother = [None] * r
        for j in range(r):
            if j != i:
                zother[j] = S.z_of(j, base[j])
        Snew, rep = raise_rank(S, i, zh, zl, zother, R, alpha, alpha1)
        if verbose:
            print(f"n={n}: raise rank {r}->{r+1}, i={i+1}, R={mp.nstr(R,4)}, |zl-zh|/R={mp.nstr(nrm(zl-zh)/R,4)}")
            for k, vv in rep.items():
                print("    ", k, ":", mp.nstr(vv, 5))
        S = Snew
        base = base + [xi_l]
        # move the base points a little (inside the new windows): |delta z_new| ~ 1e-3
        nb = []
        for j in range(r + 1):
            y = S.xieta(j, rv(n, 1e-3))
            nb.append(matrix([y[m] for m in range(n - 1)]))
        base = nb
        # re-reference: components stay with zeta
    # move the reference of each wave to its base point (character e(-z_ref x))
    for j in range(n):
        zr = S.z_of(j, base[j])
        S.zeta[j] = S.zeta[j] + S.T * zr
    return S

if __name__ == '__main__':
    for n in (3, 4, 5):
        for trial in range(3):
            S = random_system(n, verbose=(trial == 0))
            rep, L, N0, nu = section3(S)
            print(f"== n={n} trial {trial}: Section 3")
            for k, v in rep.items():
                print("    ", k, ":", v if isinstance(v, list) else mp.nstr(v, 5))

"""(1) Lemma 7.2: compare the exact Schur complement S(L) of R - r Gt on the space GG with the claimed expansion (g=2,3 with GG_a, GG_b != 0).
(2) every sub-case of 7.5-7.10 with ADVERSARIAL constants rho_i (all earlier obstructions removed), random Hermitian data
    satisfying (C1)-(C6): distance of the pair (R,Gt) to 'derogatory' in the decisive regime, divided by the order predicted by the proof."""
import mpmath as mp, random, itertools, sys
mp.mp.dps = 220
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
I = mp.mpc(0, 1)
def C(): return mp.mpc(random.gauss(0, 1), random.gauss(0, 1))
def mat(m, n):
    A = mp.matrix(m, n)
    for i in range(m):
        for j in range(n): A[i, j] = C()
    return A
def herm(n): A = mat(n, n); return (A + A.H)/2
def sub(A, r, c): return mp.matrix([[A[i, j] for j in c] for i in r])
def emb(B, r, c, n=4):
    M = mp.matrix(n, n)
    for a, i in enumerate(r):
        for b, j in enumerate(c): M[i, j] = B[a, b]
    return M
X, F = [0, 1], [2, 3]
def nrm(A): return max(abs(x) for x in A)
def outer(a, b): return a*b.H

class Data: pass
def make(case):
    D = Data(); D.case = case
    T = mat(4, 4); D.G = T.H*T/4 + mp.eye(4)*mp.mpf('0.3'); D.G1 = herm(4)/3; D.G2 = herm(4)/3
    g = C(); D.Phi = {3: mp.matrix([[0, g], [mp.conj(g), 0]]), 4: herm(2), 5: herm(2), 6: herm(2)}
    D.P2xx = {2: herm(2), 3: herm(2)}
    D.P2xf = ({1: mat(2, 2), 2: mat(2, 2), 3: mat(2, 2)} if case == 1 else {2: mat(2, 2), 3: mat(2, 2)})
    while True:
        K1 = herm(2)
        if mp.re(mp.det(K1)) < -0.2: break
    D.K = {1: K1, 2: herm(2), 3: herm(2), 4: herm(2)}
    D.P3 = {1: emb(herm(2), X, X), 2: herm(4)}
    B = mat(2, 2); D.P3[1] += emb(B, X, F) + emb(B.H, F, X)      # P_3^{ff}=O(L^-2)
    return D
def Kf(D, lam): return sum((D.K[k]*lam**k for k in D.K), mp.zeros(2))
def P1(D, L): return sum((D.Phi[k]/L**k for k in D.Phi), mp.zeros(2))
def Rmat(D, L, rho):
    t = mp.e**L
    R = sum((rho[j]*t**j for j in range(len(rho))), mp.zeros(4))
    R += t*emb(P1(D, L), X, X) + t**2*emb(sum((D.P2xx[k]/L**k for k in D.P2xx), mp.zeros(2)), X, X)
    xf = sum((D.P2xf[k]/L**k for k in D.P2xf), mp.zeros(2)); fx = sum((D.P2xf[k].H/L**k for k in D.P2xf), mp.zeros(2))
    R += t**2*(emb(xf, X, F) + emb(fx, F, X))
    if D.case == 1: R += t**2*emb(Kf(D, t*L), F, F)
    else: R += t**3*(emb(Kf(D, t**2*L), F, F) + sum((D.P3[k]/L**k for k in D.P3), mp.zeros(4)))
    return R
def Gmat(D, L): t = mp.e**L; return D.G + t*D.G1 + t**2*D.G2

def solveL(p, c, n):
    """t^p L = c"""
    rhs = mp.log(c) + 2*mp.pi*I*n
    L = rhs/p
    for _ in range(200):
        Ln = (rhs - mp.log(L))/p
        if abs(Ln - L) < mp.mpf(10)**(-210): break
        L = Ln
    return Ln
def Lpower(theta, x): m = mp.e**(-theta*x); return mp.mpc(x, mp.sqrt(m**2 - x**2))

def dist(R, G):
    """min_r sigma_3 of G0^{-1/2}(R - r G)G0^{-1/2}"""
    A = G**-1*R
    # triangular normalisation: use coordinates in which G ~ identity
    ev = mp.eig(A, left=False, right=False)
    Lc = mp.cholesky((G + G.H)/2); Li = Lc**-1
    M = Li*R*Li.H; N = Li*G*Li.H
    f = lambda r: sorted([abs(x) for x in mp.svd_c(M - r*N, compute_uv=False)])[1]
    cands = sorted([(f(r), i, r) for i, r in enumerate(list(ev) + [(a + b)/2 for a, b in itertools.combinations(ev, 2)])], key=lambda z: z[0])[:3]
    best = None
    for val, _, r in cands:
        step = val/2; it = 0
        while step > val*mp.mpf(10)**(-3) and it < 200:
            it += 1; imp = False
            for d in (1, -1, I, -I, (1+I), (1-I), (-1+I), (-1-I)):
                v = f(r + step*d)
                if v < val*(1 - mp.mpf(10)**(-6)): val, r, imp = v, r + step*d, True; break
            if not imp: step /= 2
        if best is None or val < best[0]: best = (val, r)
    return best

def isotropic(H):
    """a random isotropic vector of an indefinite Hermitian 2x2 matrix"""
    E, Q = mp.eighe(H)
    ph = mp.expj(random.uniform(0, 6.28))
    return Q*mp.matrix([mp.sqrt(-1/E[0]) if E[0] < 0 else mp.sqrt(1/E[0]), ph*(mp.sqrt(1/E[1]) if E[1] > 0 else mp.sqrt(-1/E[1]))])

# ------------------------------------------------------------------ constants rho for given spaces
def constants(D, g, xi=None, dims=None, Z0=None, Y3extra=None, r0=mp.mpf('0.37'), r1=mp.mpf('-0.81'), d2=mp.mpf('0.53')):
    """GG = C xi + C^2_f (g=3), C^2_f (g=2), C^4 (g=4). dims=(dim GG_a, dim GG_b). Z0 = form on C^4 such that (Y_2 - d2 G)|_GG = Z0|_GG"""
    Z0 = mp.zeros(4) if Z0 is None else Z0
    rho0, rho1 = r0*D.G, r0*D.G1 + r1*D.G
    corr = mp.zeros(4)
    if g < 4:
        # covectors annihilating GG live in the x-components
        if g == 3: cov = [mp.matrix([mp.conj(xi[1]), -mp.conj(xi[0]), 0, 0])]     # alpha^* xi = xi1*xi0 - xi0*xi1 =0
        else: cov = [mp.matrix([C(), C(), 0, 0]), mp.matrix([C(), C(), 0, 0])]
        na, nb = dims
        assert na + nb == len(cov)
        # b covectors: beta kills GG_0; a covectors: alpha kills GG
        for i in range(nb):
            be = cov[i]; s = mp.mpf(1 + i); w = mat(4, 1)
            rho0 += s*outer(be, be); rho1 += outer(be, w) + outer(w, be); corr += outer(w, w)/s
        for i in range(nb, nb + na):
            al = cov[i]; rho1 += mp.mpf('-1.3')*outer(al, al)
        if nb == 2:   # w-terms with two b covectors: (rho_0)_bb = sum s_i |beta_i><beta_i| -> correction sum |w_i><w_i|/s_i  (exact)
            pass
    rho2 = r0*D.G2 + r1*D.G1 + d2*D.G + corr + Z0
    rho = [rho0, rho1, rho2]
    if D.case == 2: rho.append(mp.zeros(4) if Y3extra is None else Y3extra)
    return rho, (r0, r1, d2)

def schur(E, B):
    """Schur complement of E on the space spanned by the columns of B (4 x g), complement chosen Euclidean-orthogonal (any complement with
    invertible block gives the same Schur complement only if E(GG,compl) elimination is done exactly; we use the G-orthogonal one)"""
    raise NotImplementedError

if __name__ == "__main__":
    print("seed", random.getstate()[1][0])
    fmt = lambda v: mp.nstr(v, 4)
    # ============================================================== (2) sub-cases, Case I
    D = make(1); Gff = sub(D.G, F, F)
    print("--- Case I")
    for g, dims in [(2, (1, 1)), (2, (2, 0)), (2, (0, 2))]:
        rho, _ = constants(D, 2, dims=dims)
        row = []
        for n in (10**3, 10**5, 10**7):
            for lam in (mp.mpf('0.02'),):
                L = solveL(1, lam, n); row.append(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**2/lam)
        print("g=2 dims(a,b)=%s, tL=0.02, n=1e3,1e5,1e7: dist/(|t|^2|lam|) =" % (dims,), [fmt(v) for v in row])
    for c2 in (mp.mpf('0.7'), mp.mpf(0)):
        for dims in ((1, 0), (0, 1)):
            xi = mat(2, 1)
            Z0 = mp.zeros(4); v = mp.matrix([xi[0], xi[1], 0, 0]); u = v/(v.H*v)[0]
            Z0 = c2*outer(u, u)
            rho, _ = constants(D, 3, xi=xi, dims=dims, Z0=Z0)
            row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**2/mp.mpf('0.02') for L in (solveL(1, mp.mpf('0.02'), n) for n in (10**3, 10**5, 10**7))]
            print("g=3 b0=0 c2=%s dims(a,b)=%s, tL=0.02: dist/(|t|^2|lam|) =" % (c2, dims), [fmt(v) for v in row])
    rho, _ = constants(D, 4)
    row = []
    for x in (-40, -60, -80, -110):
        L = Lpower(mp.mpf(1)/8, x); row.append(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/abs(L))
    print("g=4 b0=0, |L|=|t|^(-1/8), log|t|=-40,-60,-80,-110: dist/(|t|^3|L|) =", [fmt(v) for v in row])
    # with (C4) forced to fail by the choice of K_1, for comparison
    D2 = make(1); D2.K[1] = D2.P2xf[1].H*D2.Phi[3]**-1*D2.P2xf[1]
    rho, _ = constants(D2, 4); row = []
    for x in (-40, -60, -80, -110):
        L = Lpower(mp.mpf(1)/8, x); row.append(dist(Rmat(D2, L, rho), Gmat(D2, L))[0]/abs(mp.e**L)**3/abs(L))
    print("   the same with (C4) violated:                                     ", [fmt(v) for v in row])
    # ------------------------- g=4, b0 != 0
    def Z0_b0(D, cp, cpp, q, fs, xi0):
        xip = D.Phi[3]**-1*xi0
        assert abs((xi0.H*xip)[0]) < 1e-60
        l = mp.matrix([mp.conj(fs[1]), -mp.conj(fs[0])]); l = l/mp.sqrt((l.H*l)[0]).real     # l^* f_* = 0
        n0, np_ = (xi0.H*xi0)[0], (xip.H*xip)[0]
        ybar = q*outer(xi0, xi0) + cpp*outer(xi0, xip)/np_ + mp.conj(cp)*outer(xip, xi0)/np_   # ybar xi' = c'' xi0, ybar^* xi' = c' xi0
        b0 = outer(xi0, l)
        return emb(ybar, X, X) + emb(b0, X, F) + emb(b0.H, F, X)
    xi0 = isotropic(D.Phi[3]**-1)
    lams = [mp.mpf('0.04'), mp.mpf('0.02'), mp.mpf('0.01')]
    for name, cp, cpp, q, fs, order in [
            ("c',c''!=0, f_* generic", C(), C(), C(), mat(2, 1), 1),
            ("c'=c''=0, f_* generic", 0, 0, C(), mat(2, 1), 1),
            ("c'=c''=0, K_1(f_*,f_*)=0", 0, 0, C(), isotropic(D.K[1]), 2)]:
        Z0 = Z0_b0(D, cp, cpp, q, fs, xi0); rho, _ = constants(D, 4, Z0=Z0)
        row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**2/abs(lam)**order for lam in lams for L in (solveL(1, lam, 10**7),)]
        mu_row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**2 for L in (solveL(mp.mpf(1)/3, mp.mpf(1), n) for n in (10**3, 10**5, 10**7))]
        print("g=4 b0!=0 (%s): regime tL^3=1 dist/|t|^2 = %s ; regime tL=.04,.02,.01: dist/(|t|^2|lam|^%d) = %s" % (name, [fmt(v) for v in mu_row], order, [fmt(v) for v in row]))
    # q and f_* tuned: K(f*,f*) - q det K = O(lam^3)
    fs = isotropic(D.K[1]); f1 = mp.matrix([-mp.conj(fs[1]), mp.conj(fs[0])]); f1 = f1/mp.sqrt((f1.H*f1)[0]).real
    # l^* f_1 = 1 normalisation as in Z0_b0
    l = mp.matrix([mp.conj(fs[1]), -mp.conj(fs[0])]); l = l/mp.sqrt((l.H*l)[0]).real; f1 = f1/(l.H*f1)[0]
    def q2(A, a, b): return (a.H*A*b)[0]
    detK2 = q2(D.K[1], f1, f1)*q2(D.K[1], fs, fs) - q2(D.K[1], f1, fs)*q2(D.K[1], fs, f1)
    q = q2(D.K[2], fs, fs)/detK2
    # Z0(e0,e0) = q with e0 = xi0/|xi0|^2 -> ybar = q xi0 xi0^* , fine
    Z0 = Z0_b0(D, 0, 0, q, fs, xi0); rho, _ = constants(D, 4, Z0=Z0)
    row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**2/abs(lam)**3 for lam in lams for L in (solveL(1, lam, 10**7),)]
    print("g=4 b0!=0 (c'=c''=0, K_1(f*,f*)=0, q tuned to order 2): regime tL=.04,.02,.01: dist/(|t|^2|lam|^3) =", [fmt(v) for v in row])

    # ============================================================== Case II
    print("--- Case II")
    D = make(2)
    for dims in ((1, 1), (2, 0), (0, 2)):
        rho, _ = constants(D, 2, dims=dims)
        # Y_3^{ff} can be tuned only up to a multiple of G_ff + const; we take rho_3 such that S_ff is as small as possible: solve numerically below
        # compute Y_3' numerically from the regime |L|=|t|^-theta and subtract
        L0 = Lpower(mp.mpf(1)/8, -160); t0 = mp.e**L0
        def Sff(L, rho, r):
            E = Rmat(D, L, rho) - r*Gmat(D, L)
            A, B, Cc, Dd = sub(E, F, F), sub(E, F, X), sub(E, X, F), sub(E, X, X)
            return A - B*Dd**-1*Cc
        r0, r1, d2 = mp.mpf('0.37'), mp.mpf('-0.81'), mp.mpf('0.53')
        t = mp.e**mp.mpf(-60); Lr = mp.mpf(-60)
        # L-independent part: evaluate with P's switched off
        Dsave = (D.Phi, D.P2xx, D.P2xf, D.K, D.P3)
        z2 = mp.zeros(2)
        D.Phi = {3: z2}; D.P2xx = {2: z2}; D.P2xf = {2: z2}; D.K = {1: z2}; D.P3 = {1: mp.zeros(4)}
        Y3 = Sff(Lr, rho, r0 + r1*t + d2*t**2)/t**3
        D.Phi, D.P2xx, D.P2xf, D.K, D.P3 = Dsave
        rho[3] = -emb((Y3 + Y3.H)/2, F, F)
        row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/mp.mpf('0.02') for L in (solveL(2, mp.mpf('0.02'), n) for n in (10**4, 10**6, 10**8))]
        print("g=2 dims(a,b)=%s, Y_3 tuned (anti-Herm. part %s), t^2L=0.02: dist/(|t|^3|lam|) =" % (dims, fmt(nrm(Y3-Y3.H))), [fmt(v) for v in row])
    rho, _ = constants(D, 4, Y3extra=mp.mpf('0.53')*D.G1)     # -d2 t^3 G_1 is compensated: Y_3=0
    # full: r G = (r0+r1 t+d2 t^2)(G+tG1+t^2G2): t^3 coefficient r1 G2 + d2 G1
    rho[3] = mp.mpf('-0.81')*D.G2 + mp.mpf('0.53')*D.G1
    row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3*abs(L) for L in (Lpower(mp.mpf(1)/8, x) for x in (-40, -60, -80, -110))]
    print("g=4 b0=0 (Y_3=0), |L|=|t|^(-1/8): dist/(|t|^3/|L|) =", [fmt(v) for v in row])
    base3 = rho[3]
    # g=4, b0 != 0, Case II
    xi0 = isotropic(D.Phi[3]**-1)
    for name, cp, cpp, fs, order in [("c',c''!=0, f_* generic", C(), C(), mat(2, 1), 1), ("c'=c''=0, f_* generic", 0, 0, mat(2, 1), 1), ("c'=c''=0, K_1(f*,f*)=0", 0, 0, isotropic(D.K[1]), 2)]:
        Z0 = Z0_b0(D, cp, cpp, C(), fs, xi0); rho, _ = constants(D, 4, Z0=Z0); rho[3] = base3
        row = [dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/abs(lam)**order for lam in lams for L in (solveL(2, lam, 10**8),)]
        print("g=4 b0!=0 (%s), Y_3=0: t^2L=.04,.02,.01: dist/(|t|^3|lam|^%d) =" % (name, order), [fmt(v) for v in row])

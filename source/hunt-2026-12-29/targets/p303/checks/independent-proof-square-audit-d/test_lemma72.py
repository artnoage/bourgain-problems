"""Direct check of Lemma 7.2 (all blocks, both cases, g=2,3 with GG_a and GG_b != 0) and of 7.7/7.9 for g=3 in Case II (k=3,4,5)."""
import sys
sys.argv = [sys.argv[0]] + (sys.argv[1:] or ['3'])
from test_regimes import *
mp.mp.dps = 160
fmt = lambda v: mp.nstr(v, 4)
r0, r1, d2 = mp.mpf('0.37'), mp.mpf('-0.81'), mp.mpf('0.53')

def Gcomp(D, B):
    """basis of the G-orthogonal complement of the span of B (4 x g)"""
    g = B.cols; N = B.H*D.G           # g x 4
    # null space of N via Gram-Schmidt on random vectors
    P = mp.eye(4) - B*(N*B)**-1*N
    H = P*mat(4, 4-g); return H
def schurS(E, B, H):
    gg, gh, hg, hh = B.H*E*B, B.H*E*H, H.H*E*B, H.H*E*H
    return gg - gh*hh**-1*hg
def basis(g, xi=None):
    if g == 2: return mp.matrix([[0, 0], [0, 0], [1, 0], [0, 1]])
    return mp.matrix([[xi[0], 0, 0], [xi[1], 0, 0], [0, 1, 0], [0, 0, 1]])

def predicted_Y2(D, rho, B, H, GGb, GGa):
    """Y_2 on GG from the formula of Lemma 7.2"""
    A2 = rho[2] - r0*D.G2 - r1*D.G1
    A1 = rho[1] - r0*D.G1
    A0 = rho[0] - r0*D.G
    Y = B.H*A2*B
    if GGb is not None:
        Y -= (B.H*A1*GGb)*(GGb.H*A0*GGb)**-1*(GGb.H*A1*B)
    return Y

def spaces(D, rho, B):
    """GG_0 = ker(rho_0 - r0 G) , GG_a = G-complement of GG in GG_0, GG_b = G-complement of GG_0"""
    A = D.G**-1*(rho[0] - r0*D.G)
    E, Q = mp.eig(A)
    ker = [i for i in range(4) if abs(E[i]) < mp.mpf(10)**(-60)]; oth = [i for i in range(4) if i not in ker]
    K0 = mp.matrix([[Q[i, j] for j in ker] for i in range(4)])
    Gb = mp.matrix([[Q[i, j] for j in oth] for i in range(4)]) if oth else None
    Ga = None
    if K0.cols > B.cols:
        P = mp.eye(4) - B*(B.H*D.G*B)**-1*B.H*D.G
        W = P*K0
        # pick independent columns
        Ga = W*mat(K0.cols, K0.cols - B.cols)
    return Ga, Gb

if __name__ == "__main__":
    print("=== Lemma 7.2, seed", sys.argv[1])
    for case in (1, 2):
        for g, dims in ((2, (1, 1)), (3, (1, 0)), (3, (0, 1))):
            D = make(case)
            xi = mat(2, 1); xi = xi/mp.sqrt((xi.H*xi)[0]).real
            Z0 = emb(herm(2), X, X) + mp.zeros(4)
            b = mat(2, 2); Z0 += emb(b, X, F) + emb(b.H, F, X) + emb(herm(2), F, F)
            rho, _ = constants(D, g, xi=xi, dims=dims, Z0=Z0, Y3extra=herm(4))
            B = basis(g, xi); Ga, Gb = spaces(D, rho, B)
            H = Ga if Gb is None else (Gb if Ga is None else mp.matrix([[Ga[i, 0], Gb[i, 0]] for i in range(4)]))
            Y2 = predicted_Y2(D, rho, B, H, Gb, Ga)
            n = B.cols; xs = [0] if g == 3 else []; fs = [n-2, n-1]
            Gg, G1g = B.H*D.G*B, B.H*D.G1*B
            # Y_3 of the ff-block: exact t^3 coefficient with P's switched off
            def with_off(fun):
                sv = (D.Phi, D.P2xx, D.P2xf, D.K, D.P3); z2 = mp.zeros(2)
                D.Phi = {3: z2}; D.P2xx = {2: z2}; D.P2xf = {2: z2}; D.K = {1: z2}; D.P3 = {1: mp.zeros(4)}
                v = fun(); D.Phi, D.P2xx, D.P2xf, D.K, D.P3 = sv; return v
            tt = mp.e**mp.mpf(-90)
            Y3 = with_off(lambda: (schurS(Rmat(D, mp.mpf(-90), rho) - (r0 + r1*tt)*Gmat(D, mp.mpf(-90)), B, H) - tt**2*Y2)/tt**3)
            print("case %d g=%d dims(a,b)=%s" % (case, g, dims))
            regs = [("|L|=|t|^-1/8", [Lpower(mp.mpf(1)/8, x) for x in (-40, -60, -80)]), ("tL^2=1", [solveL(mp.mpf(1)/2, mp.mpf(1), k) for k in (10**3, 10**5, 10**7)]),
                    ("tL=.05", [solveL(1, mp.mpf('.05'), k) for k in (10**3, 10**5, 10**7)])]
            if case == 2: regs.append(("t^2L=.05", [solveL(2, mp.mpf('.05'), k) for k in (10**3, 10**5, 10**7)]))
            for name, Ls in regs:
                rows = {'xx': [], 'xf': [], 'fx': [], 'ff': []}
                for L in Ls:
                    t = mp.e**L; at, aL = abs(t), abs(L)
                    de = mp.mpc(0.6, 0.35)*(at/aL**3 + at**2)          # allowed size of delta
                    S = schurS(Rmat(D, L, rho) - (r0 + r1*t + de)*Gmat(D, L), B, H)
                    p2xx = sum((D.P2xx[k]/L**k for k in D.P2xx), mp.zeros(2)); p2xf = sum((D.P2xf[k]/L**k for k in D.P2xf), mp.zeros(2)); p2fx = sum((D.P2xf[k].H/L**k for k in D.P2xf), mp.zeros(2))
                    claim = t**2*Y2 - de*(Gg + t*G1g)
                    xh = mp.matrix([xi[0], xi[1]])
                    if g == 3:
                        claim[0, 0] += (xh.H*(t*P1(D, L) + t**2*p2xx)*xh)[0]
                        v = xh.H*p2xf*t**2; w = p2fx*xh*t**2
                        for j in range(2): claim[0, 1+j] += v[j]; claim[1+j, 0] += w[j]
                    kk = t**2*Kf(D, t*L) if case == 1 else t**3*Kf(D, t**2*L)
                    for i in range(2):
                        for j in range(2):
                            claim[fs[i], fs[j]] += kk[i, j] + (t**3*Y3[fs[i], fs[j]] if case == 2 else 0)
                    Er = S - claim
                    bxx = at/aL**6 + at**2/aL**3 + at**3; bxf = at**2/aL**3 + at**3
                    bff = at**3 if case == 1 else at**3/aL**2 + at**4
                    if g == 3:
                        rows['xx'].append(abs(Er[0, 0])/bxx); rows['xf'].append(max(abs(Er[0, 1]), abs(Er[0, 2]))/bxf); rows['fx'].append(max(abs(Er[1, 0]), abs(Er[2, 0]))/bxf)
                    rows['ff'].append(max(abs(Er[i, j]) for i in fs for j in fs)/bff)
                print("   %-13s error/(claimed bound): " % name + "; ".join("%s %s" % (k, [fmt(v) for v in vs]) for k, vs in rows.items() if vs))

    # ------------------------------------------------------------ g=3, Case II
    print("=== g=3, b_0=0, Case II: decisive regimes")
    def run(k, c2, cp=None, cpp=None, tuned_f=False):
        D = make(2)
        if k == 3: xi = mat(2, 1)
        else: xi = isotropic(D.Phi[3])
        xi = xi/mp.sqrt((xi.H*xi)[0]).real
        if k == 5:
            # make Phi_4(xi,xi)=0
            v = (xi.H*D.Phi[4]*xi)[0].real; D.Phi[4] = D.Phi[4] - v*(xi*xi.H)
        B = basis(3, xi); phi = (xi.H*D.Phi[k]*xi)[0].real
        bb = xi.H*D.P2xf[2]                         # row b = xi^* b_2
        if tuned_f:    # make K_1(f_*,f_*)=0 for the kernel vector of b
            f = mp.matrix([bb[1], -bb[0]]); val = (f.H*D.K[1]*f)[0].real; D.K[1] = D.K[1] - val*(f*f.H)/((f.H*f)[0].real)**2
        u4 = mp.matrix([xi[0], xi[1], 0, 0])
        Z0 = c2*outer(u4, u4)
        dims = (1, 0)
        rho, _ = constants(D, 3, xi=xi, dims=dims, Z0=Z0, Y3extra=mp.zeros(4))
        H = Gcomp(D, B); Gg, G1g = B.H*D.G*B, B.H*D.G1*B
        # present Y_3 (including the -d2 t^3 G_1 term) with P's off
        sv = (D.Phi, D.P2xx, D.P2xf, D.K, D.P3); z2 = mp.zeros(2)
        D.Phi = {3: z2}; D.P2xx = {2: z2}; D.P2xf = {2: z2}; D.K = {1: z2}; D.P3 = {1: mp.zeros(4)}
        tt = mp.e**mp.mpf(-90)
        S = schurS(Rmat(D, mp.mpf(-90), rho) - (r0 + r1*tt + d2*tt**2)*Gmat(D, mp.mpf(-90)), B, H)
        Y3 = (S - tt**2*(B.H*Z0*B))/tt**3
        D.Phi, D.P2xx, D.P2xf, D.K, D.P3 = sv
        want = mp.zeros(3)
        if k == 4 and c2 == 0:
            f1 = bb.H/(bb*bb.H)[0]                  # b f1 = 1
            pi2 = (xi.H*D.P2xx[2]*xi)[0]
            # z_xixi = conj(c')c''/phi, z_xif = conj(c') b/phi, z_fxi = c'' b^*/phi, z_ff = b^* b/phi ; pi2 = phi( z01+z10)= conj(c')+c''
            cb = mp.conj(cp)
            want[0, 0] = cb*cpp/phi
            for j in range(2):
                want[0, 1+j] = cb*bb[j]/phi; want[1+j, 0] = cpp*mp.conj(bb[j])/phi
                for l in range(2): want[1+j, 1+l] = mp.conj(bb[j])*bb[l]/phi
            D.P2xx[2] = D.P2xx[2] + (cb + cpp - pi2)*(xi*xi.H)   # needed by the sigma-identity (coefficient of sigma)
        # adjust rho_3 on GG x GG: form M on C^4 with B^* M B = want - Y3
        Bi = (B.H*B)**-1*B.H
        rho[3] = Bi.H*(want - Y3)*Bi
        return D, rho, phi
    Ls_theta = [Lpower(mp.mpf(1)/8, x) for x in (-40, -60, -80, -110)]
    D, rho, phi = run(3, mp.mpf('0.4')); print("k=3, |L|=|t|^-1/8: dist/(|t|^3/|L|) =", [fmt(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3*abs(L)) for L in Ls_theta])
    D, rho, phi = run(5, mp.mpf('0.4')); print("k=5, |L|=|t|^-1/8: dist/(|t|^3|L|) =", [fmt(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/abs(L)) for L in Ls_theta])
    D, rho, phi = run(4, mp.mpf('0.4')); print("k=4, c_2!=0, t^2L=.02: dist/(|t|^3|lam|) =", [fmt(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/mp.mpf('.02')) for L in (solveL(2, mp.mpf('.02'), n) for n in (10**4, 10**6, 10**8))])
    for name, cp, cpp, tun, order in (("c',c''!=0", C(), C(), False, 1), ("c'=c''=0", mp.mpc(0), mp.mpc(0), False, 1), ("c'=c''=0, K_1(f*,f*)=0", mp.mpc(0), mp.mpc(0), True, 2)):
        D, rho, phi = run(4, mp.mpf(0), cp, cpp, tun)
        a = [fmt(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3) for L in (solveL(mp.mpf(1)/2, mp.mpf(1), n) for n in (10**4, 10**6, 10**8))]
        b_ = [fmt(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/lam**order) for lam in (mp.mpf('.04'), mp.mpf('.02'), mp.mpf('.01')) for L in (solveL(2, lam, 10**9),)]
        print("k=4, c_2=0, %s: regime tL^2=1: dist/|t|^3 = %s ; regime t^2L=.04,.02,.01: dist/(|t|^3|lam|^%d) = %s" % (name, a, order, b_))

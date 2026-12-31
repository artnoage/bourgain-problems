"""Independent recomputation of the table in 8.5 (non-rigorous, high precision floating point).
Not used: (8.3), (8.4), the vectors y_alpha, the formula for q, the programs of the author.
Used: M(s) = int (1-e^{is}D(k)C)^{-1} dk; Remark 1.5 (a_j = period of the residue of the resolvent over the vanishing cycle), (1.5) for the sign;
      the definitions (6.13)-(6.19), the table for Phi_k (recomputed in phi_table.py), and F_1..F_6 as defined in 8.5.
usage: fcoins.py [name]"""
import sys
from multiprocessing import Pool
import mpmath as mp
from flint import acb, arb, acb_mat, ctx
DPS = 90
mp.mp.dps = DPS; ctx.dps = DPS + 10
I = mp.mpc(0, 1); Q = lambda a, b=1: mp.mpf(a)/b
M_ = mp.matrix

# ------------------------------------------------------------------ coins (8.5), a=b=1
r2 = mp.sqrt(2)
f123 = M_([[1/r2, 0, Q(1, 2)], [-1/r2, 0, Q(1, 2)], [0, 1/r2, -Q(1, 2)], [0, -1/r2, -Q(1, 2)]])
def KA(p, q, x, y):
    e = [Q(1, 2), -Q(1, 3)]; eta = M_([r2*e[0], r2*e[1]]); Kp = M_([[p, x + I*y], [x - I*y, q]]); r0 = M_([Q(1, 2)/r2, -Q(1, 3)/r2])
    k = r0 + I*(Kp*eta); K33 = (eta.T*Kp*eta)[0].real
    et = f123*M_([-I*eta[0], -I*eta[1], 1])
    return Kp, k, K33, Q(1, 2), Q(1, 3), et
def KB(z, m, K33):
    z = M_(z); Kp = z*z.H; r0 = M_([Q(1, 3)/r2, -Q(1, 2)/r2]); k = r0 + r2*m*z
    et = f123*M_([mp.conj(z[1]), -mp.conj(z[0]), 0])
    return Kp, k, K33, Q(1, 3), Q(1, 2), et
def KC(c):
    k = M_([Q(3, 20) + Q(7, 10)*I, -Q(1, 6) + I])/(2*r2)
    return M_([[1, 1 + I/2], [1 - I/2, 0]]), k, (1 - 16*c)/20, None, Q(1, 3), None
half = Q(1, 2)
COINS = {"SS+": lambda: KA(1, 1, Q(5, 4), half), "SS-": lambda: KA(1, -1, Q(3, 4), half), "EE+": lambda: KA(1, 1, Q(3, 5), Q(2, 5)), "EE-": lambda: KA(1, 1, Q(3, 5), Q(6, 5)),
         "B>": lambda: KB([1, half + I], Q(1, 5) + I/7, mp.mpf(1)), "B<": lambda: KB([1, half + I], Q(1, 5) + I/2, -half), "C+": lambda: KC(Q(5, 8)), "C-": lambda: KC(-Q(5, 8))}
def coin(Kp, k, K33, t=0, bvec=None, n2=None):
    K = M_([[Kp[0, 0], Kp[0, 1], k[0]], [Kp[1, 0], Kp[1, 1], k[1]], [mp.conj(k[0]), mp.conj(k[1]), K33]])
    if t != 0:
        bf = f123.T*bvec; K = K - (t*n2/8)*(bf*bf.H)
    u = M_([half]*4)
    return u*u.T + f123*(K - I*mp.eye(3))*(K + I*mp.eye(3))**-1*f123.T

# ------------------------------------------------------------------ flint helpers
def toacb(z): z = mp.mpc(z); return acb(arb(mp.nstr(z.real, DPS+8)), arb(mp.nstr(z.imag, DPS+8)))
def tofl(A): return acb_mat([[toacb(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])
def tomp(A): return M_([[mp.mpc(mp.mpf(A[i, j].real.mid().str(DPS+8, radius=False)), mp.mpf(A[i, j].imag.mid().str(DPS+8, radius=False))) for j in range(A.ncols())] for i in range(A.nrows())])
WS = [acb(1), acb(-1), acb(0, 1)]
def slices(Cf, ez, w2):
    """for fixed z=e^{is}, w2=e^{i k2}: p(w)=w det A(w)=p0+p1 w+p2 w^2 and B(w)=w adj A(w)=B0+B1 w+B2 w^2, A(w)=1-z D(w,w2) C"""
    ps, Bs = [], []
    for w in WS:
        d = [ez*w, ez/w, ez*w2, ez/w2]
        A = acb_mat([[(1 if i == j else 0) - d[i]*Cf[i, j] for j in range(4)] for i in range(4)])
        D = A.det(); ps.append(D*w); Bs.append(A.inv()*(D*w))
    # interpolation at 1,-1,i
    i_ = acb(0, 1)
    def interp(f1, fm, fi):
        c0c2 = (f1 + fm)*acb(0.5); c1 = (f1 - fm)*acb(0.5); c0m = fi - c1*i_          # c0+c2, c1, c0-c2
        return (c0c2 + c0m)*acb(0.5), c1, (c0c2 - c0m)*acb(0.5)
    return interp(*ps), interp(*Bs)
def roots(p):
    disc = (p[1]*p[1] - 4*p[0]*p[2]).sqrt(); a = (-p[1] + disc); b = (-p[1] - disc)
    q = a if a.abs_lower() > b.abs_lower() else b
    return q/(2*p[2]), 2*p[0]/q
def resid(p, B, w0):          # residue of A(w)^{-1}/w dw at w0
    return (B[0] + B[1]*w0 + B[2]*(w0*w0))*(1/(w0*(p[1] + 2*p[2]*w0)))

def M_of_s(C, s, kb, H=mp.mpf('0.6'), NG=48):
    """M(s) = int dk2/2pi [Res_{w=0} + Res_{w0}], special points k2=0 and k2=kb"""
    Cf = tofl(C); ez = toacb(mp.e**(I*s)); tot = acb_mat(4, 4); Y = mp.mpf(110)
    nodes = [arb.legendre_p_root(NG, k, weight=True) for k in range(NG)]
    for (a, b) in ((mp.mpf(0), kb), (kb, 2*mp.pi)):
        af, bf = arb(mp.nstr(a, DPS+8)), arb(mp.nstr(b, DPS+8)); le = bf - af
        n = int(mp.ceil(2*Y/H)); h = 2*Y/n; hf = arb(mp.nstr(h/2, DPS+8))
        for j in range(n):
            c = arb(mp.nstr(-Y + (j + half)*h, DPS+8))
            for x, w in nodes:
                y = c + hf*x
                if float(y.mid()) < 0: e = y.exp(); q = e/(1 + e); k2 = af + le*q; jac = le*q/(1 + e)
                else: e = (-y).exp(); q = e/(1 + e); k2 = bf - le*q; jac = le*q/(1 + e)
                w2 = acb(0, k2).exp(); p, B = slices(Cf, ez, w2); r = roots(p)
                w0 = r[0] if float(r[0].abs_upper()) < float(r[1].abs_lower()) else r[1]
                tot += (B[0]*(1/p[0]) + resid(p, B, w0))*acb(jac*w*hf)
    return tomp(tot)*(1/(2*mp.pi))

def period(C, s, kj, branch0, rho=mp.mpf('0.08'), n=300):
    """oint_{|k2-kj|=rho} i/(4 pi^2) Res_{w0(k2)} dk2, w0 = the branch of the root that starts nearest to branch0(k2) and is followed continuously"""
    Cf = tofl(C); ez = toacb(mp.e**(I*s)); tot = acb_mat(4, 4); w_prev = None; rr = None
    for j in range(n + 1):
        ph = mp.e**(2*mp.pi*I*mp.mpf(j)/n); k2 = kj + rho*ph; w2 = toacb(mp.e**(I*k2)); p, B = slices(Cf, ez, w2); r = roots(p)
        if w_prev is None: w_prev = toacb(branch0(k2))
        w0 = r[0] if float((r[0] - w_prev).abs_upper()) < float((r[1] - w_prev).abs_upper()) else r[1]
        if j == 0: first = w0
        if j == n: assert float((w0 - first).abs_upper()) < 1e-60, "branch not single valued"; break
        w_prev = w0; tot += resid(p, B, w0)*toacb(I*rho*ph*2*mp.pi/n)
    return tomp(tot)*(I/(4*mp.pi**2))          # Res_w[A^{-1}dw/w] = P_j/d_1E_j, a_j = +-(i/4pi^2) oint P_j dk2/d_1E_j

# ------------------------------------------------------------------ algebra of Part 6
pi = mp.pi
TAB = {3: {(0,1,1,0): I/3}, 4: {(0,1,1,0): -pi/2+I, (0,1,1,1): I/4, (0,1,2,0): I/2, (0,2,1,0): I/2, (1,1,1,0): I/4},
     5: {(0,1,1,0): -2*pi-7*I*pi**2/15+4*I, (0,1,1,1): -2*pi/5+I, (0,1,2,0): -4*pi/5+2*I, (0,2,1,0): -6*pi/5+2*I, (1,1,1,0): -3*pi/5+I,
     (0,1,1,2): I/5, (0,1,2,1): 2*I/5, (0,1,3,0): 3*I/5, (0,2,1,1): 2*I/5, (0,2,2,0): 4*I/5, (0,3,1,0): 3*I/5, (1,1,2,0): 2*I/5, (1,2,1,0): 2*I/5, (2,1,1,0): I/5}}
def phis(Ap, GW, d):
    def series(A, dd):
        out = {}
        def add(e, X): out[e] = out.get(e, mp.zeros(2)) + X
        E = [mp.diag([1/dd[0], 0]), mp.diag([0, 1/dd[1]])]; ex = [(1, 0), (0, 1)]
        for i in range(2):
            add(ex[i], E[i])
            for j in range(2):
                add((ex[i][0]+ex[j][0], ex[i][1]+ex[j][1]), -E[i]*A*E[j])
                for k in range(2): add((ex[i][0]+ex[j][0]+ex[k][0], ex[i][1]+ex[j][1]+ex[k][1]), E[i]*A*E[j]*A*E[k])
        return out
    R = series(Ap, d); Lf = {e: X.H for e, X in R.items()}; Phi = {k: mp.zeros(2) for k in (3, 4, 5)}
    for e1, X in Lf.items():
        for e2, Y in R.items():
            co = X*GW*Y; e = (e1[0], e1[1], e2[0], e2[1]); sw = (e2[0], e2[1], e1[0], e1[1])
            for k in (3, 4, 5):
                if e in TAB[k]: Phi[k] += co*TAB[k][e]
                if sw in TAB[k]: Phi[k] += co*mp.conj(TAB[k][sw])
    return Phi
def imf(A, B): return (A.H*B - B.H*A)/(2*I)
def kseries(D0, pair, sign, order=4):
    """K_k, k=1..order of K'(lam)= sign * int w(x) Im<D b1 D D0 f, D b2 D D0 f>, D=(D0+lam*B)^{-1}; pair(x)=(weight,b1,b2,B)"""
    from mpmath.calculus.quadrature import GaussLegendre
    out = [mp.zeros(2) for _ in range(order)]; Di = D0**-1
    ctx.dps = DPS + 10
    for xx, w in [arb.legendre_p_root(16, k, weight=True) for k in range(16)]:
        x = (mp.mpf(xx.mid().str(DPS, radius=False)) + 1)/2; ww = mp.mpf(w.mid().str(DPS, radius=False))/2
        wt, b1, b2, B = pair(x)
        D = [Di]
        for n in range(1, order): D.append(-Di*B*D[-1])
        def ser(b):   # coefficients of D b D D0
            return [sum((D[i]*b*D[n-i]*D0 for i in range(n+1)), mp.zeros(2)) for n in range(order)]
        A1, A2 = ser(b1), ser(b2)
        for n in range(order):
            for i in range(n+1): out[n] += ww*wt*sign*imf_c(A1[i], A2[n-i], A2[i], A1[n-i])/(n+1)
    return out
def imf_c(A1i, A2j, A2i, A1j): return (A1i.H*A2j - A2i.H*A1j)/(2*I)
def minors_vec(rows):
    """signed maximal minors of an n x (n+1) real matrix"""
    n = len(rows); v = []
    for j in range(n+1): v.append((-1)**j*mp.det(M_([[r[i] for i in range(n+1) if i != j] for r in rows])))
    return v
def isorow(X): return [X[0, 0].real, X[1, 1].real, 2*X[0, 1].real, -2*X[0, 1].imag]
def isof(v): return v[0]*v[1] - v[2]**2 - v[3]**2
def isonorm(v):       # scale free: value for the unit vector in the first four coordinates (|.|<=1; >0 inside the light cone)
    return isof(v)/sum(x*x for x in v[:4])

def run(name):
    mp.mp.dps = DPS; ctx.dps = DPS + 10
    Kp, k, K33, X0, v0, et = COINS[name](); caseII = name[0] == "C"
    C = coin(Kp, k, K33); assert mp.norm(C*C.H - mp.eye(4)) < 1e-80
    u1 = M_([1, 1, 1, 1]); acot = lambda x: 2*mp.atan2(1, x)             # cot(k/2)=x, k in (0,2pi)
    kb = acot(v0); ka = acot(X0) if not caseII else mp.mpf(0)
    D2 = mp.diag([mp.e**(I*ka), mp.e**(-I*ka), mp.e**(I*kb), mp.e**(-I*kb)])
    # critical vector at x_2: null vector of 1-D2 C, normalised as in the text
    A = mp.eye(4) - D2*C
    if not caseII:
        Kt = mp.diag([X0, -X0, v0, -v0]); u2 = Kt*et + I*et
    else:
        bv = M_([0, 0, 1, -1])
        E_, V_ = mp.eighe(A.H*A); nv = V_[:, 0]; y = (mp.eye(4) - C)*nv; c = (bv.H*y)[0]/2; u2 = nv*(2*I/c)
        assert mp.norm((mp.eye(4) - C)*u2 - 2*I*bv) < 1e-60
    assert mp.norm(A*u2) < 1e-60*mp.norm(u2)
    bal = [abs(u2[0])**2 - abs(u2[1])**2, abs(u2[2])**2 - abs(u2[3])**2]; assert max(map(abs, bal)) < 1e-60
    V = M_([[u1[i], u2[i]] for i in range(4)])
    # Hessians -> d_j (1.5)
    def eig(kap, T):
        D = mp.diag([mp.e**(I*kap[0]), mp.e**(-I*kap[0]), mp.e**(I*kap[1]), mp.e**(-I*kap[1])])
        ev = mp.eig(T*D*C, left=False, right=False); e = min(ev, key=lambda z: abs(z - 1)); return I*mp.log(e)
    dd = []
    for T, u in ((mp.eye(4), u1), (D2, u2)):
        h = mp.mpf('1e-18'); E = lambda a, b: eig((a, b), T).real
        H11 = (E(h, 0) + E(-h, 0))/h**2; H22 = (E(0, h) + E(0, -h))/h**2; H12 = (E(h, h) - E(h, -h) - E(-h, h) + E(-h, -h))/(4*h**2)
        dt = H11*H22 - H12**2; n2 = (u.H*u)[0].real
        eps = -1 if dt < 0 else (I if H11 > 0 else -I); dd.append(eps/(2*pi*mp.sqrt(abs(dt))*n2))
    # orthonormal F and the basis (*,1,*,0),(*,0,*,1)
    sub = M_([[mp.conj(V[0, 0]), mp.conj(V[2, 0])], [mp.conj(V[0, 1]), mp.conj(V[2, 1])]])
    c1 = sub**-1*M_([-mp.conj(V[1, 0]), -mp.conj(V[1, 1])]); c2 = sub**-1*M_([-mp.conj(V[3, 0]), -mp.conj(V[3, 1])])
    Fb = M_([[c1[0], c2[0]], [1, 0], [c1[1], c2[1]], [0, 1]]); assert mp.norm(Fb.H*V) < 1e-70
    Lc = mp.cholesky(Fb.H*Fb); Om_inv = (Lc.H)**-1; F = Fb*Om_inv; Om = Lc.H          # Fb = F Om
    # a_j from periods
    def aj(j, C_, s):
        if j == 1: kj = mp.mpf(0); 
        else: kj = kb
        T = mp.eye(4) if j == 1 else D2
        k1c = mp.mpf(0) if j == 1 else ka
        if caseII: br = lambda k2: mp.mpf(1)               # the root near kappa_1 = 0
        else:
            def br(k2):
                Cf = tofl(C_); p, B = slices(Cf, toacb(mp.e**(I*s)), toacb(mp.e**(I*k2))); r = roots(p)
                z = [tomp(acb_mat([[q]]))[0] for q in r]; return z[0]
        P = period(C_, s, kj, br); return P
    uu = [u1*u1.H, u2*u2.H]; sg = []
    for j in (1, 2):
        P = aj(j, C, mp.mpf('1e-40')); ratio = (V[:, j-1].H*P*V[:, j-1])[0]/((V[:, j-1].H*V[:, j-1])[0]**2*dd[j-1])
        sgn = 1 if ratio.real > 0 else -1; sg.append(sgn); err = mp.norm(sgn*P - dd[j-1]*uu[j-1]); assert err < 1e-30, (name, j, mp.nstr(ratio, 10), mp.nstr(err, 5))
    # M_0
    s0 = I*mp.mpf('1e-22'); Ms = M_of_s(C, s0, kb); M0 = Ms - (dd[0]*uu[0] + dd[1]*uu[1])*mp.log(s0)
    D0 = F.H*M0*F; Di = D0**-1; Vt = V*(V.H*V)**-1; W = Vt - F*Di*F.H*M0*Vt; Ap = Vt.H*M0*W; GW = W.H*W
    Gff = F.H*M0.H*M0*F; Gxf = V.H*M0*F
    res = {"d": [mp.nstr(x, 12) for x in dd], "minReD0": mp.nstr(min(mp.eighe((D0 + D0.H)/2, eigvals_only=True)), 8)}
    # local data
    if not caseII:
        s = mp.mpf('1e-30'); al = [F.H*(sg[j-1]*aj(j, C, s))*F/s for j in (1, 2)]
        herm = max(mp.norm(al[j]/dd[j] - (al[j]/dd[j]).H) for j in range(2)); res["alpha_j/d_j hermitian, err"] = mp.nstr(herm, 3)
        g = [(I/2)*(W[:, 0].H*F*Di*al[1])/mp.conj(dd[0]), (I/2)*(W[:, 1].H*F*Di*al[0])/mp.conj(dd[1])]
        gg = M_([[g[0][0], g[0][1]], [g[1][0], g[1][1]]])
        Kk = kseries(D0, lambda x: (2*x*(1-x), al[0], al[1], x*al[0] - (1-x)*al[1]), 1)
        BB = None
    else:
        n2 = (u2.H*u2)[0].real; t = mp.mpf('1e-20'); Ct = coin(Kp, k, K33, t, bv, n2)
        def Gam(x):
            a1, a2 = sg[0]*aj(1, Ct, t*x), sg[1]*aj(2, Ct, t*x); return a1, a2
        def beta(x):
            a1, a2 = Gam(x); h = mp.mpf('1e-12')
            def S(l1, l2):
                X = l1*a1 + l2*a2; return (F.H*X*F - F.H*X*V*(V.H*X*V)**-1*V.H*X*F)/t**2
            return (S(1+h, 1) - S(1-h, 1))/(2*h), (S(1, 1+h) - S(1, 1-h))/(2*h), a1, a2
        xs = [mp.mpf(0), half, mp.mpf(1)]; bs = [beta(x) for x in xs]
        def bpol(j, x):
            y = [bs[i][j] for i in range(3)]; return y[0]*(1-x)*(1-2*x) + y[1]*4*x*(1-x) + y[2]*x*(2*x-1)
        chk = beta(mp.mpf('0.3')); res["beta quadratic in xi, err"] = mp.nstr(max(mp.norm(chk[j] - bpol(j, mp.mpf('0.3'))) for j in (0, 1)), 3)
        res["beta hermitian, err"] = mp.nstr(max(mp.norm(bs[i][j] - bs[i][j].H) for i in range(3) for j in (0, 1)), 3)
        # c_2^{(1)}: a_2 F = (s-t) c_2 ; c_1^{(2)}: a_1 F = s c_1   at C_0 (t=0)
        s = mp.mpf('1e-30'); c1_, c2_ = Vt.H*(sg[0]*aj(1, C, s))*F/s, Vt.H*(sg[1]*aj(2, C, s))*F/s
        BB = M_([[c2_[0, 0], c2_[0, 1]], [c1_[1, 0], c1_[1, 1]]])
        res["alpha_j=0, err"] = mp.nstr(max(mp.norm(F.H*aj(j, C, s)*F/s) for j in (1, 2)), 3)
        Kk = kseries(D0, lambda x: (1, bpol(0, x), bpol(1, x), bpol(0, x) + bpol(1, x)), -2)
        gg = (I/4)*mp.diag([1/mp.conj(dd[0]), 1/mp.conj(dd[1])])*GW*mp.diag([1/dd[0], 1/dd[1]])*BB
    Phi = phis(Ap, GW, dd); P = M_([[0, 1], [1, 0]]); Phi21 = phis(P*Ap*P, P*GW*P, dd[::-1])
    res["trace of H K_1 (6.4e)"] = mp.nstr(abs(sum(((D0*D0.H)**-1*Kk[0])[i, i] for i in range(2)))/mp.norm(Kk[0]), 3)
    # F_1..F_6
    F1 = GW[0, 1]
    def F2(Ph): return isof(minors_vec([[x/mp.norm(Ph[k_]) for x in isorow(Ph[k_])] for k_ in (3, 4, 5)]))
    T = Gff**-1*Kk[0]; F3 = mp.det(T).real
    toB = lambda X: Om.H*X*Om
    X_ = toB(Kk[0] - (gg.H*Phi[3]**-1*gg if not caseII else mp.zeros(2))); GB = toB(Gff)
    F4 = X_[0, 0]*GB[1, 1] - X_[1, 1]*GB[0, 0] if not caseII else mp.det(BB)
    if not caseII:            # basis-free replacement of F_4: (tr X)^2-4 det X, X=G_ff^{-1}(K_1-g^*Phi_3^{-1}g); scale free
        Y_ = Gff**-1*(Kk[0] - gg.H*Phi[3]**-1*gg); tr_, dt_ = Y_[0, 0] + Y_[1, 1], mp.det(Y_)
        res['scale-free F_4 (basis-free)'] = mp.nstr(((tr_**2 - 4*dt_)/(abs(tr_)**2 + 2*abs(dt_))).real, 7)
        # F_4 in another basis of U^perp and F_5 in this basis: F_4 can vanish or change sign, F_5 keeps its sign
        ev, Qv = mp.eig(Y_); q1, q2 = Qv[:, 0], Qv[:, 1]; nrm = lambda q: q/mp.sqrt((q.H*Gff*q)[0].real); q1, q2 = nrm(q1), nrm(q2)
        O2 = M_([[(q1[0]+q2[0]), (q1[0]-q2[0])], [(q1[1]+q2[1]), (q1[1]-q2[1])]]); X2, G2 = O2.H*(Gff*Y_)*O2, O2.H*Gff*O2
        res['F_4 in an adapted basis (0 possible)'] = mp.nstr(abs(X2[0, 0]*G2[1, 1] - X2[1, 1]*G2[0, 0]), 3)
    if caseII:
        ds = 2*mp.re(u2[1] - u2[0]); F4 = mp.conj(mp.det(BB*Om))*(pi*ds)**2          # basis Fb, factor (pi delta_*)^{-2} removed
        res["delta_*"] = mp.nstr(ds, 12)
    Kb = [toB(X) for X in Kk]
    det = [mp.mpf(0)]*5
    for a in range(1, 5):
        for b in range(1, 5):
            if a + b <= 4: det[a+b] += Kb[a-1][0, 0]*Kb[b-1][1, 1] - Kb[a-1][0, 1]*Kb[b-1][1, 0]
    rows = []
    for n in range(1, 5):
        r = isorow(Kb[n-1]) + [-mp.re(det[n])]; sc = max(abs(x) for x in r); rows.append([x/sc for x in r])
    v5 = minors_vec(rows); F5 = isof(v5)
    Oz = M_([[1, Q(2, 3) + I/5], [-I/3, Q(7, 5)]]); K2 = [Oz.H*X*Oz for X in Kb]; f2 = abs(mp.det(Oz))**2; rows2 = []
    for n in range(1, 5):
        r = isorow(K2[n-1]) + [-mp.re(det[n])*f2]; rows2.append([x/max(abs(z) for z in r) for x in r])
    res['scale-free F_5, other basis'] = mp.nstr(isonorm(minors_vec(rows2)), 7)
    res['scale-free F_5'] = mp.nstr(isonorm(v5), 7); res['|n| for F_5 (rows of max-norm 1)'] = mp.nstr(mp.sqrt(sum(x*x for x in v5)), 4)
    for nm, Ph in (('12', Phi), ('21', Phi21)):
        S = mp.diag([1/mp.norm(V[:, 0]), 1/mp.norm(V[:, 1])]) if nm == '12' else mp.diag([1/mp.norm(V[:, 1]), 1/mp.norm(V[:, 0])])   # unit critical vectors
        res['scale-free F_2 (%s)' % nm] = mp.nstr(isonorm(minors_vec([isorow(S.H*Ph[k_]*S) for k_ in (3, 4, 5)])), 7)
    adjP = M_([[Phi[3][1, 1], -Phi[3][0, 1]], [-Phi[3][1, 0], Phi[3][0, 0]]]); PP = Gxf.H*adjP*Gxf
    tr = lambda X: X[0, 0] + X[1, 1]; t0, t1 = tr(Gff**-1*PP), tr(Gff**-1*PP*T); F6 = (t1**2 - t0*t1*tr(T) + t0**2*mp.det(T)).real
    if not caseII: F6 = F6/(t0**2*mp.det(T)).real
    res.update(F1=mp.nstr(F1, 7), F2_12=mp.nstr(F2(Phi), 7), F2_21=mp.nstr(F2(Phi21), 7), F3=mp.nstr(F3, 7), F4=mp.nstr(F4, 7), F5=mp.nstr(F5, 7), F6=mp.nstr(F6, 7))
    return name, res

if __name__ == "__main__":
    names = sys.argv[1:] or list(COINS)
    with Pool(min(8, len(names))) as p:
        for name, r in p.imap(run, names):
            print("[%s]" % name)
            for k_, v in r.items(): print("   %-30s %s" % (k_, v))
            sys.stdout.flush()

"""Direct test of the inputs of Part 7 (Prop. 6.3, (6.14)-(6.17)) for a synthetic analytic model
   M(s,t) = Mreg(s,t) + a1(s,t) log s + a2(s,t) log(s-t),
with a1(0,t)=d1 u1(t)u1(t)^*, a2(t,t)=d2 u2(t)u2(t)^*.   R_*(t) = (1/2pi) int_{-d}^{d} N^*N ds is computed by Gauss-Legendre in logarithmic
variables with high precision for REAL t=e^L>0, L=-40..-160, and Phi_3, g, b_2, K_1 are extracted by differences.
usage: synth.py case seed"""
import sys, random, time
from multiprocessing import Pool
from flint import acb, arb, acb_mat, arb_mat, ctx
import mpmath as mp
CASE = int(sys.argv[1]); SEED = int(sys.argv[2]); EXT = 'ext' in sys.argv[3:]   # ext: d_j imaginary (extrema)
DPS = 230
ctx.dps = DPS; mp.mp.dps = DPS
rnd = random.Random(SEED)
def rq(s=1.0): return mp.mpf(rnd.randint(-1000, 1000))/1000*s
def C(s=1.0): return mp.mpc(rq(s), rq(s))
def mat(m, n, s=1.0):
    A = mp.matrix(m, n)
    for i in range(m):
        for j in range(n): A[i, j] = C(s)
    return A
def herm(n, s=1.0): A = mat(n, n, s); return (A + A.H)/2
I = mp.mpc(0, 1)

# ----------------------------------------------------------------- model
u1, u2, u1p, u2p = mat(4, 1), mat(4, 1), mat(4, 1, .5), mat(4, 1, .5)
u1 = u1 + mp.matrix([1, 0, 0, 0]); u2 = u2 + mp.matrix([0, 1, 0, 0])
d1, d2 = (mp.mpf('-0.3'), mp.mpf('-0.45')) if not EXT else (I*mp.mpf('0.3'), I*mp.mpf('0.45'))
V0 = mp.matrix([[u1[i], u2[i]] for i in range(4)])
def proj_perp(V): return mp.eye(4) - V*(V.H*V)**-1*V.H
# F(0): orthonormal basis of V0^perp
P0 = proj_perp(V0); W = P0*mat(4, 2)
g = W.H*W; Ch = mp.cholesky(g); F0 = W*(Ch.H)**-1
assert mp.norm(F0.H*F0 - mp.eye(2)) < 1e-200 and mp.norm(F0.H*V0) < 1e-200
def sqrtm_h(A):
    E, Q = mp.eighe(A); return Q*mp.diag([mp.sqrt(e) for e in E])*Q.H
def Vt(t): return mp.matrix([[u1[i] + t*u1p[i], u2[i] + t*u2p[i]] for i in range(4)])
def Ft(t):
    P = proj_perp(Vt(t)); W = P*F0; return W*sqrtm_h(W.H*W)**-1
# first order parts: hermitian * (d_j) ; Case II: F^* A_j F = 0
ph = (mp.mpf(1) if not EXT else I)
def firstorder():
    A = herm(4, 1.0)
    if CASE == 2:
        PF = F0*F0.H; A = A - PF*A*PF
    return ph*A
A1, A2 = firstorder(), firstorder()
B1, B1p, B2, B2p = [ph*herm(4, .5) for _ in range(4)]
M0 = mat(4, 4, .6) + 3*mp.eye(4); M1, M1p = mat(4, 4, .5), mat(4, 4, .5); M2 = mat(4, 4, .3)

def ev(s, t):   # mp versions
    U1, U2 = u1 + t*u1p, u2 + t*u2p
    a1 = d1*U1*U1.H + s*A1 + s*(s*B1 + t*B1p)
    a2 = d2*U2*U2.H + (s-t)*A2 + (s-t)*(s*B2 + t*B2p)
    return M0 + s*M1 + t*M1p + s*t*M2, a1, a2

# ----------------------------------------------------------------- flint integrator
def tofl(A): return acb_mat([[acb(arb(mp.nstr(A[i, j].real if hasattr(A[i, j], 'real') else A[i, j], DPS+5)), arb(mp.nstr(mp.mpc(A[i, j]).imag, DPS+5))) for j in range(A.cols)] for i in range(A.rows)])
def tomp(A): return mp.matrix([[mp.mpc(mp.mpf(A[i, j].real.mid().str(DPS, radius=False)), mp.mpf(A[i, j].imag.mid().str(DPS, radius=False))) for j in range(A.ncols())] for i in range(A.nrows())])
def fl(x): return arb(mp.nstr(mp.mpf(x), DPS+5))

def gl_nodes(n):
    """Gauss-Legendre nodes by flint"""
    return [arb.legendre_p_root(n, k, weight=True) for k in range(n)]
FFMODE = 'ff' in sys.argv[3:]
NG, H = (72, mp.mpf('1.25')) if not FFMODE else (120, mp.mpf('1.0'))
_nodes = None
def nodes():
    global _nodes
    if _nodes is None: _nodes = gl_nodes(NG)
    return _nodes

def integral(L):
    """int_{-delta}^{delta} N^* N ds at t = e^L  (L=None: t=0)"""
    ctx.dps = DPS
    D1 = mp.mpf('0.05')
    ndl = nodes()
    pi = arb.pi()
    if L is None: t = mp.mpf(0)
    else: t = mp.e**mp.mpf(L)
    tf = fl(t)
    U1, U2 = u1 + t*u1p, u2 + t*u2p
    MC, MS = tofl(M0 + t*M1p), tofl(M1 + t*M2)
    a1c, a1s, a1ss = tofl(d1*U1*U1.H), tofl(A1 + t*B1p), tofl(B1)
    # a2 = d2 U2U2^* + (s-t)(A2 + t B2p + s B2)
    a2c, a2s, a2ss = tofl(d2*U2*U2.H), tofl(A2 + t*B2p), tofl(B2)
    acc = [[acb(0)]*4 for _ in range(4)]
    tot = acb_mat(4, 4)
    cut = mp.mpf(DPS)*mp.log(10)*mp.mpf('0.93')
    def add(s, smt, l1, l2, w):
        nonlocal tot
        a1 = a1c + (a1s + a1ss*s)*s
        a2 = a2c + (a2s + a2ss*s)*smt
        M = MC + MS*s + a1*l1 + a2*l2
        N = M.inv()
        tot += (N.conjugate().transpose()*N)*w
    def seg(y0, y1, fun):
        n = int(mp.ceil((y1 - y0)/H)); h = (y1 - y0)/n
        hf = fl(h/2)
        for k in range(n):
            c = fl(y0 + (k + mp.mpf('0.5'))*h)
            for x, w in ndl: fun(c + hf*x, w*hf)
    ipi = acb(0, 1)*pi
    if t == 0:
        ld = mp.log(D1)
        def f(y, w):          # s = +- e^{-y}
            s = (-y).exp()
            add(acb(s), acb(s), acb(-y), acb(-y), acb(w*s)); add(acb(-s), acb(-s), -y + ipi, -y + ipi, acb(w*s))
        seg(-ld, cut, f)
        return tot
    lt = mp.mpf(L); ltf = fl(lt); hlf = mp.log(2)
    # right: s = t + t e^{-y}, y in (0, cut): s in (t, 2t)
    def fr1(y, w):
        e = (-y).exp(); s = tf*(1 + e); add(acb(s), acb(tf*e), acb(ltf + (1 + e).log()), acb(ltf - y), acb(w*tf*e))
    seg(mp.mpf(0), cut, fr1)
    # right: s = t e^{y}, y in (log 2, log(D1/t))
    def fr2(y, w):
        e = y.exp(); s = tf*e; add(acb(s), acb(tf*(e - 1)), acb(ltf + y), acb(ltf + (e - 1).log()), acb(w*s))
    seg(hlf, mp.log(D1) - lt, fr2)
    # middle: s = t e^{-y}, y in (log 2, cut)  ;  s = t(1-e^{-y})
    def fm(y, w):
        e = (-y).exp(); s = tf*e
        add(acb(s), acb(-tf*(1 - e)), acb(ltf - y), ltf + (1 - e).log() + ipi, acb(w*s))
        add(acb(tf*(1 - e)), acb(-s), acb(ltf + (1 - e).log()), ltf - y + ipi, acb(w*s))
    seg(hlf, cut, fm)
    # left: s = -t e^{y}, y in (-cut, log(D1/t))
    def fl_(y, w):
        e = y.exp(); s = tf*e
        add(acb(-s), acb(-tf*(1 + e)), ltf + y + ipi, ltf + (1 + e).log() + ipi, acb(w*s))
    seg(-cut, mp.mpf(0), fl_); seg(mp.mpf(0), mp.log(D1) - lt, fl_)
    return tot

def work(L):
    t0 = time.time(); r = tomp(integral(L)); return L, [[(str(r[i, j].real), str(r[i, j].imag)) for j in range(4)] for i in range(4)], time.time() - t0

def frame(t):
    V, F = Vt(t), Ft(t); G2 = (M0 + t*M1p)*F
    return mp.matrix([[V[i, 0], V[i, 1], G2[i, 0], G2[i, 1]] for i in range(4)])

if __name__ == "__main__":
    Lbase = [-40, -55, -70, -85, -100, -115, -130, -145] if not FFMODE else [-21, -26, -31, -36, -41, -46, -51, -56]
    lg2 = mp.log(2)
    jobs = [None] + [mp.mpf(L) + k*lg2 for L in Lbase for k in (0, 1, 2)]
    with Pool(8) as p: res = p.map(work, jobs, chunksize=1)
    print("max time per integral %.1fs" % max(r[2] for r in res))
    val = {}
    for L, A, _ in res:
        A = mp.matrix([[mp.mpc(mp.mpf(x), mp.mpf(y)) for x, y in row] for row in A])
        t = mp.mpf(0) if L is None else mp.e**L
        T = frame(t); val[None if L is None else mp.nstr(L, 40)] = T.H*(A/(2*mp.pi))*T
    R0 = val[None]
    get = lambda L, k: val[mp.nstr(mp.mpf(L) + k*lg2, 40)]
    X, F = [0, 1], [2, 3]
    sub = lambda A, r, c: mp.matrix([[A[i, j] for j in c] for i in r])
    # ---------------------------------------------- predictions of Part 6
    Fm = F0; D0 = Fm.H*M0*Fm; Vtil = V0*(V0.H*V0)**-1
    W = Vtil - Fm*D0**-1*Fm.H*M0*Vtil; Ap = Vtil.H*M0*W; GW = W.H*W
    d = [d1, d2]; cj = mp.conj
    # table 8.4 (checked in phi_table.py)
    pi = mp.pi
    tabl = {3: {(0,1,1,0): I/3}, 4: {(0,1,1,0): -pi/2+I, (0,1,1,1): I/4, (0,1,2,0): I/2, (0,2,1,0): I/2, (1,1,1,0): I/4},
     5: {(0,1,1,0): -2*pi-7*I*pi**2/15+4*I, (0,1,1,1): -2*pi/5+I, (0,1,2,0): -4*pi/5+2*I, (0,2,1,0): -6*pi/5+2*I, (1,1,1,0): -3*pi/5+I,
     (0,1,1,2): I/5, (0,1,2,1): 2*I/5, (0,1,3,0): 3*I/5, (0,2,1,1): 2*I/5, (0,2,2,0): 4*I/5, (0,3,1,0): 3*I/5, (1,1,2,0): 2*I/5, (1,2,1,0): 2*I/5, (2,1,1,0): I/5}}
    # expand (A'+D(l))^-1 = D^-1 - D^-1 A' D^-1 + D^-1 A' D^-1 A' D^-1 : dict exponent (q1,q2)-> 2x2 matrix
    def inv_series(A, dd):
        out = {}
        def addm(e, M): out[e] = out.get(e, mp.zeros(2)) + M
        E = [mp.diag([1/dd[0], 0]), mp.diag([0, 1/dd[1]])]; ex = [(1, 0), (0, 1)]
        for i in range(2): addm(ex[i], E[i])
        for i in range(2):
            for j in range(2):
                addm((ex[i][0]+ex[j][0], ex[i][1]+ex[j][1]), -E[i]*A*E[j])
                for k in range(2): addm((ex[i][0]+ex[j][0]+ex[k][0], ex[i][1]+ex[j][1]+ex[k][1]), E[i]*A*E[j]*A*E[k])
        return out
    right = inv_series(Ap, d); left = {e: M.H for e, M in inv_series(Ap, d).items()}
    Phi = {k: mp.zeros(2) for k in (3, 4, 5)}
    for e1, L1 in left.items():
        for e2, R1 in right.items():
            co = L1*GW*R1; e = (e1[0], e1[1], e2[0], e2[1])
            for k in (3, 4, 5):
                if e in tabl[k]: Phi[k] += co*tabl[k][e]
                sw = (e[2], e[3], e[0], e[1])
                if sw in tabl[k]: Phi[k] += co*cj(tabl[k][sw])
    # c_j(0,0) = A_j F0  (a_j(s,t)F(t) = s c_1, (s-t) c_2; at t=0: s A_1 F0 + O(s^2))
    al1, al2 = Fm.H*A1*Fm, Fm.H*A2*Fm
    if CASE == 1:
        g1 = (I/2)*(W[:, 0].H*Fm*D0**-1*al2)/cj(d1); g2 = (I/2)*(W[:, 1].H*Fm*D0**-1*al1)/cj(d2)
        gp = mp.matrix([[g1[0], g1[1]], [g2[0], g2[1]]])
        K1p = (1/(6*I))*(al1.H*(D0*D0.H)**-1*al2 - al2.H*(D0*D0.H)**-1*al1)
        # K_1(f,f)=1/3 Im<D0^-1 al1 f, D0^-1 al2 f>
    else:
        # coefficients of c_j f in the basis V: rows c_j^(i) = (Vtil^* c_j)_i
        C1, C2 = Vtil.H*A1*Fm, Vtil.H*A2*Fm
        BB = mp.matrix([[C2[0, 0], C2[0, 1]], [C1[1, 0], C1[1, 1]]])
        gp = (I/4)*mp.diag([1/cj(d1), 1/cj(d2)])*GW*mp.diag([1/d1, 1/d2])*BB
    sh = lambda A: "[" + "; ".join(", ".join(mp.nstr(A[i, j], 8) for j in range(A.cols)) for i in range(A.rows)) + "]"
    # frames: the ff-frame is M_reg(0,t)F(t), so N M_reg F -> F; in 6.4 forms in f are taken in the coordinates f of e=T(x,f)
    # ---------------------------------------------- extraction
    n = len(Lbase)
    if FFMODE: print('(ff mode: only the ff block is meaningful)')
    # xx: D(L) = (R_xx(t)-R_xx(0))/t = rho_1 + Phi_3/L^3+Phi_4/L^4+... : linear fit with unknown rho_1, Phi_3..Phi_9
    n = len(Lbase)
    def fit(vals, powers, Ls):
        A = mp.matrix(n, n)
        for i in range(n):
            for j in range(n): A[i, j] = powers[j](mp.mpf(Ls[i]))
        Ainv = A**-1
        return [sum((vals[i]*Ainv[j, i] for i in range(n)), mp.zeros(vals[0].rows, vals[0].cols)) for j in range(n)]
    Dx = [sub(get(L, 0) - R0, X, X)/mp.e**mp.mpf(L) for L in Lbase]
    co = fit(Dx, [lambda L, k=k: L**-k for k in (0, 3, 4, 5, 6, 7, 8, 9)], Lbase)
    print("Phi_3 fit ", sh(co[1])); print("Phi_3 (6.14)", sh(Phi[3])); print("Phi_4 fit ", sh(co[2])); print("Phi_4 table", sh(Phi[4])); print("Phi_5 fit ", sh(co[3])); print("Phi_5 table", sh(Phi[5]))
    # xf: E(L) = {[R(2t)-R0]/(2t) - [R(t)-R0]/t}/t = rho_2 + 2 P(L+log2) - P(L),  P = sum p_k L^-k
    Ex = []
    for L in Lbase:
        t = mp.e**mp.mpf(L); Ex.append(((get(L, 1) - R0)/(2*t) - (get(L, 0) - R0)/t)/t)
    pw = [lambda L: mp.mpf(1)] + [lambda L, k=k: 2*(L + lg2)**-k - L**-k for k in (1, 2, 3, 4, 5, 6, 7)]
    co = fit([sub(E, X, F) for E in Ex], pw, Lbase)
    if CASE == 1: print("g fit     ", sh(co[1])); print("g (6.15)  ", sh(gp))
    else: print("coefficient of t^2/L in xf (should be 0):", sh(co[1])); print("b_2 fit   ", sh(co[2])); print("b_2 (6.17)", sh(gp))
    co = fit([sub(E, F, X) for E in Ex], pw, Lbase); print("fx block, adjoint of the same coefficient:", sh(co[1 if CASE == 1 else 2].H))
    co = fit([sub(E, X, X) for E in Ex], [lambda L: mp.mpf(1)] + [lambda L, k=k: 2*(L + lg2)**-k - L**-k for k in (1, 2, 3, 4, 5, 6)] + [lambda L: mp.e**(-L)*((L+lg2)**-3 - L**-3)], Lbase)
    # ff: third difference: 3 L K_1 + 10 log2 K_1 + 3 c(L)
    H3 = []
    for L in Lbase:
        t = mp.e**mp.mpf(L); q = lambda k: (get(L, k) - R0)/(2**k*t)
        h1 = (q(1) - q(0))/t; h2 = (q(2) - q(1))/(2*t); H3.append(sub((h2 - h1)/t, F, F))
    co = fit(H3, [lambda L, k=k: L**k for k in (1, 0, -1, -2, -3, -4, -5, -6)], Lbase)
    if CASE == 1: print("K_1 fit   ", sh(co[0]/3)); print("K_1 (6.16)", sh(K1p))
    else: print("coefficient of t^3 L in ff (should be 0):", sh(co[0]/3)); print("P_3^ff: 1/L-coefficient (should be 0, 6.4(d)):", sh(co[2]/3), "  1/L^2-coefficient:", sh(co[3]/3))

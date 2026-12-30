"""
Tests of Section 7 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md (independent implementation, auditor B).

All structural statements (7.1), (7.2), (7.6)-(7.12), the formulas in the proof of Lemma 7.1, (7.15), (7.16), the
decomposition in the proof of Lemma 7.2, (7.18), (7.19) and both estimates of Lemma 7.3 are ASSERTED with explicit constants.
Then the main inequality (8.1) is evaluated.
Time is measured in units of h.  The sets L(e), X(e) are random subsets of S with P(union of the L(e)) <= 1/12.
"""
import numpy as np, sys, time
from model import *
from gen import *

STAT = {}
DBG = {}
def cnt(k, n=1): STAT[k] = STAT.get(k, 0) + n
MAXR = {}
def rec(name, lhs, rhs, info=None):
    if rhs <= 0:
        assert lhs <= 1e-9, (name, lhs, rhs); return
    q = lhs/rhs
    if q > MAXR.get(name, (-1,))[0]: MAXR[name] = (q, info)

def au(n, p, u):
    """maximizer a of E[an], 0<=a<=1, Ea=1-u; constant on the level set"""
    o = np.argsort(-n, kind='stable'); c = np.cumsum(p[o])
    i = int(np.searchsorted(c, 1-u-1e-14)); q = n[o[min(i, len(o)-1)]]
    a = (n > q).astype(float); e = (n == q)
    a[e] = (1-u-p[n > q].sum())/p[e].sum()
    assert a.min() >= -1e-12 and a.max() <= 1+1e-12 and abs(p@a-(1-u)) < 1e-12
    return a, q

def bn(n, p):
    a1, q1 = au(n, p, 1/3); a2, q2 = au(n, p, 2/3)
    assert q1 <= q2 and (a1 >= a2-1e-12).all()
    return 3*(a1-a2), a1, a2, q1, q2

def pi_(n, p):
    return float(p @ (bn(n, p)[0]*n))

def aL(L, n, p):
    """Lemma 5.2; L boolean mask"""
    b, a1, a2, q1, q2 = bn(n, p)
    G = ~L
    p0 = float(p @ (b*L))
    if p0 <= 1e-15:
        a = b*G
    else:
        z = float(p @ (b*L*n))/p0
        em, ep = (1-a1)*G, a2*G
        dm, dp = em/(p@em), ep/(p@ep)
        x, y = float(p@(dm*n)), float(p@(dp*n))
        assert x <= z+1e-9*(1+abs(z)) and z <= y+1e-9*(1+abs(z))
        th = 1.0 if y-x < 1e-300 else min(max((y-z)/(y-x), 0), 1)
        a = b*G + p0*(th*dm+(1-th)*dp)
    assert a.min() >= -1e-12 and a.max() <= 4+1e-9 and abs(p@a-1) < 1e-9
    assert abs(p@(a*n) - p@(b*n)) < 1e-9*(1+abs(n).max())
    assert abs(a[L]).max(initial=0) == 0
    return a, b

def run(M, seed, S, lam, kap, mu, eps8, A2, nstar, fk=None, Tk=None, Xprob=0.3, amp=300., fT=None, verbose=False, tau=None, pre=None):
    rng = np.random.default_rng(seed)
    R, h, A, nc = M.R, M.h, M.A, M.nc
    # probability: S elements, the first two carry the sets L(e)
    p = rng.uniform(0.5, 1.5, size=S); nl = max(1, S//12)
    p[nl:] *= (1-1/12)/p[nl:].sum(); p[:nl] *= (1/12)/p[:nl].sum()
    if pre is not None:
        p, f, T, tau, nl = pre['p'], pre['f'], pre['T'], pre['tau'], 0
    elif fT is None:
        f = gen_f(M, rng, fk)
        T = gen_T(M, S, p, rng, nev=int(rng.integers(3, 80)), kind=Tk)
        F0 = Flow(M, T, p, f, nstar); T = T*(amp/max(F0.B0, 1e-12))
    else:
        f, T = fT(M, S, p, rng)
    F = Flow(M, T, p, f, nstar)
    info = (seed,)
    if tau is None: tau = int(rng.integers(0, R**(M.Np+nstar)))
    cl = F.cl
    # functional: v, Gamma
    v = rng.normal(size=(A, nc))*(rng.random((A, nc)) < rng.uniform(0.05, 1))
    if rng.random() < 0.5: v = abs(v)*np.sign(np.diff(f, axis=0))
    v = v/max(1e-300, abs(v).sum()*h)
    g = np.zeros((A+1, nc)); w = 0
    for _ in range(int(rng.integers(1, 200))):
        t, c, c2 = rng.integers(0, A+1), rng.integers(nc), rng.integers(nc)
        if c == c2: continue
        ga = rng.exponential()*rng.choice([-1, 1])/M.dist[c, c2]
        if rng.random() < 0.5: ga = abs(ga)*np.sign(f[t, c]-f[t, c2])
        g[t, c] += ga; g[t, c2] -= ga; w += h*M.dist[c, c2]*abs(ga)
    if w > 0: g /= w
    if pre is not None: v, g = pre['v'], pre['g']
    def yl(Ff):          # (1.3)
        return h*float(((Ff[1:]-Ff[:-1])/h*v).sum()) + h*float((Ff*g).sum())
    dy = yl(f)
    phi = v[None]-T                                   # S,A,nc
    Text = np.concatenate([np.zeros((S, 1, nc)), T, np.zeros((S, 1, nc))], axis=1)
    dTn = M.nodesum(np.diff(Text, axis=1))            # S,A+1,nn
    gn = M.nodesum(g)                                 # A+1,nn
    D = gn[None]-dTn/h                                # D_s(t,b), b a child
    mJ = h*abs(phi).sum((1, 2))
    for i in M.inner:
        for e in M.nodes[i]['ch']: mJ = mJ + h*M.r[i]*abs(D[:, :, e]).sum(1)
    BJ = F.B + float(p@mJ)
    # ------------------------------------------------------------ k-windows
    K0 = Forest(M, lam, 0, nstar)
    busyk, active = {}, {}
    Dfn = {i: M.Df(f, i) for i in M.inner}
    for V in K0.windows:
        lo, hi = K0.iv(V); l = hi-lo
        seg = f[cl(lo-l):cl(hi+l)+1, M.lo[V[2]]:M.hi[V[2]]]
        busyk[V] = (seg.max(0)-seg.min(0)).max()/(l*h) >= kap
        if K0.at_node(V):
            active[V] = busyk[V] or Dfn[V[2]][cl(lo):cl(hi)+1].max() > mu
    for V in K0.roots: assert not busyk[V]
    W1 = {}
    st = list(K0.roots)
    while st:
        V = st.pop()
        if busyk[V]:
            q = K0.par[V]; W1[V] = W1[q] if busyk[q] else V
        st.extend(K0.ch[V])
    units = {i: [] for i in M.inner}
    byb = {}
    for V in active: byb.setdefault(V[2], []).append(V)
    for b, lst in byb.items():
        lst.sort(key=lambda V: V[1]); L_ = R**(M.Np-(M.rk[b]-lam))
        for V in lst:
            if active[V]:
                lo, hi = K0.iv(V); lo -= 2*L_; hi += 2*L_
                if units[b] and lo <= units[b][-1][1]: units[b][-1][1] = hi
                else: units[b].append([lo, hi])
    units = {b: [tuple(x) for x in lst] for b, lst in units.items()}
    # lost and exceptional sets
    Ls, Xs = {}, {}
    pr = rng.uniform(0, 1)
    if pre is not None: Ls, Xs = pre['Ls'], pre['Xs']
    def Lset(e):
        if e not in Ls:
            m_ = np.zeros(S, bool); m_[:nl] = rng.random(nl) < pr
            Ls[e] = m_
            x_ = np.zeros(S, bool)
            if rng.random() < Xprob: x_[nl + rng.integers(S-nl)] = True
            Xs[e] = x_
        return Ls[e]
    def kwins(n, b, lo, hi):
        L_ = R**(M.Np-n); a = lo//L_; out = []
        while a*L_ < hi:
            if (n, a, b) in busyk: out.append((n, a, b))
            a += 1
        return out
    # ------------------------------------------------------------ long windows
    G = Forest(M, lam, tau, nstar); L = G.L
    WP = G.wplus()
    rho, x, z, Nn, ns = {}, {}, {}, {}, {}
    for Y in WP:
        lo, hi = G.iv(Y); b = Y[2]
        rho[Y] = F.rho(lo, hi, b); Nn[Y] = F.Ns(lo, hi, b); ns[Y] = Nn[Y]/rho[Y]
        x[Y] = F.x(lo, hi, b); z[Y] = x[Y]-F.xp(lo, hi, b)
    order = []; st = list(G.roots)
    while st:
        W = st.pop(); order.append(W); st.extend(G.ch[W])
    quiet, PW = {}, {}
    for W in order:
        lo, hi = G.iv(W)
        kw = kwins(W[0], W[2], lo, hi); assert kw
        quiet[W] = any(not busyk[V] for V in kw)
        PW[W] = W if quiet[W] else PW[G.par[W]]
    # short windows: large
    GR = Forest(M, 1, tau, nstar)
    large = {}; st = list(GR.roots)
    while st:
        Y = st.pop(); lo, hi = GR.iv(Y); q = GR.par[Y]; xx = abs(F.x(lo, hi, Y[2]))
        large[Y] = xx >= 2*A2 or (xx > A2 and q is not None and large[q]); st.extend(GR.ch[Y])
    haslarge = {}
    for Y in large:
        if GR.at_node(Y) and large[Y]:
            lo, hi = GR.iv(Y); b = Y[2]; Ln = R**(M.Np-(M.rk[b]-lam))
            haslarge[(M.rk[b]-lam, (lo-tau)//Ln, b)] = True
    VN = [W for W in order if G.at_node(W)]
    loud, mild = {}, {}
    for W in VN:
        lo, hi = G.iv(W)
        seg = f[cl(lo):cl(hi)+1, M.lo[W[2]]:M.hi[W[2]]]
        mild[W] = (seg.max(0)-seg.min(0)).max() <= R*R*kap*(hi-lo)*h
        loud[W] = (not mild[W]) and haslarge.get(W, False)
        if loud[W]: assert not quiet[W]
    # ------------------------------------------------------------ 7.1
    ref = {}
    E = lambda X: float(p @ X)
    for W in order:
        q = G.par[W]
        if q is None: ref[W] = W
        else: ref[W] = ref[q] if E(abs(ns[W]-ns[ref[q]])) <= eps8 else W
    def cont(Q, W):
        """W subset Q for windows of the same forest"""
        a, b_ = G.iv(Q); c, d = G.iv(W)
        return a <= c and d <= b_ and M.lo[Q[2]] <= M.lo[W[2]] and M.hi[W[2]] <= M.hi[Q[2]]
    for W in order:
        assert E(abs(ns[W]-ns[ref[W]])) <= eps8+1e-12
        X = W
        while X != ref[W]:
            assert ref[X] == ref[W]; X = G.par[X]
        assert ref[X] == ref[W]
    KK = {ref[W] for W in order}
    pmin = p.min()
    BB = F.B
    rec('sum rho(K)', sum(rho[Q] for Q in KK), 4*pmin**-2*eps8**-2*BB, info)
    Kp = {P for P in order if quiet[P] and G.par[P] is not None and ref[P] != ref[PW[G.par[P]]]}
    fr = {}
    for Y in WP:
        q = G.parts(Y)
        if q: fr[Y] = sum(rho[X] for X in q)-rho[Y]
    assert sum(rho[Q] for Q in Kp) <= sum(rho[Q] for Q in KK)+sum(fr.values())+1e-7
    KKp = KK | Kp
    cnt('K', len(KK)); cnt('Kprime', len(Kp)); cnt('windows', len(order))
    dirty = {}
    for W in VN:
        lo, hi = G.iv(W); X = W; dirty[W] = False
        while X is not None:
            if X in KKp:
                a, b_ = G.iv(X)
                if a == lo or b_ == hi: dirty[W] = True; break
            X = G.par[X]
    # ------------------------------------------------------------ 7.2
    def unit_at(b, lo, hi):
        """units (b,Theta) whose interior meets the open interval (lo,hi)"""
        return [('u', b)+u for u in units[b] if u[0] < hi and u[1] > lo]
    EP, aP, bP = {}, {}, {}
    n3 = 4*R+1
    for P in order:
        if not quiet[P]: continue
        ev = set()
        for X in G.ch[P]:
            lo, hi = G.iv(X)
            for V in kwins(X[0], X[2], lo, hi):
                if busyk[V]: ev.add(('s', W1[V]))
        if G.at_node(P):
            uu = unit_at(P[2], *G.iv(P)); assert len(uu) <= 1
            ev.update(uu)
        assert len(ev) <= n3
        EP[P] = ev
        LL = np.zeros(S, bool)
        for e in ev: LL = LL | Lset(e)
        assert p@LL <= 1/12+1e-12
        aP[P], bP[P] = aL(LL, ns[P], p)
    a_ = lambda W: aP[PW[W]]
    AW, LC, UN = {}, {}, {}
    zero = np.zeros(S, bool)
    for W in VN:
        uu = unit_at(W[2], *G.iv(W)); assert len(uu) <= 1
        UN[W] = uu[0] if uu else None
        LC[W] = Lset(uu[0]) if uu else zero
        AW[W] = aL(LC[W], ns[ref[W]], p)[0]
    # (7.6) on random triples with the same reference windows
    cls = {}
    for W in order: cls.setdefault(ref[W], []).append(W)
    clsP = {}
    for W in order: clsP.setdefault(ref[PW[W]], []).append(W)
    for Q, lst in cls.items():
        nod = [W for W in lst if G.at_node(W)]; q = clsP.get(Q, [])
        if not q: continue
        for _ in range(3):
            W2 = lst[rng.integers(len(lst))]; Wp = q[rng.integers(len(q))]; Wq = q[rng.integers(len(q))]
            assert abs(E((a_(Wp)-a_(Wq))*Nn[W2])) <= 28*eps8*rho[W2]+1e-9
            if nod:
                W = nod[rng.integers(len(nod))]
                assert abs(E((AW[W]-a_(Wp))*Nn[W2])) <= 28*eps8*rho[W2]+1e-9
    # (7.7)
    for W in order:
        if not quiet[W]:
            lo, hi = G.iv(W)
            for V in kwins(W[0], W[2], lo, hi):
                assert busyk[V] and ('s', W1[V]) in EP[PW[W]]
    # ------------------------------------------------------------ 7.3
    byn = {}
    for W in VN: byn.setdefault(W[2], []).append(W)
    ftype, corr, tilde, Yv, Sv, Lpair = {}, {}, {}, {}, {}, {}
    for W in VN:
        ftype[W] = 'K' if (not quiet[W] and ref[W] != ref[PW[W]]) else ('L' if (loud[W] and ref[W] == ref[PW[W]]) else '-')
        cnt('type '+ftype[W]); cnt('dirty' if dirty[W] else 'clean')
    def anc_quiet(X):
        out = set()
        while X is not None:
            if quiet[X]: out.add(X)
            X = G.par[X]
        return out
    frakD = np.zeros(1)[0]; dirtyD = 0.; cleanD = 0.; b1 = 0.; b2 = 0.; sL = 0.
    tr = lambda uu, r: np.sign(uu)*min(abs(uu), mu*r)
    for be, lst in byn.items():
        lst.sort(key=lambda W: W[1]); pn = len(lst); r = M.r[be]
        ti = [G.iv(lst[0])[0]]+[G.iv(W)[1] for W in lst]
        assert ti[0] <= 0 and ti[-1] >= A
        u = [F.u[cl(t), be] for t in ti]; w1 = [F.w1[cl(t), be] for t in ti]
        exc = [uu-tr(uu, r) for uu in u]
        sig = [(1-w, -w) for w in w1]
        def Z(i, W):          # Z_s(t_i;W) / sigma^e
            return tr(u[i], r)+AW[W]*exc[i]
        # (7.8)
        for i in range(pn+1):
            if exc[i] != 0:
                t = ti[i]; tt = min(max(t, 0), A)
                un = [('u', be)+q for q in units[be] if q[0] < t < q[1]]
                assert len(un) == 1
                for W in ([lst[i-1]] if i > 0 else [])+([lst[i]] if i < pn else []): assert UN[W] == un[0]
                L_ = R**(M.Np-(M.rk[be]-lam))
                for a in (tt//L_-1, tt//L_, tt//L_+1):
                    V = (M.rk[be]-lam, a, be)
                    if V in busyk:
                        l0, h0 = K0.iv(V)
                        if l0 <= tt <= h0: assert un[0][2] <= l0-2*L_ and h0+2*L_ <= un[0][3]
                if 0 < i < pn and ref[lst[i-1]] == ref[lst[i]]:
                    assert abs(AW[lst[i-1]]-AW[lst[i]]).max() == 0
        cor = [ftype[W] == '-' for W in lst]; til = list(lst); rule = [None]*pn
        for i in range(pn-1):
            W, V = lst[i], lst[i+1]
            if ref[W] != ref[V]:
                if not cont(ref[V], W):
                    cor[i+1] = True; cnt('R1'); assert dirty[V]
                else:
                    cor[i] = True; til[i] = V; cnt('R2'); assert dirty[W] and not cont(ref[W], V)
            else:
                if ftype[W] == 'K' and ftype[V] != 'K': assert dirty[V]; cnt('7.9b1')
                if ftype[V] == 'K' and ftype[W] != 'K': assert dirty[W]; cnt('7.9b2')
                if ftype[V] == 'K' and ftype[W] == 'K': assert PW[W] == PW[V]; cnt('7.9b3')
                if PW[W] != PW[V] and ftype[W] != '-' and ftype[V] != '-':
                    if ftype[V] == 'L': cor[i+1] = True; cnt('R3a')
                    else: cor[i] = True; til[i] = V; cnt('R3b')
        # registers (divided by nothing): Y[e][i] arrays over s
        Y = [[None]*(pn+1) for _ in range(2)]
        for e in range(2):
            Y[e][0] = sig[0][e]*Z(0, lst[0])
            for i in range(1, pn+1):
                W = lst[i-1]
                if cor[i-1]: Y[e][i] = sig[i][e]*Z(i, til[i-1])
                else: Y[e][i] = Y[e][i-1]+a_(W)*(sig[i][e]*u[i]-sig[i-1][e]*u[i-1])
        # (7.10), (7.11)
        jj = [0]*(pn+1)
        for i in range(1, pn+1):
            if not cor[i-1]:
                j = i-1
                while j > 0 and not cor[j-1]: j -= 1
                jj[i] = j; cnt('noncorrecting')
                for q in range(j, i):
                    assert ftype[lst[q]] != '-' and PW[lst[q]] == PW[lst[i-1]] and ref[lst[q]] == ref[lst[i-1]]
                for e in range(2):
                    rhs = sig[j][e]*Z(j, lst[j])+a_(lst[i-1])*(sig[i][e]*u[i]-sig[j][e]*u[j])
                    assert abs(Y[e][i]-rhs).max() < 1e-9
                if i-j >= 2: cnt('chains>=2')
        for i in range(pn+1):
            for e in range(2):
                assert abs(Y[e][i]).max() <= 12*r+1e-9
                assert abs(E(Y[e][i])-sig[i][e]*u[i]) < 1e-9
                ch = M.nodes[be]['ch'][e]
                assert abs(sig[i][e]*u[i]-(F.P[cl(ti[i]), ch]-F.P[cl(ti[i]), be])) < 1e-9
        # L-pairs
        lp = [False]*pn          # lp[i]: (lst[i-1],lst[i]) is an L-pair
        for i in range(1, pn):
            W, V = lst[i-1], lst[i]
            if loud[W] or loud[V]:
                if loud[W] and loud[V]: lp[i] = bool(anc_quiet(W) ^ anc_quiet(V))
                else:
                    o = V if loud[W] else W
                    assert mild[o] or not haslarge.get(o, False); lp[i] = True
                if lp[i]:
                    cnt('L-pairs'); sL += sum(rho[X] for X in G.halves(W)+G.halves(V))/L
        # Lemma 7.1
        for i in range(1, pn+1):
            W = lst[i-1]; lo, hi = G.iv(W); I = (hi-lo)*h
            H = G.halves(W); aa = a_(W); NW = Nn[W]
            Se = [((Y[e][i]-Y[e][i-1])-aa*(sig[i][e]*u[i]-sig[i-1][e]*u[i-1]))/I for e in range(2)]
            for e in range(2): assert abs(E(Se[e])) < 1e-7/I
            Sv[W] = Se
            c = E(Se[0]*Nn[H[0]]+Se[1]*Nn[H[1]]); frakD += c
            r1, r2 = rho[H[0]], rho[H[1]]; rS = r1+r2; q = r1*r2/rS; bw = r1/rS; dn = ns[H[0]]-ns[H[1]]
            Vw = max(abs(w1[i]-bw), abs(w1[i-1]-bw)); ups = (u[i]-u[i-1])/I
            if not cor[i-1]:
                assert abs(Se[0]).max() < 1e-9/I and abs(Se[1]).max() < 1e-9/I; continue
            if dirty[W]:
                assert abs(c) <= 32*r/I*rS+1e-9; dirtyD += abs(c); continue
            # clean correcting windows: (7.12)
            Q = ref[W]; assert ref[PW[W]] == Q
            for e in range(2): assert abs(Y[e][i]-sig[i][e]*Z(i, W)).max() < 1e-9
            caseN = i == 1 or cor[i-2]
            if loud[W]: assert i >= 2 and lp[i-1]
            ph = lambda k, aa, A_: (1-aa)*tr(u[k], r)+(A_-aa)*exc[k]
            if caseN:
                cnt('case N'); cnt('case N loud', int(loud[W]))
                for e in range(2):
                    assert abs(Y[e][i-1]-sig[i-1][e]*Z(i-1, W)).max() < 1e-9
                f1, f0 = ph(i, aa, AW[W]), ph(i-1, aa, AW[W])
                form = q*E((f1-f0)*dn)+(bw-w1[i])*E(f1*NW)-(bw-w1[i-1])*E(f0*NW)
                assert abs(form-I*c) < 1e-7*(1+abs(form))
                assert abs(f1-f0).max() <= 4*abs(u[i]-u[i-1])+1e-9
                for f_ in (f1, f0): assert abs(E(f_*NW)) <= (3*mu+28*eps8)*r*rho[W]+1e-9
                bd = 4*q*abs(ups)*E(abs(dn))+2*(3*mu+28*eps8)*r/I*Vw*rho[W]
                assert abs(c) <= bd+1e-7
                if not loud[W]: assert mild[W] or not haslarge.get(W, False)
                b1 += 4*q*abs(ups)*E(abs(dn)); b2 += bd-4*q*abs(ups)*E(abs(dn))
            else:
                cnt('case M'); assert i >= 2 and lp[i-1]
                j = jj[i-1]; Wm = lst[i-2]
                for q_ in range(j, i-1): assert ref[lst[q_]] == Q
                assert ref[PW[Wm]] == Q and loud[Wm]
                ap, Ap = a_(Wm), AW[lst[j]]
                f1, fp = ph(i, aa, AW[W]), ph(j, ap, Ap)
                for e in range(2):
                    rhs = sig[i][e]*f1-sig[j][e]*fp-(ap-aa)*sig[i-1][e]*u[i-1]
                    assert abs(I*Se[e]-rhs).max() < 1e-9
                for f_ in (f1, fp): assert abs(E(f_*NW)) <= (3*mu+28*eps8)*r*rho[W]+1e-9
                assert abs(E((ap-aa)*NW)) <= 28*eps8*rho[W]+1e-9
                bd = 12*r/I*q*E(abs(dn))+(6*mu+84*eps8)*r/I*rho[W]
                assert abs(c) <= bd+1e-7
                b1 += 12*r/I*q*E(abs(dn)); b2 += bd-12*r/I*q*E(abs(dn))
            cleanD += abs(c)
        Yv[be] = (ti, Y, cor, jj)
        for i, W in enumerate(lst): corr[W] = cor[i]
    rec('|D|/(dirty+bounds)', abs(frakD), dirtyD+b1+b2, info)
    # ------------------------------------------------------------ 7.5  F_s at both ends of every atom
    jat = np.arange(A)
    def widx(n): return (jat-tau)//(R**(M.Np-n))
    def interp(vals, n):
        """vals: array over t=0..A (extended constantly); affine interpolation on the grid of index n, at both ends of the atoms"""
        L_ = R**(M.Np-n); a = widx(n); lo = tau+a*L_; hi = lo+L_
        v0, v1 = vals[np.clip(lo, 0, A)], vals[np.clip(hi, 0, A)]
        return np.stack([v0+(v1-v0)*(jat+s-lo)/L_ for s in (0, 1)], axis=1)
    def acoef(n, b):
        a = widx(n); out = np.zeros((S, A))
        for q in np.unique(a):
            out[:, a == q] = a_((n, int(q), b))[:, None]
        return out
    FF = np.zeros((S, A, nc, 2)); FFp = np.zeros((S, A, nc)); check = np.zeros((A, nc))
    Snode = {}
    contrib = {}
    def slopes(n, b): return np.array([x[(n, int(q), b)] for q in widx(n)])
    def rec7(n, b, cur, prevа, xprev, aux):
        """cur: (S,A,2) = partial sum up to l_{W}; prevа = a_s(W_{i-1}), aux: (third-sum, S-sum) for (7.16)"""
        at = M.nodes[b]['ch'] and n == M.rk[b]-lam
        third, Ssum, a0x0 = aux
        ell = interp(F.P[:, b], n)
        if n == M.Np and not M.nodes[b]['ch']:
            c = M.lo[b]
            FF[:, :, c, :] = cur
            fp = (f[1:, c]-f[:-1, c])/h
            FFp[:, :, c] = prevа*fp[None]+a0x0-third+Ssum
            return
        a = acoef(n, b); xx = slopes(n, b)
        if prevа is not None: third = third+(a-prevа)*xx[None]
        else: a0x0 = (1-a)*xx[None]
        if at:
            Snode[b] = cur.copy()
            ti, Y, _, _ = Yv[b]; tia = np.array(ti)
            idx = widx(n)-widx(n)[0]
            for e, be in enumerate(M.nodes[b]['ch']):
                Ya = np.stack(Y[e], axis=1)            # S, p+1
                lo, hi = tia[idx], tia[idx+1]
                Yt = np.stack([Ya[:, idx]+(Ya[:, idx+1]-Ya[:, idx])*((jat+s-lo)/(hi-lo))[None] for s in (0, 1)], axis=2)
                n2 = n if M.rk[be] == M.rk[b] else n+1
                f_i = Yt+a[:, :, None]*(interp(F.P[:, be], n2)-interp(F.P[:, be], n))[None]
                SS = np.stack([Sv[(n, int(q), b)][e] for q in widx(n)], axis=1)
                rec7(n2, be, cur+f_i, a, xx, (third, Ssum+SS, a0x0))
        else:
            f_i = a[:, :, None]*(interp(F.P[:, b], n+1)-ell)[None]
            rec7(n+1, b, cur+f_i, a, xx, (third, Ssum, a0x0))
    n0 = -nstar
    rec7(n0, 0, np.repeat(interp(F.P[:, 0], n0)[None], S, axis=0), None, None, (0., 0., None))
    # continuity, mean, slopes (7.15), (7.16)
    assert abs(FF[:, 1:, :, 0]-FF[:, :-1, :, 1]).max() < 1e-8
    Fs = np.concatenate([FF[:, :, :, 0], FF[:, -1:, :, 1]], axis=1)      # S, A+1, nc
    assert abs(np.einsum('s,stc->tc', p, Fs)-f).max() < 1e-8
    dF = (Fs[:, 1:]-Fs[:, :-1])/h
    assert abs(dF-FFp).max() < 1e-6*(1+abs(dF).max())
    DBG.update(dF=dF, p=p, Fs=Fs, busyk=busyk, W1=W1, f=f)
    # ------------------------------------------------------------ Lemma 7.2
    Is = h*(dF*phi).sum((1, 2)); EI = E(Is)
    ylF = np.array([yl(Fs[s]) for s in range(S)])
    assert abs(E(ylF)-dy) < 1e-8
    fsl = (f[1:]-f[:-1])/h
    first = 0.; bnd1 = 0.; Ex1 = 0.; val = np.zeros(S)
    for c in range(nc):
        b = M.strand_node[c]
        for j in range(A):
            V = (M.Np, j, b); w = (M.Np, j-tau, b)
            ak = a_(G.par[w])
            first += h*E(ak*fsl[j, c]*phi[:, j, c])
            if not busyk[V]:
                assert abs(fsl[j, c]) <= kap+1e-12
                bnd1 += 4*kap*h*E(abs(phi[:, j, c])); us = np.zeros(S, bool)
            else:
                assert not quiet[w]
                e = ('s', W1[V]); Lm = Lset(e); Xm = Xs[e]
                assert e in EP[PW[w]] and abs(ak[Lm]).max(initial=0) == 0
                us = ~(Lm | Xm)
                DBG.setdefault('exc', np.zeros((S, A, nc), bool))[:, j, c] = Xm & ~Lm
                bnd1 += 4*h*E(abs(phi[:, j, c])*us)+4*h*E(abs(phi[:, j, c])*(Xm & ~Lm)); Ex1 += h*E(abs(phi[:, j, c])*(Xm & ~Lm))
            DBG.setdefault('us', np.zeros((S, A, nc), bool))[:, j, c] = us
            val += h*us*abs(phi[:, j, c])              # u_J = 1 part of (4.2), the part with eta is omitted
    assert abs(first) <= bnd1+1e-8
    S3 = 0.; lamsum = 0.; t1 = t2 = t3 = 0.
    P0 = [P for P in order if quiet[P] and not G.is_final(P)]
    succ = {P: [] for P in P0}; upq = {}
    for P in P0:
        if G.par[P] is not None:
            q = PW[G.par[P]]; succ[q].append(P); upq[P] = q
            S3 += x[P]*E((aP[P]-aP[q])*Nn[P])
    assert abs(EI-(first+S3-frakD)) < 1e-6*(1+abs(EI)+abs(first)+abs(S3)), (EI, first, S3, frakD)
    lem51 = 0.; en1 = en2 = 0.; tl = 0.; dec = 0.
    supx = max([abs(x[P]) for P in P0]+[0])
    assert supx <= kap+1/L+1e-9
    for P in P0:
        lm = Nn[P]-sum((Nn[q] for q in succ[P]), np.zeros(S)); El = E(abs(lm)); tl += El
        for q in succ[P]:
            d1 = pi_(Nn[q], p)-E(bP[P]*Nn[q]); lem51 += abs(d1); t1 += x[q]*d1
            t2 += x[q]*E((aP[P]-bP[P])*Nn[q])
            en1 += rho[q]*(x[q]-x[P])**2; en2 += rho[q]*E((ns[q]-ns[P])**2)
    assert abs(S3-(t1-t2)) < 1e-7*(1+abs(S3))
    assert tl <= sum(rho[w] for w in order if G.is_final(w))+1e-8
    assert lem51 <= 12*tl+1e-7
    bS3 = 12*supx*tl+4*supx*tl+4*np.sqrt(en1*en2)
    assert abs(S3) <= bS3+1e-8
    rec('|Sigma3|/bound', abs(S3), bS3, info)
    assert en2 <= 2*pmin**-2*BB+1e-7
    # ------------------------------------------------------------ Lemma 7.3
    II = np.zeros(S); Ex2 = 0.; bnd2 = 0.
    eps1 = kap*L
    cb = {b: int(rng.integers(M.lo[b], M.hi[b])) for b in range(M.nn)}
    Fnode = np.zeros((S, A+1, M.nn))
    def gfun(n, b, c):
        """g_{W,c}(t) at t (right end of its atom, t=1..A; t=0 with the first atom)"""
        it = interp(f[:, c], n)
        return np.concatenate([[f[0, c]-it[0, 0]], f[1:, c]-it[:, 1]])
    for b in range(M.nn):
        if not M.nodes[b]['ch']:
            Fnode[:, :, b] = Fs[:, :, M.lo[b]]
        else:
            n = M.rk[b]-lam; a = acoef(n, b); at_ = np.concatenate([a[:, :1], a], axis=1)
            Sb = np.concatenate([Snode[b][:, :1, 0], Snode[b][:, :, 1]], axis=1)
            Fnode[:, :, b] = Sb+at_*gfun(n, b, cb[b])[None]
    small = (32*(mu+eps1))
    for b in M.inner:
        r = M.r[b]; n = M.rk[b]-lam; L_ = R**(M.Np-n)
        inc = [Fnode[:, :, e]-Fnode[:, :, b] for e in M.nodes[b]['ch']]
        for e in range(2):
            assert abs(inc[e]).max() <= (24+8*eps1)*r+1e-8
        Dn = abs(D[:, :, M.nodes[b]['ch'][0]]), abs(D[:, :, M.nodes[b]['ch'][1]])
        cache = {}
        for t in range(A+1):
            j = max(t-1, 0)
            # E(j,beta)
            ev = []
            a0 = j//L_
            for a in range(a0-2, a0+3):
                V = (n, a, b)
                if busyk.get(V, False): ev.append(('s', W1[V]))
            uu = [('u', b)+q for q in units[b] if q[0] <= j and j+1 <= q[1]]; assert len(uu) <= 1
            ev += uu; ev = tuple(ev)
            if ev not in cache:
                allL = np.ones(S, bool); good = np.zeros(S, bool); xc = np.zeros(S)
                for e in ev:
                    Lm = Lset(e); Xm = Xs[e] & ~Lm
                    allL &= Lm; good |= ~(Lm | Xm); xc += Xm
                cache[ev] = (allL, good, xc)
            allL, good, xc = cache[ev]
            assert (good | allL | (xc > 0)).all()             # (7.18)
            for e in range(2):
                if allL.any():
                    mx = abs(inc[e][allL, t]).max()
                    assert mx <= small*r+1e-8, ('7.3', mx/r, mu, eps1)
                    cnt('7.3b tests', int(allL.sum()))
                val += h*r*good*Dn[e][:, t]
                Ex2 += h*r*E(xc*Dn[e][:, t])
        for e in range(2):
            II += h*(inc[e]*D[:, :, M.nodes[b]['ch'][e]]).sum(1)
    assert abs(Is+II-ylF).max() < 1e-6*(1+abs(Is).max()+abs(II).max())
    lhs = abs(E(II)); rhs = (24+8*eps1)*(E(val)+Ex2)+small*E(mJ)
    assert lhs <= rhs+1e-7
    # (8.1) in the explicit form
    RHS = 4*E(val)+4*Ex1+bnd1*0+4*kap*E(mJ)+bS3+dirtyD+b1+b2+(24+8*eps1)*(E(val)+Ex2)+small*E(mJ)
    assert dy <= RHS+1e-6
    rec('y(f)/RHS explicit', dy, RHS, info)
    rec('S_L', sL, lam**2/A2**2*BB, info)
    if verbose:
        print(seed, 'windows', len(order), 'y(f) %.3f val %.3f Ex %.3f %.3f S3 %.3f/%.3f D %.3f dirtyD %.3f b1 %.3f b2 %.3f' % (dy, E(val), Ex1, Ex2, S3, bS3, frakD, dirtyD, b1, b2))
    return True

if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7])
    n0, n1 = int(sys.argv[7]), int(sys.argv[8])
    M = Model(m, R, N, Np)
    t0 = time.time()
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+10**6)
        A2 = float(rng.choice([1/8, 1/16, 1/32, 1/100]))
        kap = float(rng.choice([rng.uniform(0.005, 0.05), rng.uniform(0.02, 0.9)/R**lam]))
        mu = float(rng.choice([0.5, rng.uniform(0.001, 0.5), rng.uniform(0.001, 0.05)]))
        eps8 = float(rng.choice([rng.uniform(0.02, 0.3), rng.uniform(0.2, 1)]))
        ns = lam+1
        while 4*R**(-ns) >= min(kap, A2): ns += 1
        try:
            run(M, seed, S, lam, kap, mu, eps8, A2, ns)
        except AssertionError:
            print('ASSERTION FAILED seed', seed, 'kap', kap, 'mu', mu, 'eps8', eps8, 'A2', A2, 'ns', ns); raise
    print('params', sys.argv[1:], 'time', round(time.time()-t0, 1))
    print('  ', dict(sorted(STAT.items())))
    for k in sorted(MAXR): print('  %-22s max ratio %.4f  seed %s' % (k, MAXR[k][0], MAXR[k][1]))

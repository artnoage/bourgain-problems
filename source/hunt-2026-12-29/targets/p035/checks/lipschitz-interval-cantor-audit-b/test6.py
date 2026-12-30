"""
Tests of Section 6: identities (exact up to rounding) and ratios LHS/RHS for the inequalities.
"""
import numpy as np, sys, time
from math import ceil
from model import *
from gen import *

MAXR = {}
def rec(name, lhs, rhs, info=None):
    if rhs <= 0:
        assert lhs <= 1e-12, (name, lhs, rhs); return
    q = lhs/rhs
    if q > MAXR.get(name, (-1,))[0]:
        MAXR[name] = (q, info)

def Phi(A):
    def F(x): return x*x if abs(x) <= A else 2*A*abs(x) - A*A
    def d(x): return 2*x if abs(x) <= A else 2*A*np.sign(x)
    return F, d

def brg(F, d, y, x): return F(y) - F(x) - d(x)*(y-x)

def run(M, seed, S, lam, kap, A2, nstar, k0=2, verbose=False, fk=None, Tk=None):
    rng = np.random.default_rng(seed)
    p = rng.dirichlet(np.full(S, 3.0))*0.5 + 0.5/S
    f = gen_f(M, rng, fk)
    T = gen_T(M, S, p, rng, nev=int(rng.integers(3, 80)), kind=Tk)
    F0 = Flow(M, T, p, f, nstar)
    T *= 300./max(F0.B0, 1e-12)
    F = Flow(M, T, p, f, nstar)
    B = F.B; h = M.h; R = M.R
    pm2 = F.pmin**-2
    tau = int(rng.integers(0, R**(M.Np+nstar)))
    info = (seed,)
    forests = {}
    for tl in {lam, 1}:
        G = Forest(M, tl, tau, nstar)
        forests[tl] = G
        L = G.L
        WP = G.wplus()
        rho, x, z, Nn, xp = {}, {}, {}, {}, {}
        for Y in WP:
            lo, hi = G.iv(Y); b = Y[2]
            rho[Y] = F.rho(lo, hi, b); assert rho[Y] > 0
            Nn[Y] = F.Ns(lo, hi, b)
            x[Y] = F.x(lo, hi, b); xp[Y] = F.xp(lo, hi, b); z[Y] = x[Y] - xp[Y]
        G.rho, G.x, G.z, G.N, G.xp = rho, x, z, Nn, xp
        ns = {Y: Nn[Y]/rho[Y] for Y in WP}; G.ns = ns
        # (6.1), (6.2)
        for Y in WP:
            assert p @ abs(ns[Y]) <= 1+1e-9 and abs(ns[Y]).max() <= 1/F.pmin + 1e-9
            assert abs(x[Y]) <= 2+1e-9 and abs(z[Y]) <= M.r[Y[2]]/((G.iv(Y)[1]-G.iv(Y)[0])*h) + 1e-9
        fin = [W for W in G.windows if G.is_final(W)]
        assert len(fin) == M.A*M.nc
        rec('6.2a', sum(rho[w] for w in fin), B, info)
        fr = {}
        for Y in WP:
            P_ = G.parts(Y)
            if P_:
                fr[Y] = sum(rho[X] for X in P_) - rho[Y]; assert fr[Y] > -1e-9
                assert abs(sum(Nn[X] for X in P_) - Nn[Y]).max() < 1e-8
        rec('6.2b', sum(fr.values()), B, info)
        G.fr = fr
        rec('6.3', sum(M.r[i]*F.cumH[-1, i] for i in M.inner), B, info)
        # windows at nodes
        VN = [W for W in G.windows if G.at_node(W)]; G.VN = VN
        rS, V, q, ups, dn = {}, {}, {}, {}, {}
        tot610 = 0
        for W in VN:
            lo, hi = G.iv(W); b = W[2]; H1, H2 = G.halves(W)
            I = (hi-lo)*h; assert abs(I - L*M.r[b]) < 1e-9
            r1, r2 = rho[H1], rho[H2]
            rS[W] = r1+r2; bw = r1/(r1+r2); q[W] = r1*r2/(r1+r2); dn[W] = ns[H1]-ns[H2]
            assert abs((1-bw)*Nn[H1] - bw*Nn[H2] - q[W]*dn[W]).max() < 1e-7
            ups[W] = x[H1]-x[H2]
            assert abs(ups[W] - (F.u[F.cl(hi), b]-F.u[F.cl(lo), b])/I) < 1e-7
            w0, w1 = F.w1[F.cl(lo), b], F.w1[F.cl(hi), b]
            V[W] = max(abs(w0-bw), abs(w1-bw))
            Hb = F.H(lo, hi+1, b)
            assert rS[W]*V[W] <= I*Hb + 1e-7, ('6.10', rS[W]*V[W], I*Hb)
            tot610 += rS[W]*V[W]/L
            # (6.14)
            lin = r1*(x[H1]-x[W]) + r2*(x[H2]-x[W])
            lin2 = rS[W]/I*((bw-w1)*F.u[F.cl(hi), b] - (bw-w0)*F.u[F.cl(lo), b])
            assert abs(lin-lin2) < 1e-7*(1+abs(lin)), ('6.14', lin, lin2)
            # (6.4)
            for t in (max(lo, 0), min(hi, M.A)-1):
                s = sum(abs(rho[(W[0], W[1], be)] - I*F.rhoj[t, be]) for be in M.nodes[b]['ch'])
                assert s <= I*F.H(lo, hi, b) + 1e-7
        rec('6.10', tot610, B, info)
        G.rS, G.V, G.q, G.ups, G.dn = rS, V, q, ups, dn
        # Lemma 6.1
        e2 = sum(q[W]*(p @ dn[W]**2) for W in VN)
        rec('6.1b', e2, 2*pm2*B, info)
        # skeletons: all W^+, all windows, random
        skels = [('W+', set(WP)), ('W', set(G.windows))]
        rs = {Y for Y in WP if rng.random() < 0.3} | set(G.roots)
        skels.append(('rnd', rs))
        depth_order = None
        # order: parents (containing elements) first.  build forest order on W^+
        order = []
        up = {}
        st = list(G.roots)
        for r0 in st: up[r0] = None
        while st:
            Y = st.pop(); order.append(Y)
            for X in G.parts(Y):
                up[X] = Y; st.append(X)
        assert len(order) == len(WP)
        G.order, G.up = order, up
        for nm, Q in skels:
            anc = {}   # smallest element of Q strictly containing Y
            e1 = 0
            ends = {}
            for Y in order:
                u_ = up[Y]
                if u_ is None: anc[Y] = None
                else: anc[Y] = u_ if u_ in Q else anc[u_]
                if anc[Y] is not None and (Y in Q or G.is_final(Y)):
                    ends.setdefault(anc[Y], []).append(Y)
            for QQ, E in ends.items():
                e1 += sum(rho[Y]*(p @ (ns[Y]-ns[QQ])**2) for Y in E)
                assert abs(sum(Nn[Y] for Y in E)-Nn[QQ]).max() < 1e-7
            rec('6.1a_'+nm, e1, 2*pm2*B, info)
            for A in (1.0, A2, 4*A2, 3*R*R*kap, 2*kap):
                for ty in (0, 1):
                    if ty == 0:
                        P_, d_ = Phi(A/2)
                    else:
                        P_ = lambda y: max(abs(y)-A2, 0.)*A
                        d_ = lambda y: (np.sign(y) if abs(y) > A2 else 0.)*A
                    err = 0; tot = 0
                    for QQ, E in ends.items():
                        g = sum(rho[Y]*(x[Y]-x[QQ]) for Y in E)
                        err += abs(d_(x[QQ])*g)
                        tot += sum(rho[Y]*brg(P_, d_, x[Y], x[QQ]) for Y in E)
                    rec('6.12_%s_t%d' % (nm, ty), err, A*L*B, info)
                    rec('6.13_%s_t%d' % (nm, ty), tot - sum(rho[w]*P_(x[w]) for w in fin), A*L*B, info)
                    if ty == 0: rec('6.15_%s' % nm, tot, A*L*B, info)
        G.skelends = None
        # Lemma 6.3
        s3 = 0
        for Y in WP:
            if (Y in G.ch and G.at_node(Y)) or (Y not in G.ch): s3 += rho[Y]*z[Y]**2
            elif up[Y] is not None and up[Y] in G.ch and G.at_node(up[Y]) and Y in G.halves(up[Y]): s3 += rho[Y]*z[Y]**2
        rec('6.3L', s3, B/L, info)
    # ------------------------------------------------------- status
    GL, GR = forests[lam], forests[1]
    eps1 = kap*GL.L
    # k-windows: quiet / busy (unshifted grids)
    K0 = Forest(M, lam, 0, nstar)
    ext = lambda t: min(max(t, 0), M.A)
    # osc over I* via direct computation
    obusy = {}
    for V in K0.windows:
        lo, hi = K0.iv(V); l = hi-lo
        a, bb = ext(lo-l), ext(hi+l)
        seg = f[a:bb+1, M.lo[V[2]]:M.hi[V[2]]]
        o = (seg.max(0)-seg.min(0)).max()/(l*h)
        obusy[V] = o >= kap
    for V in K0.roots: assert not obusy[V]
    def kwins(n, b, lo, hi):
        L_ = R**(M.Np-n); a = lo//L_
        out = []
        while a*L_ < hi:
            V = (n, a, b)
            if V in obusy: out.append(V)
            a += 1
        return out
    quiet = {}
    for W in GL.windows:
        lo, hi = GL.iv(W)
        quiet[W] = any(not obusy[V] for V in kwins(W[0], W[2], lo, hi))
        if quiet[W]:
            seg = f[ext(lo):ext(hi)+1, M.lo[W[2]]:M.hi[W[2]]]
            assert (seg.max(0)-seg.min(0)).max() <= kap*(hi-lo)*h + 1e-12
    mild = {}
    for W in GL.VN:
        lo, hi = GL.iv(W)
        seg = f[ext(lo):ext(hi)+1, M.lo[W[2]]:M.hi[W[2]]]
        mild[W] = (seg.max(0)-seg.min(0)).max() <= R*R*kap*(hi-lo)*h
        if quiet[W]: assert mild[W]
    q, ups = GL.q, GL.ups
    rec('6.4i', sum(q[W]*ups[W]**2 for W in GL.VN if mild[W]), (eps1+1/GL.L)*B, info)
    # 6.4 ii
    anc = {}; s = 0
    for Y in GL.order:
        u_ = GL.up[Y]
        anc[Y] = None if u_ is None else (u_ if quiet.get(u_, False) else anc[u_])
        if quiet.get(Y, False) and anc[Y] is not None:
            s += GL.rho[Y]*(GL.x[Y]-GL.x[anc[Y]])**2
    rec('6.4ii', s, (eps1+1/GL.L)*B, info)
    # large windows
    large, top = {}, {}
    par = GR.par
    ordR = [Y for Y in GR.order if Y in GR.ch]
    for Y in ordR:
        pY = par[Y]
        if abs(GR.x[Y]) >= 2*A2: large[Y] = True
        elif abs(GR.x[Y]) > A2 and pY is not None and large[pY]: large[Y] = True
        else: large[Y] = False
        if large[Y]: top[Y] = top[pY] if (pY is not None and large[pY]) else Y
    tops = {Y for Y in ordR if large[Y] and top[Y] == Y}
    exits = {Y for Y in ordR if not large[Y] and par[Y] is not None and large[par[Y]]}
    for Y in tops: assert abs(GR.x[Y]) >= 2*A2
    for Y in exits: assert abs(GR.x[Y]) <= A2
    rec('6.5i', sum(GR.rho[Y] for Y in tops)+sum(GR.rho[Y] for Y in exits), B/A2, info)
    # large short windows at beta inside long windows
    shortin = {}
    for Y in GR.VN:
        lo, hi = GR.iv(Y); b = Y[2]
        Ln = R**(M.Np-(M.rk[b]-lam)); a = (lo-tau)//Ln
        W = (M.rk[b]-lam, a, b); assert GL.at_node(W)
        shortin.setdefault(W, []).append(Y)
    haslarge = {W: any(large[Y] for Y in shortin[W]) for W in GL.VN}
    rec('6.5ii', sum(q[W]*ups[W]**2 for W in GL.VN if not haslarge[W]), (A2+1/(A2*GL.L))*B, info)
    loud = {W: (not mild[W]) and haslarge[W] for W in GL.VN}
    # R_{tL}(k0)
    def Rfrak(tl, k0):
        L_ = R**tl; tot = 0
        for i in M.inner:
            rb = L_*R**(M.Np-M.rk[i])  # tilde Lambda r(beta) in units of h
            k = k0+1
            while R**k*rb <= R**(M.Np+nstar):
                P_ = R**k*rb; w = 2*R**ceil(k/2)*rb
                a = (-w - tau)//P_
                while tau + a*P_ - w < M.A+1:
                    t = tau+a*P_
                    tot += M.r[i]*F.H(t-w, t+w, i); a += 1
                k += 1
        return tot
    RR, RL = Rfrak(1, 0), Rfrak(lam, k0)
    # L-pairs
    SL = 0; npairs = 0
    byn = {}
    for W in GL.VN: byn.setdefault(W[2], []).append(W)
    Pq = {}
    for W in GL.order:
        if W in GL.ch:
            Pq[W] = W if quiet[W] else Pq[GL.par[W]]
    def contains(P_, W):
        lo, hi = GL.iv(P_); l2, h2 = GL.iv(W)
        return lo <= l2 and h2 <= hi and M.lo[P_[2]] <= M.lo[W[2]] and M.hi[W[2]] <= M.hi[P_[2]]
    quiets = [W for W in GL.windows if quiet[W]]
    cnt = {'D1': 0, 'D2': 0, 'D3': 0}
    for b, lst in byn.items():
        lst.sort(key=lambda W: W[1])
        for i in range(len(lst)-1):
            W, V_ = lst[i], lst[i+1]
            if not (loud[W] or loud[V_]): continue
            other = V_ if loud[W] else W
            ty = None
            if loud[W] and loud[V_]:
                # a quiet long window that contains exactly one of W,V: ancestors
                def ancs(X):
                    out = set(); Z = X
                    while Z is not None:
                        if quiet[Z]: out.add(Z)
                        Z = GL.par[Z]
                    return out
                if ancs(W) ^ ancs(V_): ty = 'D3'
            elif mild[other]: ty = 'D1'
            else:
                assert not haslarge[other]; ty = 'D2'
            if ty:
                cnt[ty] += 1
                SL += (GL.rS[W]+GL.rS[V_])/GL.L
    rec('6.7(tau-free)', SL, lam**2/A2**2*B + 40*RR, info)
    rec('RfrakR0/B', RR, B, info); rec('RfrakL/B', RL, R**(-k0/2)*B, info)
    if verbose:
        print(seed, 'loud', sum(loud.values()), 'mild', sum(mild.values()), 'of', len(GL.VN), 'large', sum(large.values()), 'tops', len(tops), 'exits', len(exits), cnt, 'quiet', sum(quiet.values()), len(GL.windows))
    return cnt, sum(loud.values())

if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7])
    n0, n1 = int(sys.argv[7]), int(sys.argv[8])
    M = Model(m, R, N, Np)
    t0 = time.time()
    tot = {'D1': 0, 'D2': 0, 'D3': 0}; nl = 0
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+10**6)
        A2 = float(rng.choice([1/8, 1/16, 1/32]))
        eps1 = A2/(4*R**3) if rng.random() < 0.5 else float(rng.uniform(0.02, 0.5))
        kap = eps1/R**lam
        ns = lam+1
        while 4*R**(-ns) >= min(kap, A2): ns += 1
        c, l = run(M, seed, S, lam, kap, A2, ns)
        for k in c: tot[k] += c[k]
        nl += l
    print('params', sys.argv[1:], 'time', round(time.time()-t0, 1), 'L-pairs', tot, 'loud', nl)
    for k in sorted(MAXR): print('  %-22s max ratio %.4f  seed %s' % (k, MAXR[k][0], MAXR[k][1]))

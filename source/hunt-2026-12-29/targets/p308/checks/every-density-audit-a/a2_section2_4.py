# Independent check of the formulas of Sections 2 and 4 and of (5.1) at 256 bits (python-flint, ball arithmetic).
# Small cells (L = 6, corners cut at level 3 or 4); the identities do not depend on K = 20.
import random, itertools, math, sys
from flint import acb_mat, acb, arb, ctx
from geom import Shape, nb, CORN
ctx.prec = 256
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
I = acb(0, 1)
def mat(r, c): return acb_mat(r, c)
def mx(M): return max(float(abs(M[i, j]).upper()) for i in range(M.nrows()) for j in range(M.ncols()))
def l2(M): return math.sqrt(sum(float(abs(M[i, j]).upper())**2 for i in range(M.nrows()) for j in range(M.ncols())))
def sub(M, r, c):
    N = mat(len(r), len(c))
    for i, a in enumerate(r):
        for j, b in enumerate(c): N[i, j] = M[a, b]
    return N
def opnorm(M):
    import numpy as np
    A = np.array([[complex(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())])
    return np.linalg.norm(A, 2)

L, K = 6, 3
worst = {}
def rec(name, val): worst[name] = max(worst.get(name, 0), val)

for trial in range(6):
    ks = {c: K+random.randint(0, 1) for c in CORN}
    sh = Shape(L, ks)
    Q = Shape(L, {c: K for c in CORN})
    B = L+3
    box = [(a, b) for a in range(-B, B+1) for b in range(-B, B+1)]
    extra = [('e', i) for i in range(6)]           # extra exterior sites with random bonds: arbitrary graph outside
    Lam = box+extra
    idx = {x: i for i, x in enumerate(Lam)}
    n = len(Lam)
    bonds = set()
    for x in box:
        for y in nb(x):
            if y in idx:
                if x in Q.Vs or y in Q.Vs or random.random() < 0.8:
                    bonds.add(frozenset((x, y)))
    out = [x for x in box if x not in Q.Vs and all(y not in Q.Vs for y in nb(x))]
    for e in extra:
        for x in random.sample(out, 3): bonds.add(frozenset((e, x)))
    # design from Section 7 with q = 3 (values only real here)
    E = random.uniform(-3, 3)
    q = 3
    while True:
        a_ = E+random.uniform(-3.5, 3.5)
        th = math.acos((E-a_)/4)
        Cq = [math.cos(th*(j-q/2)) for j in range(q)]
        if min(abs(c) for c in Cq) > 0.2 and abs(a_-E) > 0.3: break
    nu, u = 0.7, random.uniform(-0.3, 0.3)
    s_ = [1 if Cq[j]*Cq[(j+1) % q] > 0 else -1 for j in range(q)]
    f_ = [0.5*sum((-1)**i*s_[(j+i) % q] for i in range(q)) for j in range(q)]
    E, nuA, uA = arb(E), arb(nu), arb(u)
    def psih(x):
        j = (x[0]+x[1]+1) % q
        return (-nuA*max(abs(x[0]), abs(x[1]))).exp()*arb(Cq[j])*(uA*arb(f_[j])).exp()
    psi = {x: psih(x)/psih((0, 0)) for x in [(a, b) for a in range(-L-2, L+3) for b in range(-L-2, L+3)]}
    v0 = {x: E-sum((psi[y] for y in nb(x)), arb(0))/psi[x] for x in Q.V}
    eps = (-nuA*L).exp(); sig = eps**2; s0 = eps*eps.sqrt()
    s = s0*arb(random.uniform(-1, 1))
    c0 = E+(1+s)*(v0[(0, 0)]-E)
    psis = {x: (1+s)*psi[x] for x in psi}; psis[(0, 0)] = arb(1)
    NN = nb((0, 0))
    v0s = {x: v0[x]+(s/((1+s)*psi[x]) if x in NN else 0) for x in Q.V}
    # (4.1)
    for x in Q.V:
        val = sum((psis[y] for y in nb(x)), arb(0))+((v0s[x] if x != (0, 0) else c0)-E)*psis[x]
        rec('(4.1)', float(abs(val).upper()))
    # potentials: admissible in V*, random on Q\V and outside
    w = {x: arb(1e-4)*(-2*nuA*(L-max(abs(x[0]), abs(x[1])))).exp() for x in Q.V}
    v = {}
    for x in Lam:
        if x == (0, 0): v[x] = c0
        elif x in sh.Vs: v[x] = v0s[x]+w[x]*arb(random.uniform(-1, 1))
        else: v[x] = E+arb(random.uniform(-6, 6))
    ports = [((0, 0), sig)]+[(x, arb(10)**arb(random.uniform(-4, 0.5))) for x in random.sample([y for y in Lam if y not in Q.Vs], 5)]
    D = mat(n, n)
    for bd in bonds:
        x, y = tuple(bd); D[idx[x], idx[y]] = 1; D[idx[y], idx[x]] = 1
    for x in Lam: D[idx[x], idx[x]] = acb(v[x]-E)
    for (x, st) in ports: D[idx[x], idx[x]] = D[idx[x], idx[x]]-I*st
    G = D.inv()
    # exterior of V
    ext = [x for x in Lam if x not in sh.Vs]
    T = sub(D, [idx[x] for x in ext], [idx[x] for x in ext])
    M = mat(len(sh.Z), len(ext))
    for i, z in enumerate(sh.Z):
        for j, y in enumerate(ext):
            if frozenset((z, y)) in bonds: M[i, j] = 1
    Ti = T.inv(); T1i = (T-I*(M.transpose()*M)).inv()
    Th = M*Ti*M.transpose(); K1 = M*T1i*M.transpose()
    one = mat(len(sh.Z), len(sh.Z))
    for i in range(len(sh.Z)): one[i, i] = 1
    rec('(2.3a)', mx((one-I*Th)*K1-Th))
    assert opnorm(K1) <= 1+1e-12 and opnorm((one-I*Th).inv()) <= 1+1e-12
    Vix = {x: i for i, x in enumerate(sh.V)}
    nV = len(sh.V)
    zi = [Vix[z] for z in sh.Z]
    DV = sub(D, [idx[x] for x in sh.V], [idx[x] for x in sh.V])
    DT = mat(nV, nV)
    for i in range(nV):
        for j in range(nV): DT[i, j] = DV[i, j]
    for i, a in enumerate(zi):
        for j, b in enumerate(zi): DT[a, b] = DT[a, b]-Th[i, j]
    eV = [idx[x] for x in sh.V]
    uu = sub(G, eV, [idx[(0, 0)]])*sig.sqrt()
    rhs = mat(nV, 1); rhs[Vix[(0, 0)], 0] = sig.sqrt()
    rec('(2.4u)', mx(DT*uu-rhs))
    # one source j
    for (xj, sj) in ports[1:3]:
        hj = mat(len(ext), 1); hj[ext.index(xj), 0] = sj.sqrt()
        r = M*T1i*hj
        rec('(2.3b)', mx(M*Ti*hj-(one-I*Th)*r))
        yv = sub(G, eV, [idx[xj]])*sj.sqrt()
        rr = (one-I*Th)*r
        rhs2 = mat(nV, 1)
        for i, a in enumerate(zi): rhs2[a, 0] = -rr[i, 0]
        rec('(2.4y)', mx(DT*yv-rhs2))
        t = sig.sqrt()*yv[Vix[(0, 0)], 0]
        # Lemma 2.1(a)
        Zp = set(sh.Z)|set(sh.Z1)
        C1 = max(abs(float((v[z]-E).mid())) for z in sh.Z)
        un = math.sqrt(sum(float(abs(uu[Vix[x], 0]).upper())**2 for x in Zp))
        assert float(abs(t).upper()) <= (5+C1)*l2(r)*un*(1+1e-10)
        # Section 4
        Vst = [x for x in sh.V if x != (0, 0)]
        vix = [Vix[x] for x in Vst]
        N = sub(DT, vix, vix)
        Gv = N.inv()
        p = mat(len(Vst), 1)
        for x in NN: p[Vst.index(x), 0] = 1
        Vos = [x for x in sh.Vo if x != (0, 0)]
        ro = [Vst.index(x) for x in Vos]; rz = [Vst.index(x) for x in sh.Z]
        Ao = sub(N, ro, ro); Aoi = Ao.inv()
        Bm = sub(N, rz, ro)
        GZZ = sub(Gv, rz, rz)
        rec('(4.4a)', mx(sub(Gv, ro, rz)+Aoi*Bm.transpose()*GZZ))
        rec('(4.4b)', mx(sub(Gv, ro, ro)-Aoi-Aoi*Bm.transpose()*GZZ*Bm*Aoi))
        po = sub(p, ro, [0])
        phi = -1*(Aoi*po)
        bv = Bm*phi
        Gp = Gv*p
        rec('(4.6a)', mx(-1*sub(Gp, ro, [0])-phi-Aoi*Bm.transpose()*GZZ*bv))
        rec('(4.6b)', mx(-1*sub(Gp, rz, [0])+GZZ*bv))
        pGp = (p.transpose()*Gp)[0, 0]
        rec('(4.6c)', float(abs(pGp-(po.transpose()*Aoi*po)[0, 0]-(bv.transpose()*GZZ*bv)[0, 0]).upper()))
        rrs = mat(len(Vst), 1)
        for i, a in enumerate(rz): rrs[a, 0] = rr[i, 0]
        z = -1*(Gv*rrs)
        g = sig*G[idx[(0, 0)], idx[(0, 0)]]
        rec('(4.7g)', float(abs(g-sig/(c0-E-I*sig-pGp)).upper()))
        X = (E+pGp-c0)/sig
        rec('(4.7X)', float(abs(g*(X+I)+1).upper()))
        fz = (p.transpose()*z)[0, 0]/eps
        rec('(4.7t)', float(abs(t+g*fz).upper()))
        # t = S_ja/(2i): by definition of S; check with G
        rec('(2.1)', float(abs(t-sig.sqrt()*sj.sqrt()*G[idx[xj], idx[(0, 0)]]).upper()))
        # z = -ir - G(1-i(A+v-E)) r
        AvE = mat(len(Vst), len(Vst))
        for i, x in enumerate(Vst):
            for jx, y in enumerate(Vst): AvE[i, jx] = DV[Vix[x], Vix[y]]
        rs = mat(len(Vst), 1)
        for i, a in enumerate(rz): rs[a, 0] = r[i, 0]
        z2 = -1*I*rs-Gv*(rs-I*(AvE*rs))
        rec('(z)', mx(z-z2))
        rec('(p^Tz)', float(abs((p.transpose()*z)[0, 0]-(bv.transpose()*sub(z, rz, [0]))[0, 0]).upper()))
        # Lemma 2.1(b) for z
        zn = math.sqrt(sum(float(abs(z[Vst.index(x), 0]).upper())**2 for x in Zp))
        assert l2(r) <= (5+C1)*zn*(1+1e-10)
        # E + p^T Ao^-1 p - c_s = phi^T h ; (4.3)
        h = mat(len(Vos), 1)
        psz = mat(len(sh.Z), 1)
        for i, zz in enumerate(sh.Z): psz[i, 0] = acb(psis[zz])
        BTp = Bm.transpose()*psz
        for i, x in enumerate(Vos): h[i, 0] = BTp[i, 0]-(v[x]-v0s[x])*psis[x]
        dif = mat(len(Vos), 1)
        for i, x in enumerate(Vos): dif[i, 0] = phi[i, 0]-psis[x]
        rec('(4.3)', mx(Ao*dif-h))
        lhs = E+(po.transpose()*Aoi*po)[0, 0]-c0
        rec('(cal)', float(abs(lhs-(phi.transpose()*h)[0, 0]).upper()))
        if (xj, sj) == ports[1]:
            print('trial', trial, 'eps %.2e' % float(eps.mid()), '|E+p^T A^-1 p - c_s|/eps^2 = %.2e' % (float(abs(lhs).mid())/float(sig.mid())),
                  '|b_v|/eps = %.2e' % (l2(bv)/float(eps.mid())), '||A°^-1|| = %.2e' % opnorm(Aoi), '|X| = %.2e' % float(abs(X).mid()))
        # Lemma 2.3 and (5.1) at some x in Z and at an interior x
        for x in [random.choice(sh.Z), random.choice(Vos)]:
            if x in NN: continue
            ix = Vix[x]
            keep = [i for i in range(nV) if i != ix]
            Dk = sub(DT, keep, keep).inv()
            col = sub(DT, keep, [ix])
            ww = -1*(Dk*col)
            wfull = mat(nV, 1); wfull[ix, 0] = 1
            for i, kk in enumerate(keep): wfull[kk, 0] = ww[i, 0]
            zeta = v[x]-(DT*wfull)[ix, 0]
            rec('(2.5u)', float(abs(uu[ix, 0]-sig.sqrt()*wfull[Vix[(0, 0)], 0]/(v[x]-zeta)).upper()))
            w0 = wfull[Vix[(0, 0)], 0]
            assert (zeta.imag-sig*(w0.real**2+w0.imag**2)).lower() >= -1e-30
            if x in sh.Zs:
                kst = [i for i in range(len(Vst)) if Vst[i] != x]
                Gx = sub(N, kst, kst).inv()
                wh = -1*(Gx*sub(N, kst, [Vst.index(x)]))
                pk = sub(p, kst, [0])
                fw = (pk.transpose()*wh)[0, 0]/eps
                br = c0-E-I*sig-(pk.transpose()*Gx*pk)[0, 0]
                rec('(root w0)', float(abs(br*w0+(pk.transpose()*wh)[0, 0]).upper()))
                low = (fw.real**2+fw.imag**2)*sig**2/(br.real**2+br.imag**2)
                assert (zeta.imag-low).lower() >= -1e-30
print({k: '%.1e' % v for k, v in worst.items()})

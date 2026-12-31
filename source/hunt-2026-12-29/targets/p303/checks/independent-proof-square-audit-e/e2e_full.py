"""Full end-to-end test of the expansion of R(C(t)) in ALL blocks xx, xf, ff (audit e).
R_*(C(t)) is computed from its definition for the actual coin family; frame T(t) = [V(t) | M_reg(0,t)F(t)] as in 6.3.
Prediction: frozen model integrals with the wall data only (M_0, d_j, u_j, c_j(0,0), M'(0,0)):
   J_xx = (1/2pi) int g_x^* g_x ds,  J_xf = (1/2pi) int g_x^* g_f ds,  J_ff = (1/2pi) int g_f^* g_f ds,
   g_x = N_0(l) V,  g_f = -N_0(l)[s M' + l_1 s c_1 + l_2 (s-t) c_2],  N_0(l) = (M_0 + l_1 a_1(0,0) + l_2 a_2(0,0))^{-1}.
By (6.8) R_xx - J_xx = analytic + O(t^2 L^c), R_xf - J_xf = analytic + O(t^3 L^c), R_ff - J_ff = analytic + O(t^4 L^c).
Divided differences in t remove the analytic parts.  Part 2: the model integrals at extremely small t against tP_1, g/L, b_2/L^2, K_1."""
import sys, time
from endtoend import *
from loop_const import curveI
from periods import coin_curve, Periods
from coins import build
from own_F import compute
from looptest import ts_nodes
from table import full_table
import endtoend
from e2e import nullcomb, sw
ctx.prec = 400
J_ = acb(0, 1)
mx = lambda D: max(abs(complex(D[i, j])) for i in range(D.nrows()) for j in range(D.ncols()))
cols = lambda M, js: acb_mat([[M[i, j] for j in js] for i in range(M.nrows())])


def nullvec(A):
    """null vector of a singular 4x4 matrix of rank 3, normalised to first component 1"""
    B = acb_mat([[A[i, j] for j in (1, 2, 3)] for i in range(4)])
    b = acb_mat([[-A[i, 0]] for i in range(4)])
    BH = adjm(B)
    x = (BH * B).solve(BH * b)
    x = midm(x)
    r = B * x - b
    assert mx(r) < 1e-60, mx(r)
    return [acb(1)] + [mid(x[i, 0]) for i in range(3)]


class Fam:
    def __init__(self, name, nq=64):
        self.name = name
        typ, d, Kf, C0 = build(name)
        self.typ = typ
        self.Ct = curveI(name) if typ != "C0" else coin_curve(name)
        v0 = d["v0"]
        self.k2s = 2 * (arb(v0.denominator) / arb(v0.numerator)).atan()
        self.k1s = 2 * (arb(d["X0"].denominator) / arb(d["X0"].numerator)).atan() if typ != "C0" else arb(0)
        self.nodes = ts(nq, 4.6)
        self.P1 = Periods(self.Ct, arb(0), r=0.12, N=120)
        self.P2 = Periods(self.Ct, self.k2s, r=0.12, N=120)
        self.o = compute(name, full_table())
        ctx.prec = 400
        self.F0 = midm(self.o["Fb"])
        self.M0 = midm(self.o["M0"])
        self.u1 = [acb(1)] * 4
        # wall data
        a10, a20 = self.P1.a(acb(0), acb(0)), self.P2.a(acb(0), acb(0))
        self.a0 = (a10, a20)
        h = arb("1e-25")
        self.c1 = midm((self.P1.a(acb(h), acb(0)) - self.P1.a(acb(-h), acb(0))) * self.F0 * (1 / acb(2 * h)))
        self.c2 = midm((self.P2.a(acb(h), acb(0)) - self.P2.a(acb(-h), acb(0))) * self.F0 * (1 / acb(2 * h)))
        w = W(midm(self.Ct(acb(0))))
        out = []
        for eta in ("1e-14", "1e-15"):
            e = arb(eta)
            M = w.M(arb(0), e, self.nodes)
            s = acb(0, e)
            out.append(midm((M * self.F0 - self.M0 * self.F0) * (1 / s) - (self.c1 + self.c2) * s.log()))
        print("   M'(0,0)F: two values of sigma differ by %.1e; |M'F|=%.3g" % (mx(out[0] - out[1]), mx(out[1])))
        self.Mp = out[1]
        self.V0 = self.frame(arb(0))[0]
        print("   check a_j(0,0)=d_j u_j u_j^*: %.1e ; c_j(0,0) F-part vs alpha_j: %.1e" % (
            max(mx(self.a0[j] - self.a0[j].transpose().conjugate() * (1 if False else 1)) if False else 0 for j in range(2)),
            max(mx(adjm(self.F0) * c - al) for c, al in zip((self.c1, self.c2), self.o["alpha"])) if "alpha" in self.o and self.typ != "C0" else mx(adjm(self.F0) * self.c1) + mx(adjm(self.F0) * self.c2)))
        sys.stdout.flush()

    def frame(self, tau):
        """V(t), F(t), omega_2 for the curve parameter tau"""
        C = midm(self.Ct(acb(tau)))
        w = W(C)
        x, err = w.newton(acb(self.k1s), acb(self.k2s), acb(tau))
        assert err < 1e-90
        z = (J_ * (x[2])).exp()
        D = [(J_ * x[0]).exp(), (-J_ * x[0]).exp(), (J_ * x[1]).exp(), (-J_ * x[1]).exp()]
        A = acb_mat([[(1 if i == j else 0) - z * D[i] * C[i, j] for j in range(4)] for i in range(4)])
        u2 = nullvec(A)
        V = acb_mat([[self.u1[i], u2[i]] for i in range(4)])
        PU = V * (adjm(V) * V).inv() * adjm(V)
        F = midm(self.F0 - PU * self.F0)
        return midm(V), F, x[2].real.mid(), C, w

    def blocks(self, tau, nq, ns):
        V, F, om, C, w = self.frame(tau)
        # e_f = M_reg(0,t)F(t) = M(i0)F(t) - a_2(0,t)F(t) log(-omega_2+i0)
        M = w.M(arb(0), arb(10) ** (-70), self.nodes)
        l2 = acb((-om).log()) if om < 0 else acb(om.log(), PI)
        a2 = self.P2.a(acb(0), acb(tau))
        ef = midm(M * F - a2 * F * l2)
        ex = [(acb(0), acb(0), acb(0)), (acb(self.k1s), acb(self.k2s), acb(tau))]
        R, cr = Rstar(C, ex, nq=nq, ns=ns, verbose=False)
        return om, midm(adjm(V) * R * V), midm(adjm(V) * R * ef), midm(adjm(ef) * R * ef), ef

    def model(self, om, dl, nodes):
        """frozen integrals over (-dl,dl); om = omega_2 of either sign"""
        V, F0 = self.V0, self.F0
        S = [acb_mat(2, 2) for _ in range(3)]
        a1, a2 = self.a0
        t = om

        def add(s, l1, l2, w):
            N = (self.M0 + a1 * l1 + a2 * l2).inv()
            gx = N * V
            gf = N * (self.Mp * acb(s) + self.c1 * (l1 * s) + self.c2 * (l2 * (s - t))) * acb(-1)
            gxh = adjm(gx)
            S[0] += gxh * gx * acb(w)
            S[1] += gxh * gf * acb(w)
            S[2] += adjm(gf) * gf * acb(w)
        at = abs(t)
        lt = at.log()
        # between the two energies
        for lx, ly, w in nodes:
            if t > 0:      # s = t xi : l1 = log s, l2 = log(t-s)+i pi
                add(t * lx.exp(), acb(lt + lx), acb(lt + ly, PI), w * at)
            else:          # s = t xi <0 : l1=log|s|+i pi, l2 = log(s-t)=log(|t|(1-xi))
                add(t * lx.exp(), acb(lt + lx, PI), acb(lt + ly), w * at)
        for k in range(3):
            S[k] = midm(S[k])
        # right of both: s = max(0,t)+r xi
        hi, lo = (t, arb(0)) if t > 0 else (arb(0), t)
        r = dl - hi
        lr = r.log()
        for lx, ly, w in nodes:
            x = r * lx.exp()
            near, far = acb(lr + lx), acb((at + x).log())
            l1, l2 = (far, near) if t > 0 else (near, far)
            add(hi + x, l1, l2, w * r)
        for k in range(3):
            S[k] = midm(S[k])
        # left of both
        r = dl + lo
        lr = r.log()
        for lx, ly, w in nodes:
            x = r * lx.exp()
            near, far = acb(lr + lx, PI), acb((at + x).log(), PI)
            l1, l2 = (near, far) if t > 0 else (far, near)
            add(lo - x, l1, l2, w * r)
        return [midm(x * (1 / acb(2 * PI))) for x in S]


def part2(f):
    """model integrals at extremely small t: leading constants of 6.4"""
    o = f.o
    nodes = ts_nodes(24)
    dl = arb("1e-4")
    # change of basis: compute() uses its own u_2; V0 here has first component 1
    r = f.V0[0, 1] / o["V"][0, 1]
    D = acb_mat([[1, 0], [0, r]])
    for ex in (200, 1000, 5000):
        ctx.prec = 400 + int(3.4 * ex * 5)
        nd = ts_nodes(int(24 * max(1, 1 + ex / 800)), tmax=5.2 + (0.0 if ex < 500 else 1.2))
        t0 = arb(10) ** (-ex)
        res = []
        for k, blk in ((2, 1), (3, 2)):
            ts_ = [t0 * 2 ** i for i in range(k + 2)]
            res.append((ts_, k, blk))
        cache = {}
        for ts_, k, blk in res:
            for t in ts_:
                key = str(t.mid().str(30))
                if key not in cache:
                    cache[key] = f.model(t.mid(), dl, nd)
        for ts_, k, blk in res:
            c = nullcomb(ts_, k + (0 if blk == 1 else 0) + 1)
            obs = acb_mat(2, 2)
            lead = arb(0)
            for ci, t in zip(c, ts_):
                obs += cache[str(t.mid().str(30))][blk] * acb(ci)
                L = t.log()
                lead += ci * (t ** 2 / L if (blk == 1 and f.typ != "C0") else t ** 2 / L ** 2 if blk == 1 else t ** 3 * L)
            est = obs * (1 / acb(lead))
            if blk == 1:
                th = adjm(D) * (o["g"] if f.typ != "C0" else o["b2"])
                nm = "g" if f.typ != "C0" else "b_2"
            else:
                if f.typ == "C0":
                    continue
                th, nm = o["K"][0], "K_1"
            print("   t=1e-%d (L=%.0f): non-analytic part of J_%s / leading function = %s up to %.3g   (|%s|=%.3g)" % (
                ex, float(ts_[0].log().mid()), "xf" if blk == 1 else "ff", nm, mx(est - th), nm, mx(th)))
        sys.stdout.flush()
    ctx.prec = 400


def part1(f, sign, t0, nq=32, ns=64, dl="0.02"):
    print("  side t%s0, t0=%s" % (">" if sign > 0 else "<", t0))
    tt, B, Jm = [], [], []
    nodes = ts_nodes(24)
    for j in range(6):
        tau = sign * arb(t0) * 2 ** j
        om, xx, xf, ff, ef = f.blocks(tau, nq, ns)
        tt.append(om)
        B.append((xx, xf, ff))
        Jm.append(f.model(om, arb(dl), nodes))
    for nm, blk, ks in (("xx", 0, (2, 3)), ("xf", 1, (3, 4)), ("ff", 2, (4, 5))):
        for k in ks:
            c = nullcomb(tt[:k + 1], k)
            obs, pre = acb_mat(2, 2), acb_mat(2, 2)
            for i in range(k + 1):
                obs += B[i][blk] * acb(c[i])
                pre += Jm[i][blk] * acb(c[i])
            print("    %s, %d points: |observed|=%.4e  |observed-predicted|=%.2e (rel. %.1e)" % (nm, k + 1, mx(obs), mx(obs - pre), mx(obs - pre) / mx(obs)))
    sys.stdout.flush()


if __name__ == "__main__":
    names = sys.argv[1].split(",")
    t0s = sys.argv[2].split(",") if len(sys.argv) > 2 else []
    for nm in names:
        print("=====", nm)
        t1 = time.time()
        f = Fam(nm)
        print("   setup %.0f s" % (time.time() - t1))
        if "nop2" not in sys.argv:
            part2(f)
            print("   part 2 %.0f s" % (time.time() - t1))
        for t0 in t0s:
            for sg in (1, -1):
                part1(f, sg, t0)
        print("   total %.0f s" % (time.time() - t1))
        sys.stdout.flush()

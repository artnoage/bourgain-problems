"""End-to-end test (audit e): R_*(C(t)) of the actual coin family near the pair wall, computed from the definition to about 22 digits,
against  V^*R_*V = rho_0+rho_1 t+rho_2 t^2 + t P_1(log t) + O(t^2/L^2).  Divided differences eliminate 1,t (3 points) or 1,t,t^2 (4 points).
P_1 is computed from delta_1 (difference equation) with A', G_W, d_j of the wall coin; for t<0 with the exchanged order."""
import sys, time
from endtoend import *
from loop_const import curveI
from periods import coin_curve
from coins import build
from looptest import local_data, Model, Phi_matrices, ts_nodes
from table import full_table
import endtoend
ctx.prec = 400
mx = lambda D: max(abs(complex(D[i, j])) for i in range(D.nrows()) for j in range(D.ncols()))
sw = lambda M: acb_mat([[M[1, 1], M[1, 0]], [M[0, 1], M[0, 0]]])


def nullcomb(ts_, k):
    """coefficients c_i (c_0=1) with sum c_i t_i^m=0, m=0..k-1, k+1 points: divided difference weights"""
    n = k + 1
    c = []
    for i in range(n):
        p = arb(1)
        for j in range(n):
            if j != i:
                p *= (ts_[i] - ts_[j]) / ts_[0]
        c.append(1 / p)
    return [x / c[0] for x in c]


def run(name, sign, t0s, nq=32, ns=64):
    typ, d, Kf, C0 = build(name)
    Ct = curveI(name) if typ != "C0" else coin_curve(name)
    v0 = d["v0"]
    k2s = 2 * (arb(v0.denominator) / arb(v0.numerator)).atan()
    k1s = 2 * (arb(d["X0"].denominator) / arb(d["X0"].numerator)).atan() if typ != "C0" else arb(0)
    E, M0, V, dd, Ap, Wm, GW = local_data(name)
    V = midm(V)
    T = full_table()
    if sign > 0:
        mod, Ph = Model(Ap, GW, dd), Phi_matrices(Ap, GW, dd, T)
    else:
        mod, Ph = Model(sw(Ap), sw(GW), dd[::-1]), Phi_matrices(sw(Ap), sw(GW), dd[::-1], T)
    nodes = ts_nodes(24)

    def tail(L, n=3):
        S = acb_mat(2, 2)
        for i in range(n):
            S += Ph[i] * (1 / L ** (3 + i))
        return S

    def P1(L, Jn=80):
        S = acb_mat(2, 2)
        for j in range(Jn):
            S -= mod.delta1(L + 2 * PI * J_ * j, nodes)
        return midm(S + tail(L + 2 * PI * J_ * Jn))
    J_ = acb(0, 1)
    print("=====", name, "side t%s0" % (">" if sign > 0 else "<"))
    for t0 in t0s:
        tt, Y = [], []
        for j in range(4):
            tau = sign * arb(t0) * 2 ** j
            C = midm(Ct(acb(tau)))
            ex = [(acb(0), acb(0), acb(0)), (acb(k1s), acb(k2s), acb(tau))]
            R, cr = Rstar(C, ex, nq=nq, ns=ns, verbose=False)
            w = W(C)
            x, err = w.newton(acb(k1s), acb(k2s), acb(tau))
            t = (sign * x[2].real).mid()
            tt.append(t)
            Q = adjm(V) * R * V
            Y.append(midm(Q if sign > 0 else sw(Q)))
        pr = [P1(acb(t.log())) for t in tt]
        for k in (2, 3):
            c = nullcomb(tt[:k + 1], k)
            obs = acb_mat(2, 2)
            pre = acb_mat(2, 2)
            as_ = [acb_mat(2, 2) for _ in range(3)]
            for i in range(k + 1):
                obs += Y[i] * acb(c[i])
                pre += pr[i] * acb(c[i] * tt[i])
                for n in range(3):
                    as_[n] += tail(acb(tt[i].log()), n + 1) * acb(c[i] * tt[i])
            print("  t0=%s, %d points: |observed|=%.4e  |observed-predicted|=%.2e (rel. %.1e); with the asymptotic series up to L^-3: %.1e, L^-4: %.1e, L^-5: %.1e" % (
                t0, k + 1, mx(obs), mx(obs - pre), mx(obs - pre) / mx(obs), *(mx(obs - a) / mx(obs) for a in as_)))
        print("     observed (1,2) entry", complex(obs[0, 1]), " predicted", complex(pre[0, 1]))
        print("     observed diagonal", complex(obs[0, 0]).real, complex(obs[1, 1]).real, " predicted", complex(pre[0, 0]).real, complex(pre[1, 1]).real)
        sys.stdout.flush()


if __name__ == "__main__":
    for nm in sys.argv[1].split(","):
        for sg in (1, -1):
            run(nm, sg, sys.argv[2].split(","))

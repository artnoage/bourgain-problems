"""Own computation of F_1..F_6 for the eight pair coins, both orders, in balls (audit e).
Everything from the definitions in Part 6 and 8.5; exact data from m0.py; (6.3) for alpha_j; Case II from the exact residues of case2_b.py
(which were confirmed by period integrals)."""
import sys
from flint import acb, arb, acb_mat, ctx
from m0 import exact_data, M0_ball, amat, A2
from looptest import Phi_matrices
from table import full_table
from coins import *
from gq import *
import case2_b as c2

ctx.prec = 300
PI = arb.pi()
J = acb(0, 1)


def adjm(M):
    return M.transpose().conjugate()


def arbq(f):
    f = Fr(f)
    return arb(f.numerator) / arb(f.denominator)


def swap2(M):
    return acb_mat([[M[1, 1], M[1, 0]], [M[0, 1], M[0, 0]]])


def text_u2(E):
    """normalisation of u_2 used in 8.3: (K_T+i) f eta~ in (A),(B); (1-C)u_2 = 2 i b in (C0)"""
    d = E["d"]
    if E["typ"] == "C0":
        return E["u2"], 1
    X0, v0 = G(d["X0"]), G(d["v0"])
    if E["typ"] == "A":
        e1, e2 = d["e"]
        w = [(-I) * G(e1) * g1[i] - I * G(e2) * g2[i] + G(Fr(g3[i], 2)) for i in range(4)]
        sc = 1
    else:
        z1, z2 = d["z"]
        # eta~ = conj z2 f1 - conj z1 f2 ; times sqrt2 to stay in Q(i)
        w = [z2.conj() * g1[i] - z1.conj() * g2[i] for i in range(4)]
        sc = 2  # true vector = this / sqrt 2
    KT = [X0, -X0, v0, -v0]
    u = [(KT[i] + I) * w[i] for i in range(4)]
    # proportional to the exact critical vector
    r = u[3] / E["u2"][3]
    assert all(u[i] == r * E["u2"][i] for i in range(4))
    return u, sc


def poly_mul(A, B, n):
    """matrix polynomials in lambda (list) of polynomials in xi (list): A[i][k]"""
    out = [dict() for _ in range(n)]
    for i, a in enumerate(A):
        for k, x in a.items():
            for j, b in enumerate(B):
                if i + j >= n:
                    break
                for l, y in b.items():
                    key = k + l
                    if key in out[i + j]:
                        out[i + j][key] += x * y
                    else:
                        out[i + j][key] = x * y
    return out


def Kfrak(D0, gram, X1, X2, S, weight, sign, n=4):
    """coefficients of K(lambda)=sum_{k>=1} K_k lambda^k from
       K'(l)(f,f) = sign*2*int weight(xi) Im< F D X1 D D0 f, F D X2 D D0 f> dxi,  D=(D0+l S(xi))^{-1};
       X1,X2,S : dict power of xi -> 2x2 matrix ; gram = F^*F"""
    Di = D0.inv()
    # D as series in lambda: D_k = (-1)^k (D0^-1 S)^k D0^-1
    Ds = [{0: Di}]
    for k in range(1, n):
        prev = Ds[-1]
        new = {}
        for a, x in S.items():
            for b, y in prev.items():
                v = Di * x * y * acb(-1)
                new[a + b] = new[a + b] + v if (a + b) in new else v
        Ds.append(new)
    one = [{0: D0}]
    A = poly_mul(poly_mul(poly_mul(Ds, [X1], n), Ds, n), one, n)
    B = poly_mul(poly_mul(poly_mul(Ds, [X2], n), Ds, n), one, n)
    AH = [{k: adjm(v) for k, v in a.items()} for a in A]
    BH = [{k: adjm(v) for k, v in a.items()} for a in B]
    GB = [{k: gram * v for k, v in b.items()} for b in B]
    GA = [{k: gram * v for k, v in b.items()} for b in A]
    P = poly_mul(AH, GB, n)
    Q = poly_mul(BH, GA, n)
    out = []
    for k in range(n):
        M = acb_mat(2, 2)
        for dct, sg in ((P[k], 1), (Q[k], -1)):
            for p, v in dct.items():
                # int xi^p weight(xi) dxi
                w = sum((arbq(c) / (p + q + 1) for q, c in weight.items()), arb(0))
                M += v * acb(w) * sg
        M = M * (acb(sign) / J)       # 2 Im = (1/i)(X^*Y - Y^*X)
        out.append(M * (acb(1) / (k + 1)))
    return out


def minors_vec(rows):
    """signed maximal minors of an (n-1) x n real matrix"""
    n = len(rows[0])
    out = []
    from flint import arb_mat
    for j in range(n):
        M = arb_mat([[r[k] for k in range(n) if k != j] for r in rows])
        out.append(M.det() * (-1) ** j)
    return out


def herm_row(M):
    return [M[0, 0].real, M[1, 1].real, 2 * M[0, 1].real, -2 * M[0, 1].imag]


def compute(name, T):
    E = exact_data(name)
    typ = E["typ"]
    M0 = M0_ball(E)
    u2t, sc = text_u2(E)
    n1, n2 = dot(E["u1"], E["u1"]).re, dot(E["u2"], E["u2"]).re
    n2t = dot(u2t, u2t).re
    # d_j for the vectors used: pi d_j |u_j|^2 is invariant
    d1 = A2(E["pid"][0]) / acb(PI)
    d2 = A2(E["pid"][1]) * acb(arbq(n2 / n2t)) / acb(PI)
    Vb = amat([[E["u1"][i], u2t[i]] for i in range(4)])
    F = c2.Fbasis([E["u1"], E["u2"]])
    Fb = amat(T_(F))
    gram = adjm(Fb) * Fb
    D0 = adjm(Fb) * M0 * Fb
    Mi = M0.inv()
    Ap = (adjm(Vb) * Mi * Vb).inv()
    W = Mi * Vb * Ap
    # equivalence with 6.4: W = V~ - F D0^{-1} F^* M0 V~ (F here not orthonormal, formula is basis independent)
    Vt = Vb * (adjm(Vb) * Vb).inv()
    W2 = Vt - Fb * D0.inv() * adjm(Fb) * M0 * Vt
    dW = max(abs(complex((W - W2)[i, j])) for i in range(4) for j in range(2))
    dA = max(abs(complex((adjm(Vt) * M0 * W - Ap)[i, j])) for i in range(2) for j in range(2))
    GW = adjm(W) * W
    Gff = adjm(Fb) * adjm(M0) * M0 * Fb
    Gxf = adjm(Vb) * M0 * Fb
    Gxx = adjm(Vb) * Vb
    out = dict(E=E, chkW=(dW, dA), d=(d1, d2), GW=GW, Gff=Gff, Gxf=Gxf, Gxx=Gxx, D0=D0, gram=gram, V=Vb, M0=M0, Ap=Ap, W=W, Fb=Fb)
    # Phi_k for both orders
    P12 = Phi_matrices(Ap, GW, [d1, d2], T)
    P21 = Phi_matrices(swap2(Ap), swap2(GW), [d2, d1], T)
    out["Phi12"], out["Phi21"] = P12, P21
    if typ != "C0":
        al = []
        for j, (u, X, v) in enumerate(((E["u1"], None, None), (E["u2"], E["d"]["X0"], E["d"]["v0"]))):
            Hh, ys = hess(E["C"], Tmat(X, v), u)
            dt = Hh[0][0] * Hh[1][1] - Hh[0][1] ** 2
            Hi = [[Hh[1][1] / dt, -Hh[0][1] / dt], [-Hh[0][1] / dt, Hh[0][0] / dt]]
            yy = [[dot(f, y) for f in F] for y in ys]
            S = zeros(2, 2)
            for a in range(2):
                for b in range(2):
                    S = add(S, scal(G(Hi[a][b]), outer(yy[a], yy[b])))
            al.append(amat(S) * (A2(E["pid"][j]) / acb(PI)))
        out["alpha"] = al
        S = {0: al[1] * acb(-1), 1: al[0] + al[1]}      # xi a1 - (1-xi) a2
        out["K"] = Kfrak(D0, gram, {0: al[0]}, {0: al[1]}, S, {1: 1, 2: -1}, 1)
        # closed form of K_1: (1/3) Im<D0^-1 a1 f, D0^-1 a2 f>
        Di = D0.inv()
        X, Y = Di * al[0], Di * al[1]
        K1 = (adjm(X) * gram * Y - adjm(Y) * gram * X) * (1 / (acb(6) * J))
        out["K1chk"] = c2.mx(K1 - out["K"][0])
        # (6.15) rows
        WF = adjm(W) * Fb * Di
        r1 = WF * al[1] * (J / 2 / d1.conjugate())
        r2 = WF * al[0] * (J / 2 / d2.conjugate())
        g = acb_mat([[r1[0, 0], r1[0, 1]], [r2[1, 0], r2[1, 1]]])
        out["g"] = g
    else:
        Ex, F_, t1, t2, q = c2.text_local(name)
        pre = 1 / (PI * abs(int(E["delta"])))
        first = [{k: amat(D[k]) * acb(pre) for k in "st"} for D in t1]
        second = [{k: amat(D[k]) * acb(pre) for k in D} for D in t2]
        betas = c2.gamma_beta(first, second, (1 / d1.real, 1 / d2.real))
        out["beta"] = betas
        b1 = {k: betas[0][k] for k in range(3)}
        b2 = {k: betas[1][k] for k in range(3)}
        S = {k: b1[k] + b2[k] for k in range(3)}
        out["K"] = Kfrak(D0, gram, b1, b2, S, {0: 1}, -1)
        tB = [[t1[1]["s"][0][0].conj(), t1[1]["s"][1][0].conj()], [t1[0]["s"][0][1].conj(), t1[0]["s"][1][1].conj()]]
        out["Bfr"] = tB
        BB = amat(tB) * acb(pre)
        D = acb_mat([[1 / d1, 0], [0, 1 / d2]])
        out["b2"] = adjm(D) * GW * D * BB * (J / 4)
    return out


def T_(F):
    return [[F[c][i] for c in range(2)] for i in range(4)]


def Fs(o):
    typ = o["E"]["typ"]
    r = {}
    r["F1"] = o["GW"][0, 1]
    for nm in ("Phi12", "Phi21"):
        rows = [herm_row(P) for P in o[nm]]
        n = minors_vec(rows)
        r["F2_" + nm[3:]] = n[0] * n[1] - n[2] ** 2 - n[3] ** 2
        # scaled rows: divide by the maximum norm
        import math
        sc = []
        for row in rows:
            m = max(abs(float(x.mid())) for x in row)
            sc.append(arb(m))
        r["F2n_" + nm[3:]] = r["F2_" + nm[3:]] / (sc[0] * sc[1] * sc[2]) ** 2
    K = o["K"]
    Gff = o["Gff"]
    Gi = Gff.inv()
    TT = Gi * K[0]
    r["F3"] = TT.det()
    if typ != "C0":
        X = K[0] - adjm(o["g"]) * o["Phi12"][0].inv() * o["g"]
        r["F4"] = X[0, 0] * Gff[1, 1] - X[1, 1] * Gff[0, 0]
        r["F4b"] = X[0, 1] * Gff[1, 1] - X[1, 1] * Gff[0, 1]
    else:
        b = o["Bfr"]
        r["F4"] = A2((b[0][0] * b[1][1] - b[0][1] * b[1][0]).conj())
    det2 = lambda A, B: A[0, 0] * B[1, 1] - A[0, 1] * B[1, 0]
    dk = [acb(0)]
    for k in (2, 3, 4):
        dk.append(sum((det2(K[i - 1], K[k - i - 1]) for i in range(1, k)), acb(0)))
    r["detK"] = dk
    rows = [herm_row(K[k]) + [-dk[k].real] for k in range(4)]
    n = minors_vec(rows)
    r["F5"] = n[0] * n[1] - n[2] ** 2 - n[3] ** 2
    sc = arb(1)
    for row in rows:
        sc = sc * max(abs(float(x.mid())) for x in row)
    r["F5n"] = r["F5"] / sc ** 2
    P3 = o["Phi12"][0]
    adjP = acb_mat([[P3[1, 1], -P3[0, 1]], [-P3[1, 0], P3[0, 0]]])
    PP = adjm(o["Gxf"]) * adjP * o["Gxf"]
    t0 = (Gi * PP).trace()
    t1 = (Gi * PP * TT).trace()
    F6 = t1 * t1 - t0 * t1 * TT.trace() + t0 * t0 * TT.det()
    r["F6raw"] = F6
    r["F6"] = F6 / (t0 * t0 * TT.det()) if typ != "C0" else F6
    r["trKH"] = TT
    return r


if __name__ == "__main__":
    T = full_table()
    TAB = {
        "SS+": (complex(0.01601, -0.0000207), -0.0020979, -0.00059316, -0.003183, -0.9536, 1.3073e-5, -150.6),
        "SS-": (complex(0.005649, 0.000573), 0.00017130, -9.7654e-5, -0.0001005, -0.4163, -1.16890, -1.072),
        "EE+": (complex(-0.03189, 0.01392), 0.0054564, 0.042186, -0.0001661, 0.02658, 6.6190e10, -13.89),
        "EE-": (complex(0.04248, -0.000796), -0.072361, -0.0019819, -0.008783, 0.8213, 946.82, -3781),
        "B>": (complex(-0.003111, 0.01083), 0.00029757, 0.00018694, -0.004834, 0.2296, 1.98843e-4, -18.49),
        "B<": (complex(0.002532, -0.008814), -0.0041380, -0.00014743, -0.004834, -0.6360, 2.2056, -18.49),
        "C+": (complex(-0.13696, 0.11648), -0.0079916, -0.0022681, -3.296e-5, complex(5.526, -1.539), -7.536e-5, 2.795e-5),
        "C-": (complex(-0.12961, 0.11581), -0.0012739, -0.011389, -1.397e-4, complex(2.394, -5.284), 0.009631, 6.232e-6),
    }
    for name in COINS:
        o = compute(name, T)
        r = Fs(o)
        t = TAB[name]
        f = lambda z: z.str(10) if isinstance(z, arb) else "%s + %s i" % (z.real.str(10), z.imag.str(10))
        print("=====", name, " W,A' check %.1e %.1e" % o["chkW"], (" K_1 closed form check %.1e" % o["K1chk"]) if "K1chk" in o else "")
        print("  F1 =", f(r["F1"]), "   table", t[0], " ratio", complex(r["F1"]) / t[0])
        print("  F2(12) =", f(r["F2_12"]), "  row-normalised", f(r["F2n_12"]), "  table", t[1], " ratio", float(r["F2_12"].mid()) / t[1])
        print("  F2(21) =", f(r["F2_21"]), "  row-normalised", f(r["F2n_21"]), "  table", t[2], " ratio", float(r["F2_21"].mid()) / t[2])
        print("  F3 =", f(r["F3"]), "  table", t[3])
        print("  F4 =", f(r["F4"]), "  table", t[4], " ratio", complex(r["F4"]) / t[4])
        print("  F5 =", f(r["F5"]), "  row-normalised", f(r["F5n"]), "  table", t[5], " ratio", float(r["F5"].mid()) / t[5])
        print("  F6 =", f(r["F6"]), "  table", t[6], " ratio", complex(r["F6"]) / t[6])
        for k in ("F1", "F2_12", "F2_21", "F3", "F4", "F5", "F6"):
            z = r[k]
            z = acb(z)
            assert not (z.real.contains(0) and z.imag.contains(0)), k
        print("  Hermitian: Phi", max(c2.mx(P - adjm(P)) for P in o["Phi12"] + o["Phi21"]), " K", max(c2.mx(P - adjm(P)) for P in o["K"]))
        sys.stdout.flush()
    print("ALL F_i != 0 certified by own balls")

"""Version 2, table of 8.5 (audit e): the normalisation paragraph of v2 is taken literally (gamma's and vectors as printed), it is checked
exactly in Q(i) that u_2 is the critical vector (T C u_2 = u_2; in (C0) also (1-C)u_2 = 2 i b), and all numbers of the table are read from the
text of INDEPENDENT-PROOF-SQUARE.md itself and compared with my own balls (own_F.py, 300 bits)."""
import re, sys
from own_F import *
import own_F

TXT = open("../../INDEPENDENT-PROOF-SQUARE.md", encoding="utf8").read().split("\n")
g = lambda a, b=0: G(Fr(a), Fr(b))
GAM = {"SS+": Fr(13, 8), "SS-": Fr(29, 8), "EE+": Fr(-24, 25), "EE-": Fr(8, 5), "B>": Fr(718, 245), "B<": Fr(-18, 5)}
VA = [g(1, -3), g(1, 3), g("-14/9", 2), g("-14/9", -2)]
VB = [g(1, 3), g(1, -3), g("9/5", "-12/5"), g(-3)]
VC = [g("5/4"), g("-3/4", -1), g("1/3", 1), g("1/3", -1)]


def u2_v2(name):
    if name[0] == "C":
        return VC
    v = VB if name[0] == "B" else VA
    return [GAM[name] * x for x in v]


def table_rows():
    rows = {}
    for l in TXT:
        m = re.match(r"\| \[(SS[+-]|EE[+-]|B[<>]|C[+-])\] \|(.*)\|\s*$", l)
        if m:
            c = [x.strip() for x in m.group(2).split("|")]
            assert len(c) == 6, c
            f2 = [x.strip() for x in c[1].split("/")]
            rows[m.group(1)] = [c[0], f2[0], f2[1]] + c[2:]
    assert len(rows) == 8
    return rows


def parse(s):
    out = []
    for m in re.finditer(r"([+-]?\d+\.?\d*)(e[+-]?\d+)?(i?)", s):
        x, e = m.group(1), m.group(2) or ""
        nd = len(x.split(".")[1]) if "." in x else 0
        ex = int(e[1:]) if e else 0
        out.append((Fr(x) * Fr(10) ** ex, Fr(10) ** (ex - nd), m.group(3)))
    return out


def check_vector(name):
    E = exact_data(name)
    C, d = E["C"], E["d"]
    u = u2_v2(name)
    if name[0] == "C":
        X, v = None, G(d["v0"])
        w = [G(1), G(1), (v + I) / (v - I), (v - I) / (v + I)]
        Cu = [sum((C[i][j] * u[j] for j in range(4)), G(0)) for i in range(4)]
        b = [G(0), G(0), G(1), G(-1)]
        assert all(u[i] - Cu[i] == 2 * I * b[i] for i in range(4))
    else:
        X, v = G(d["X0"]), G(d["v0"])
        w = [(X + I) / (X - I), (X - I) / (X + I), (v + I) / (v - I), (v - I) / (v + I)]
        Cu = [sum((C[i][j] * u[j] for j in range(4)), G(0)) for i in range(4)]
    assert all(w[i] * Cu[i] == u[i] for i in range(4)), name
    r = u[3] / E["u2"][3]
    assert all(u[i] == r * E["u2"][i] for i in range(4))
    return True


def main():
    T = full_table()
    rows = table_rows()
    bad = tot = 0
    old, M0b = own_F.exact_data, own_F.M0_ball
    for name in COINS:
        check_vector(name)
        u1h = [g("1/2")] * 4
        own_F.text_u2 = lambda E_, nm=name: (u2_v2(nm), 1)

        def ed(nm):
            X = dict(old(nm))
            X["u1"] = u1h
            p = X["pid"][0]
            X["pid"] = [tuple(4 * z for z in p) if isinstance(p, tuple) else p * G(4), X["pid"][1]]
            return X
        own_F.M0_ball = lambda E_: M0b(old(name))
        if name[0] == "C":
            own_F.exact_data = old
            o = compute(name, T)
            Vn = o["V"] * acb_mat([[acb(arb(1) / 2), 0], [0, 1]])
            Mi = o["M0"].inv()
            Ap = (adjm(Vn) * Mi * Vn).inv()
            W = Mi * Vn * Ap
            GW = adjm(W) * W
            d1, d2 = o["d"][0] * 4, o["d"][1]
            o["GW"], o["Ap"], o["d"] = GW, Ap, (d1, d2)
            o["Phi12"] = Phi_matrices(Ap, GW, [d1, d2], T)
            o["Phi21"] = Phi_matrices(swap2(Ap), swap2(GW), [d2, d1], T)
            o["Gxf"] = adjm(Vn) * o["M0"] * o["Fb"]
        else:
            own_F.exact_data = ed
            o = compute(name, T)
        own_F.exact_data, own_F.M0_ball = old, M0b
        R = Fs(o)
        vals = [R["F1"]]
        for nm in ("Phi12", "Phi21"):
            s = arb(1)
            for P in o[nm]:
                s = s * (abs(P[0, 1]) + abs(P[0, 0]) + abs(P[1, 1]))
            vals.append(R["F2_" + nm[3:]] / s ** 2)
        vals += [R["F3"], R["F4"]]
        K1 = o["K"][0]
        c = abs(K1[0, 1]) + abs(K1[0, 0]) + abs(K1[1, 1])
        rw = [[x / c ** (k + 1) for x in herm_row(o["K"][k]) + [-R["detK"][k].real]] for k in range(4)]
        n = minors_vec(rw)
        vals += [n[0] * n[1] - n[2] ** 2 - n[3] ** 2, R["F6"]]
        out = []
        for lab, v, t in zip(("F1", "F2(12)", "F2(21)", "F3", "F4", "F5", "F6"), vals, rows[name]):
            v = acb(v)
            ok = True
            for x, unit, im in parse(t):
                z = v.imag if im else v.real
                tot += 1
                # correct rounding: |z - x| < unit/2 in balls
                diff = abs(z - arbq(x))
                if not (diff < arbq(unit / 2)):
                    ok = False
                    bad += 1
            out.append("%s=%s%s %s" % (lab, v.real.str(9), "" if abs(float(v.imag.mid())) < 1e-40 else " + %s i" % v.imag.str(9), "ok" if ok else "MISMATCH with [%s]" % t))
            if not ok:
                print("   ", name, lab, "table", t, " value", v.real.str(20))
        print(name, "u_2 exact ok;", "; ".join(out))
        sys.stdout.flush()
    print("numbers of the table of v2 compared:", tot, " not correctly rounded:", bad)


main()

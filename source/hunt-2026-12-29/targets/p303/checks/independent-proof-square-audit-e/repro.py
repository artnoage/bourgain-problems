"""Reproduce ALL printed digits of the table of 8.5 from the own computation (own_F.py), after applying the author's normalisations:
 u_1=(1,1,1,1)/2, u_2 = vector printed by cert_poles.py (proportional to mine, checked exactly),
 rows of the 3x4 matrix divided by |P01|+|P00|+|P11|, rows of the 4x5 matrix divided by sc^(k+1), sc=|K1_01|+|K1_00|+|K1_11|."""
from own_F import *
import own_F

g = lambda a, b=0: G(Fr(a), Fr(b))
U2 = {
    "SS+": [g("13/8", "-39/8"), g("13/8", "39/8"), g("-91/36", "13/4"), g("-91/36", "-13/4")],
    "SS-": [g("29/8", "-87/8"), g("29/8", "87/8"), g("-203/36", "29/4"), g("-203/36", "-29/4")],
    "EE+": [g("-24/25", "72/25"), g("-24/25", "-72/25"), g("112/75", "-48/25"), g("112/75", "48/25")],
    "EE-": [g("8/5", "-24/5"), g("8/5", "24/5"), g("-112/45", "16/5"), g("-112/45", "-16/5")],
    "B>": [g("718/245", "2154/245"), g("718/245", "-2154/245"), g("6462/1225", "-8616/1225"), g("-2154/245", 0)],
    "B<": [g("-18/5", "-54/5"), g("-18/5", "54/5"), g("-162/25", "216/25"), g("54/5", 0)],
    "C+": [g("5/4"), g("-3/4", "-1"), g("1/3", "1"), g("1/3", "-1")],
    "C-": [g("5/4"), g("-3/4", "-1"), g("1/3", "1"), g("1/3", "-1")],
}
TAB = {
    "SS+": ("0.01601-0.0000207i", "-0.0020979", "-0.00059316", "-0.003183", "-0.9536", "1.3073e-5", "-150.6"),
    "SS-": ("0.005649+0.000573i", "0.00017130", "-9.7654e-5", "-0.0001005", "-0.4163", "-1.16890", "-1.072"),
    "EE+": ("-0.03189+0.01392i", "0.0054564", "0.042186", "-0.0001661", "0.02658", "6.6190e10", "-13.89"),
    "EE-": ("0.04248-0.000796i", "-0.072361", "-0.0019819", "-0.008783", "0.8213", "946.82", "-3781"),
    "B>": ("-0.003111+0.01083i", "0.00029757", "0.00018694", "-0.004834", "0.2296", "1.98843e-4", "-18.49"),
    "B<": ("0.002532-0.008814i", "-0.0041380", "-0.00014743", "-0.004834", "-0.6360", "2.2056", "-18.49"),
    "C+": ("-0.13696+0.11648i", "-0.0079916", "-0.0022681", "-3.296e-5", "5.526-1.539i", "-7.536e-5", "2.795e-5"),
    "C-": ("-0.12961+0.11581i", "-0.0012739", "-0.011389", "-1.397e-4", "2.394-5.284i", "0.009631", "6.232e-6"),
}
import re


def parse(s):
    """list of (value, half unit of last digit)"""
    out = []
    for m in re.finditer(r"([+-]?\d+\.?\d*)(e[+-]?\d+)?(i?)", s):
        x, e = m.group(1), m.group(2) or ""
        nd = len(x.split(".")[1]) if "." in x else 0
        out.append((float(x + e), 0.5000001 * 10 ** (-nd) * float("1" + e), m.group(3)))
    return out


def main():
    T = full_table()
    bad = 0
    tot = 0
    for name in COINS:
        E = exact_data(name)
        r = U2[name][3] / E["u2"][3]
        assert all(U2[name][i] == r * E["u2"][i] for i in range(4))
        u1h = [g("1/2")] * 4
        # override the vectors used in compute()
        own_F.text_u2 = lambda E_, nm=name: (U2[nm], 1)
        old = own_F.exact_data
        def ed(nm):
            X = dict(old(nm))
            X["u1"] = u1h
            # pi d_1 |u_1|^2 invariant: |u_1|^2 4 -> 1
            X["pid"] = [X["pid"][0] * G(4) if not isinstance(X["pid"][0], tuple) else tuple(4 * z for z in X["pid"][0]), X["pid"][1]]
            return X
        own_F.exact_data = ed
        M0b = own_F.M0_ball
        own_F.M0_ball = lambda E_: M0b(old(name))
        if name[0] == "C":
            # Case II: K_k do not depend on the scale of u_1; keep the original computation for K and take V-dependent parts rescaled
            own_F.exact_data = old
            o = compute(name, T)
            own_F.exact_data = ed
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
            o = compute(name, T)
        own_F.exact_data = old
        own_F.M0_ball = M0b
        R = Fs(o)
        vals = [R["F1"]]
        for nm in ("Phi12", "Phi21"):
            s = arb(1)
            for P in o[nm]:
                s = s * (abs(P[0, 1]) + abs(P[0, 0]) + abs(P[1, 1]))
            vals.append(R["F2_" + nm[3:]] / s ** 2)
        vals += [R["F3"], R["F4"]]
        K1 = o["K"][0]
        sc = abs(K1[0, 1]) + abs(K1[0, 0]) + abs(K1[1, 1])
        vals.append(R["F5"] / sc ** (2 * (1 + 2 + 3 + 4)) if False else F5_scaled(o, R, sc))
        vals.append(R["F6"])
        line = []
        for v, t in zip(vals, TAB[name]):
            v = acb(v)
            ok = True
            for (x, h, im) in parse(t):
                w = float((v.imag if im else v.real).mid())
                tot += 1
                if abs(w - x) > h:
                    ok = False
                    bad += 1
            line.append("%s %s [%s]" % (v.real.str(7, radius=False) + ("%+.6gi" % float(v.imag.mid()) if abs(float(v.imag.mid())) > 1e-40 else ""), "ok" if ok else "MISMATCH", t))
        print(name, "; ".join(line))
    print("compared numbers:", tot, " mismatches:", bad)


def F5_scaled(o, R, sc):
    dk = R["detK"]
    rows = [[x / sc ** (k + 1) for x in herm_row(o["K"][k]) + [-dk[k].real]] for k in range(4)]
    n = minors_vec(rows)
    return n[0] * n[1] - n[2] ** 2 - n[3] ** 2


main()

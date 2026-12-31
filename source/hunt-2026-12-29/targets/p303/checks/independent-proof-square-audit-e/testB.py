"""Class (B): dependence of F_1, F_3, F_6 on (mu,K_33) for fixed z, lambda, r_0 (audit e)"""
import coins
from coins import *
base = dict(coins.COINS)
extra = {
    "B>1": ("B", paramsB((1, G(h(1, 2), 1)), G(h(2, 7), h(1, 9)), 3)),
    "B>2": ("B", paramsB((1, G(h(1, 2), 1)), G(h(-3, 5), h(1, 2)), h(7, 2))),
    "B<1": ("B", paramsB((1, G(h(1, 2), 1)), G(h(2, 7), h(1, 9)), -2)),
}
coins.COINS.update(extra)
import m0, own_F, case2_b
from own_F import *
T = full_table()
for nm in ("B>", "B<", "B>1", "B>2", "B<1"):
    o = compute(nm, T)
    r = Fs(o)
    ev = o["E"]
    print("%-4s F1 %.8f%+.8fi |F1|=%.10f  F3 %.12f  F4 %.8f  F6 %.10f  F2(12) %.4e F2(21) %.4e F5n %.4e" % (nm, float(r["F1"].real.mid()), float(r["F1"].imag.mid()), abs(complex(r["F1"])),
          float(acb(r["F3"]).real.mid()), float(acb(r["F4"]).real.mid()), float(acb(r["F6"]).real.mid()), float(r["F2_12"].mid()), float(r["F2_21"].mid()), float(r["F5n"].mid())), " u2=", ev["u2"][:2])
print("comparison of M_0 for different (mu,K_33):")
O = {nm: compute(nm, T) for nm in ("B>", "B<", "B>1")}
a = O["B>"]
for nm in ("B<", "B>1"):
    b = O[nm]
    print(nm, "same u_2:", c2.mx(a["V"] - b["V"]), " |M_0-M_0'| =", c2.mx(a["M0"] - b["M0"]), " |F^*(M_0-M_0')F| =", c2.mx(adjm(a["Fb"]) * (a["M0"] - b["M0"]) * a["Fb"]),
          " |F^*(M_0-M_0')V| =", c2.mx(adjm(a["Fb"]) * (a["M0"] - b["M0"]) * a["V"]), " |V^*(M_0-M_0')F| =", c2.mx(adjm(a["V"]) * (a["M0"] - b["M0"]) * a["Fb"]),
          " d_1,d_1':", complex(a["d"][0]), complex(b["d"][0]), " d_2,d_2':", complex(a["d"][1]), complex(b["d"][1]), "alpha_2:", c2.mx(a["alpha"][1] - b["alpha"][1]), "alpha_1", c2.mx(a["alpha"][0] - b["alpha"][0]))

"""sanity check of the bounds (13.2) on data with a density ratio 1e4..1e5 (static, one t)"""
import sys, io, contextlib, numpy as np
sys.argv = ["far_places.py", "192", "1.5", sys.argv[1], "0", sys.argv[2]]
src = open("far_places.py").read().split("nn = np.linspace")[0]
exec(src)
mx = {"a": 0, "kmin": 9, "kmax": -9, "al": 0, "almin": 9, "Qb-Q": 9, "al-Qb": 9, "g": 0, "gam_min": 9, "gam_max": -9}
for n in np.linspace(np.log(s1), 0, 200):
    s = np.exp(n); c, h, G, al, Q = fields(s); q = qb(s)
    k = s * (D2 @ c); a = np.sqrt(s / c) * (D1 @ c); gam = 1 + k / 2 - a ** 2
    mx["a"] = max(mx["a"], abs(a).max()); mx["kmin"] = min(mx["kmin"], k.min()); mx["kmax"] = max(mx["kmax"], k.max())
    mx["al"] = max(mx["al"], al.max()); mx["almin"] = min(mx["almin"], al.min()); mx["Qb-Q"] = min(mx["Qb-Q"], (q - Q).min())
    mx["al-Qb"] = min(mx["al-Qb"], (al - q).min()); mx["g"] = max(mx["g"], np.sqrt((G ** 2).sum(0) / al ** 2).max())
    mx["gam_min"] = min(mx["gam_min"], gam.min()); mx["gam_max"] = max(mx["gam_max"], gam.max())
print("background", bg, {k_: float(f"{v_:.4g}") for k_, v_ in mx.items()}, " bounds: |a|<1.1547, -2<k<0.6667, 0<alpha<=17, Qbar>=Q, Qbar<=alpha, |g|<=1, 0<gamma<=1.3333")

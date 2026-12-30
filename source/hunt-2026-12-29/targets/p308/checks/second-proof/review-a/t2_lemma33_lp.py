# Lemma 3.3: adversarial search. h=1, v_2=0. For given (w, zeta, omega) the weight d=1-bhat*1_W is optimised by a linear
# programme:   maximise Re(e^{-i th} Phi) - lam*D   subject to  int_{|v|<=r}|d| <= 2 omega r (all r<=1), -1<=d<=1,
# where Phi = int_W bhat/((v-iw)(v-zeta)),  D = int_W bhat/|v-zeta|^2,  bhat=1-d on W (W=[-1,2] or [-2,1] or [-1.5,1.5]).
# Reported: sup of  (w/(pi Z'))|Phi|^2/D  /(omega + (w/h)^(1/2)),  i.e. a lower bound for the constant C_1.
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack, hstack, identity, csr_matrix
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
T0 = time.time()

def grid(w, xi, eta, lo, hi):
    r = 10 ** np.linspace(-7, 0.31, 60)
    pts = [0.0, lo, hi, -1.0, 1.0]
    for c, s in ((0, w), (xi, max(eta, 1e-7)), (xi, w), (0, abs(xi) + w)):
        pts += list(c + s * np.sinh(np.linspace(-9, 9, 45)))
    pts += list(r) + list(-r)
    g = np.unique(np.clip(pts, lo, hi))
    # merge very close points
    keep = [0]
    for i in range(1, len(g)):
        if g[i] - g[keep[-1]] > 1e-9 * max(1e-3, abs(g[i])):
            keep.append(i)
    return g[keep]

best = {}
records = []
cnt = 0
while time.time() - T0 < 105:
    w = 10 ** rng.uniform(-5, np.log10(1 / 16))
    om = 10 ** rng.uniform(-5, -2)
    typ = rng.integers(4)
    if typ == 0:
        xi = rng.choice([-1, 1]) * 10 ** rng.uniform(np.log10(w) - 1, 0.5); eta = 10 ** rng.uniform(-7, 0.5)
    elif typ == 1:
        xi = rng.choice([-1, 1]) * w * 10 ** rng.uniform(-1, 1.5); eta = om * (abs(xi) + w) * 10 ** rng.uniform(-3, 3)
    elif typ == 2:
        xi = rng.choice([-1, 1]) * 10 ** rng.uniform(-1, 0.4); eta = 10 ** rng.uniform(-6, 0)
    else:
        xi = 0.0; eta = w * 10 ** rng.uniform(-3, 3)
    lo, hi = [(-1., 2.), (-2., 1.), (-1.5, 1.5)][rng.integers(3)]
    zeta = xi + 1j * eta
    g = grid(w, xi, eta, lo, hi)
    a, b = g[:-1], g[1:]
    ln = b - a
    F = lambda p: np.log((b - p) / (a - p))
    cPhi = (F(zeta) - F(1j * w)) / (zeta - 1j * w) if abs(zeta - 1j * w) > 1e-12 else None
    if cPhi is None:
        continue
    cD = (np.arctan((b - xi) / eta) - np.arctan((a - xi) / eta)) / eta
    cZ = (np.arctan(b / w) - np.arctan(a / w)) / np.pi
    m = len(a)
    # constraints for |d| on |v|<=r ; nested sums; use d = dp - dm, dp,dm>=0
    rad = np.maximum(np.abs(a), np.abs(b))
    inside = rad <= 1 + 1e-12
    rs = np.unique(rad[inside])
    rs = rs[rs > 0]
    # to be rigorous for all r (not only grid radii) charge the full cell to the smaller radius: use min(|a|,|b|) as well
    rows, cols, vals, rhs = [], [], [], []
    A_rows = []
    order = np.argsort(rad)
    for i, r in enumerate(rs):
        idx = np.where((rad <= r * (1 + 1e-14)) & inside)[0]
        rows += [i] * len(idx); cols += list(idx); vals += list(ln[idx]); rhs.append(2 * om * r)
    C = coo_matrix((vals, (rows, cols)), shape=(len(rs), m)).tocsr()
    Aub = hstack([C, C]).tocsr()
    # upper bound for |d| cells: the constraint at intermediate radii is implied up to a factor (cells are short)
    base_Phi = np.sum(cPhi); base_D = np.sum(cD)
    for th in rng.uniform(0, 2 * np.pi, 2):
        for lam in (0, 1):
            ob = -np.real(np.exp(-1j * th) * cPhi)      # coefficient of d in Re(e^{-i th}Phi)
            sc = np.sqrt(np.abs(base_Phi) ** 2 / base_D ** 2) if lam else 0
            ob = ob + lam * sc * rng.choice([0.3, 1, 3, 10]) * cD    # d>0 lowers D
            res = linprog(np.concatenate([-ob, ob]) , A_ub=Aub, b_ub=np.array(rhs), bounds=[(0, 1)] * (2 * m), method='highs')
            if res.status != 0:
                continue
            d = res.x[:m] - res.x[m:]
            Phi = base_Phi - np.sum(cPhi * d); D = base_D - np.sum(cD * d); Z = np.sum(cZ * (1 - d))
            # recompute omega(h) of this d honestly at all cell boundaries and midpoints
            omh = 0
            cum = 0
            rr = np.concatenate([rs, 0.5 * (rs[1:] + rs[:-1])])
            for r in rr:
                ov = np.clip(np.minimum(b, r) - np.maximum(a, -r), 0, None)
                omh = max(omh, np.sum(ov * np.abs(d)) / (2 * r))
            if omh > 0.0101:
                continue
            ratio = w / (np.pi * Z) * abs(Phi) ** 2 / D
            c = ratio / (omh + np.sqrt(w))
            records.append((c, w, omh, xi, eta, ratio, typ)); cnt += 1
records.sort(reverse=True)
print("LP cases: %d,  sup of ratio/(omega+(w/h)^(1/2)) = %.3f" % (cnt, records[0][0]))
for r in records[:6]:
    print("   C=%.3f  w=%.1e omega=%.1e xi=%.2e eta=%.2e  ratio=%.3e type=%d" % r)
R = np.array([r[:6] for r in records])
for lo_, hi_ in ((1e-5, 1e-4), (1e-4, 1e-3), (1e-3, 1e-2), (1e-2, 1e-1)):
    s = (R[:, 1] >= lo_) & (R[:, 1] < hi_)
    if s.any():
        print("   w in [%.0e,%.0e): sup C = %.3f ; sup ratio/omega where omega>=(w/h)^(1/2): %.3f" % (lo_, hi_, R[s, 0].max(), max([0] + list((R[s, 5] / R[s, 2])[R[s, 2] >= np.sqrt(R[s, 1])]))))

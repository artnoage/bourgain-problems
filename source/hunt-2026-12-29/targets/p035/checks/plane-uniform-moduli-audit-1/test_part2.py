"""
Numerical test of Lemma 9 (C1)-(C4) of [V] on densities with several well separated scales   (evidence only, not proof)

For localized sources chi, chibar the equation  -d_n u = Lu - 2 (D-a/2) chi + chibar (- d u)  is solved backwards in n, and both sides
of (C1)-(C4) are computed for ALL places (y,n), n = n_* mod 1.  Printed: the largest quotient left side / (right side without C).
A bounded constant means: no growth with the number of scales between the place and the source.

The sums over i are computed with one backward equation with impulses:
  (C1)  G: -d_n G = LG - V/2 G,  impulses S_i at the times n+i-1 (i>=4), evaluated at n+2
  (C4)  H: -d_n H = LH - d H,    impulses S_i at the times n_*+i-1 (i>=2), mean over the cell of (y_*,n_*)

usage: test_part2.py K q masses one|alt eps ntrials seed
"""
import os, sys, time
import numpy as np
from numba import njit

ntr = int(sys.argv[6]); seed = int(sys.argv[7])
import test_lacunary as T
from fd import deriv, step_back
from test_prop4 import prolong, arc

R = T.R
dn = R.dn
m = int(round(1 / dn))
NL = len(R.n)
rng = np.random.default_rng(seed)
C1 = float(os.environ.get('C1GAUSS', 0.02))      # the constant c_1 in "Gauss"
t0 = time.time()

geo = [None] * NL


def G_(j):
    if geo[j] is None:
        y, l, a, k, e, p = R.geom(j)
        th, tot = arc(y, l)
        geo[j] = (y, l, a, np.maximum(0.5 * (e + p), 0), th, tot, e)
    return geo[j]


@njit(cache=True)
def conv(th, tot, f, c, mode):
    """int f(z) K(|theta_z - theta_i|) dtheta_z ; mode 0: exp(-c d^2), mode 1: exp(-c d); periodic images included"""
    n = th.size
    w = np.empty(n)
    for j in range(n):
        r = th[j + 1] if j < n - 1 else th[0] + tot
        q = th[j - 1] if j > 0 else th[n - 1] - tot
        w[j] = 0.5 * (r - q) * f[j]
    dmax = np.sqrt(32.0 / c) if mode == 0 else 32.0 / c
    out = np.empty(n)
    for i in range(n):
        s = w[i]
        j = i; sh = 0.0
        while True:
            j += 1
            if j == n:
                j = 0; sh += tot
            d = th[j] + sh - th[i]
            if d > dmax:
                break
            s += w[j] * np.exp(-c * d * d if mode == 0 else -c * d)
        j = i; sh = 0.0
        while True:
            j -= 1
            if j < 0:
                j = n - 1; sh += tot
            d = th[i] - th[j] + sh
            if d > dmax:
                break
            s += w[j] * np.exp(-c * d * d if mode == 0 else -c * d)
        out[i] = s
    return out


def to_grid(f, jf, j):
    """values given on the (coarser) grid of level jf, wanted on the grid of level j"""
    if R.idx[jf].size == R.idx[j].size:
        return f
    yf = G_(jf)[0]; y = G_(j)[0]
    return np.interp(y, np.append(yf, yf[0] + 1), np.append(f, f[0]))


def gauss(f, jf, j):
    y, l, a, V, th, tot, e = G_(j)
    return conv(th, tot, to_grid(f, jf, j), C1, 0)


def window(g, j):
    """int over |theta - theta_i| <= 1 of g dtheta"""
    th, tot = G_(j)[4], G_(j)[5]
    x = np.append(th, tot); gg = np.append(g, g[0])
    cum = np.concatenate([[0], np.cumsum(0.5 * (gg[1:] + gg[:-1]) * np.diff(x))])
    P = cum[-1]

    def F(t):
        q = np.floor(t / tot)
        return q * P + np.interp(t - q * tot, x, cum)
    return F(th + 1) - F(th - 1)


def cell(v, j, p, top=None):
    """<v>_p on the grid of level j; v = dict level -> array; missing levels are 0; top: value to be used at level j+m"""
    acc = np.zeros(G_(j)[0].size)
    for r in range(m + 1):
        f = v.get(j + r)
        if r == m and top is not None:
            f = top
        if f is None:
            continue
        acc += (0.5 if r in (0, m) else 1.0) * dn * to_grid(np.abs(f) ** p, j + r, j)
    return window(acc, j) ** (1 / p)


def solve(chi, chib, kill, jtop, jbot, impulses=None, pre=None, post=None):
    """backward solution; kill(j) -> array; impulses: dict level -> array added at this level; returns dict level -> u"""
    u = np.zeros(G_(jtop)[0].size)
    if impulses is not None and jtop in impulses:
        if pre is not None: pre[jtop] = u.copy()
        u = u + impulses[jtop]
        if post is not None: post[jtop] = u.copy()
    out = {jtop: u}
    uo = u; first = True
    for j in range(jtop - 1, jbot - 1, -1):
        y, l, a, V, th, tot, e = G_(j)
        yc = G_(j + 1)[0]
        if yc.size != y.size:
            u, uo = prolong(yc, u, y), prolong(yc, uo, y)
        src = np.zeros(y.size)
        if chi is not None and j in chi:
            src += -2 * (deriv(y, l * chi[j])[0] - a * chi[j])
        if chib is not None and j in chib:
            src += chib[j]
        un = step_back(y, R.Lam[j], kill(j), src, u, uo, dn, first)
        first = False
        uo, u = u, un
        if impulses is not None and j in impulses:
            if pre is not None: pre[j] = u.copy()
            u = u + impulses[j]
            if post is not None: post[j] = u.copy()
            uo = u; first = True
        out[j] = u
    return out


def bump(js, i, w, Ts, osc):
    """source in the levels js .. js+Ts*m, centred at node i of level js, width w in arc length"""
    y, l, a, V, th, tot, e = G_(js)
    d = np.abs(th - th[i]); d = np.minimum(d, tot - d)
    sd = np.where((th - th[i]) % tot < tot / 2, d, -d)
    f = np.exp(-0.5 * (d / w) ** 2) * (np.cos(osc * sd + 0.3) if osc else 1.0)
    out = {}
    L = int(Ts * m)
    for r in range(1, L):
        jj = js + r
        if jj >= NL: break
        g = f[np.searchsorted(R.idx[js], R.idx[jj])] if R.idx[jj].size != y.size else f
        out[jj] = np.sin(np.pi * r / L) ** 2 * g
    return out


best = {'C1': (0,), 'C2': (0,), 'C3': (0,), 'C4 d=0': (0,), 'C4 d>0': (0,)}
far = {}      # quotient of (C1), (C4) as a function of the distance in time to the source


def rec(key, lhs, rhs, j, js, info, size):
    # places where the right side is below the rounding error of the solution (size = max|u|) are excluded
    ok = (rhs > 1e-10 * size) & good(j)
    if not ok.any():
        return
    q = np.where(ok, lhs / np.where(ok, rhs, 1), 0)
    i = int(np.argmax(q))
    if q[i] > best[key][0]:
        best[key] = (q[i], R.n[j], G_(j)[0][i], info)
    b = max(0, int((R.n[js] - R.n[j]) // 5))
    far.setdefault(key, {})
    far[key][b] = max(far[key].get(b, 0), q[i])


# unit cells must be resolved: a place (y,n) is used only if the grid spacing is <= 0.3 in arc length within the distance 10 of y at the time n
gd = [None] * NL


def good(j):
    if gd[j] is None:
        th, tot = G_(j)[4], G_(j)[5]
        n = th.size
        h = np.append(np.diff(th), tot - th[-1])
        bad = (h > 0.3) | (np.roll(h, 1) > 0.3)
        if not bad.any():
            gd[j] = np.ones(n, bool)
        else:
            tb = th[bad]; ext = np.concatenate([tb - tot, tb, tb + tot])
            q = np.searchsorted(ext, th)
            dl = th - ext[np.maximum(q - 1, 0)]; dr = ext[np.minimum(q, ext.size - 1)] - th
            gd[j] = np.minimum(np.abs(dl), np.abs(dr)) > 10
    return gd[j]


jlow = max([8] + [j + 1 for j in range(8, NL) if not good(j).any()])
print(f'  resolved places exist for n >= {R.n[jlow]:.1f}; time range used: {R.n[-1] - R.n[jlow]:.0f}; '
      f'min alpha there {min(R.al[j][good(j)].min() for j in range(jlow, NL)):.1e}, min V {min(G_(j)[3][good(j)].min() for j in range(jlow, NL)):.1e}')
for tr in range(ntr):
    js = int(rng.integers(jlow + 5 * m, NL - 3 * m))
    y, l, a, V, th, tot, e = G_(js)
    mode = rng.integers(3)
    ig = np.nonzero(good(js))[0]
    if ig.size == 0:
        continue
    if mode == 0:
        i = int(rng.choice(ig))
    elif mode == 1:                     # at the front: largest V in a random piece
        i0 = int(rng.choice(ig)); w_ = np.arange(i0 - 60, i0 + 60) % y.size; w_ = w_[good(js)[w_]]
        i = int(w_[np.argmax(V[w_])])
    else:                               # near the innermost cluster
        i = int(ig[np.argmin(np.abs(ig - np.argmin(np.abs(y)) - rng.integers(-40, 41)))])
    w = float(rng.choice([0.4, 1.0])); Ts = float(rng.choice([0.5, 1.0, 2.0])); osc = float(rng.choice([0, 2.5]))
    kind = ('chi', 'chibar', 'both')[rng.integers(3)]
    b1 = bump(js, i, w, Ts, osc)
    chi = b1 if kind != 'chibar' else {}
    chib = b1 if kind == 'chibar' else {}
    if kind == 'both':
        chib = {jj: rng.choice([-1, 1]) * f for jj, f in bump(js, i, 1.0, Ts, 0).items()}
    info = f'{kind} at n={R.n[js]:.1f} y={y[i]:+.2e} w={w} T={Ts} osc={osc}'
    jtop = min(NL - 1, js + int(2 * m) + 1)
    r0 = int(rng.integers(m))
    levels = [j for j in range(jlow, jtop + 1) if j % m == r0]
    zero = lambda j: np.zeros(G_(j)[0].size)
    u = solve(chi, chib, zero, jtop, jlow)
    Du = {j: G_(j)[1] * deriv(G_(j)[0], u[j])[0] for j in u}
    A1 = max(np.abs(f).max() for f in u.values())
    # S_i
    c1 = {j: cell(chi, j, 1.0) + cell(chib, j, 1.0) for j in levels}
    S = {j: gauss(c1[j + m], j + m, j) for j in levels if j + m in c1 and c1[j + m].max() > 0}
    pre = {}; post = {}
    solve(None, None, lambda j: 0.5 * G_(j)[3], jtop, jlow, S, pre, post)
    # G at levels = r0 (mod m) without the impulse of this level
    Gall = solve(None, None, lambda j: 0.5 * G_(j)[3], jtop, jlow, S)
    for j in levels:
        if j + 4 * m > NL - 1:
            continue
        if j > js + int(Ts * m):
            continue
        r1 = sum(gauss(cell(chi, j + i_ * m, 1.25) + cell(chib, j + i_ * m, 1.0), j + i_ * m, j) for i_ in range(4) if j + i_ * m <= jtop)
        g2 = pre.get(j + 2 * m)
        if g2 is None:
            g2 = Gall.get(j + 2 * m)
        r2 = gauss(g2, j + 2 * m, j) if g2 is not None else 0 * r1
        lhs = cell(Du, j, 1.25)
        rec('C1', lhs, r1 + np.maximum(r2, 0), j, js, info, A1)
        # (C2)
        rr = sum(gauss(cell(Du, j + i_ * m, 1.0) + cell(chi, j + i_ * m, 1.0) + cell(chi, j + i_ * m, 2.0) ** 2 / A1 + cell(chib, j + i_ * m, 1.0), j + i_ * m, j)
                 for i_ in range(2) if j + i_ * m <= jtop)
        l2 = cell(Du, j, 2.0) ** 2 / A1
        rec('C2', l2, rr, j, js, info, A1)
        # (C3): c_* = mean over the cell; the L1 distance is computed at 40 random places
        r3 = cell(Du, j, 1.0) + cell(chi, j, 1.0) + cell(chib, j, 1.0)
        mean = 0.5 * window(sum((0.5 if r in (0, m) else 1.0) * dn * to_grid(u[j + r], j + r, j) for r in range(m + 1) if j + r in u), j)
        ks = rng.integers(0, G_(j)[0].size, 40)
        ks = np.append(ks, np.argsort(-r3 * good(j))[:5])
        lh = np.zeros_like(r3)
        for kk in ks:
            yy_, l_, a_, V_, th_, tot_, e_ = G_(j)
            dd = np.abs(th_ - th_[kk]); dd = np.minimum(dd, tot_ - dd)
            wq = np.gradient(th_) * (dd <= 1)
            lh[kk] = sum((0.5 if r in (0, m) else 1.0) * dn * np.sum(wq * np.abs(to_grid(u[j + r], j + r, j) - mean[kk])) for r in range(m + 1) if j + r in u)
        rec('C3', lh, r3, j, js, info, 1e3 * A1)
    # (C4)
    for name, kf in (('C4 d=0', zero), ('C4 d>0', None)):
        if kf is None:
            K0 = float(rng.choice([1.0, 10.0])); eta = float(rng.choice([1.0, 0.1]))
            if rng.integers(2):
                kf = lambda j: K0 * (R.al[j] < eta)
            else:
                kf = lambda j: K0 * (G_(j)[6] > eta)
        ud = u if name == 'C4 d=0' else solve(chi, chib, kf, jtop, jlow)
        pr = {}; po = {}
        H = solve(None, None, kf, jtop, jlow, S, pr, po)
        for j in levels:
            if j > js + int(Ts * m) or j + 2 * m > NL - 1:
                continue
            r1 = sum(gauss(c1[j + i_ * m], j + i_ * m, j) for i_ in range(2) if j + i_ * m in c1)
            Hd = dict(H)
            if j in pr: Hd[j] = pr[j]
            r2 = cell(Hd, j, 1.0, top=po.get(j + m, H.get(j + m)))
            rec(name, cell(ud, j, 1.0), r1 + r2, j, js, info, max(np.abs(f).max() for f in ud.values()))
    if tr % 10 == 9 or tr == ntr - 1:
        print(f'  after {tr + 1} sources [{time.time() - t0:.0f}s]: ' + '  '.join(f'{k}: {v[0]:.2f}' for k, v in best.items()))
        sys.stdout.flush()
for k, v in best.items():
    if len(v) > 1:
        print(f'  {k:8s} max quotient {v[0]:.3f} at n={v[1]:.1f} y={v[2]:+.2e}  ({v[3]})')
for k in far:
    print(f'  {k:8s} max quotient as a function of the time distance to the source (steps of 5): ' + ' '.join(f'{far[k][b]:.2g}' for b in sorted(far[k])))

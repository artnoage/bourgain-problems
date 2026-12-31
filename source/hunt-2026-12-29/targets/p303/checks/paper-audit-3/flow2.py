"""Flow of Section 10.4 for coins with r < 16 (q <= 3, J = empty), integrated in the space of coins.
Additional classes: for a non-real critical point p with |w_p| < 1 let S_p be the sphere over a path 0 -> w_p with circles delta_0,
D_p = S_p - sigma S_p in T_-, E_p = S_p + sigma S_p in T_+.  Pairings: 4 pi Im I(w_p), 4 pi Re I(w_p).
Gram matrix (without the D_- part), oriented with delta_0: D_p^2 = -5/2, D_p.D_q = -1/2, D_p.h^_j = -1/2, D_p.a,b,c = 0.
When p crosses the circle on N_j:  D_p -> 2 h^_j - D_{sigma p},  b_j -> b_j + h_j - eps_j D_{sigma p}.
Independent code (audit 3)."""
import sys, itertools, time
import numpy as np
from walk import *
from periods import *
from gram_test import types_from_word
from flow import clean, HB, expi, normdet_near
import warnings
warnings.filterwarnings('ignore')

GLX, GLW = np.polynomial.legendre.leggauss(48)
QV = {'N': 0, 'O-': .5, 'O+': .5, 'D-': 1, 'D+': 1, 'G': 1}
PV = {'N': 1, 'O-': .5, 'O+': .5, 'D-': 1, 'D+': 1, 'G': 0}


def Wdisc(F, w, n):
    """W(w) = int dk / p_C for 0 < |w| < 1, one-dimensional integral over |x| = 1"""
    z = abs(w) ** .5
    X = np.exp(2j * np.pi * (np.arange(n) + .5) / n) / z
    a, b, c = abc(F, w)
    A = a[0] + X * (a[1] + X * a[2]); B = b[0] + X * (b[1] + X * b[2]); Cc = c[0] + X * (c[1] + X * c[2])
    s = np.sqrt(B * B - 4 * A * Cc)
    # stable roots
    qq = -.5 * (B + np.where((np.conj(B) * s).real >= 0, s, -s))
    y1 = qq / A; y2 = Cc / qq
    ins1 = abs(y1) < 1 / z; ins2 = abs(y2) < 1 / z
    if not np.all(ins1 ^ ins2):
        raise RuntimeError('roots')
    yin = np.where(ins1, y1, y2); yout = np.where(ins1, y2, y1)
    return np.mean(X / (A * (yin - yout)))


def Iradial(F, wp):
    """I(w_p) = int_0^{w_p} W dw; geometric grading towards w_p if |w_p| is close to 1"""
    d = 1 - abs(wp)
    br = [0.0]; t = 1.0
    cuts = []
    while t > max(d, 1e-9) and len(cuts) < 40:
        t *= .35; cuts.append(1 - t)
    br = [0.0] + [c for c in cuts if c < 1 - 1e-12] + [1.0]
    tot = 0
    for u, v in zip(br[:-1], br[1:]):
        s = (u + v) / 2 + (v - u) / 2 * GLX[::2] if v - u < .2 else (u + v) / 2 + (v - u) / 2 * GLX
        g = (GLW if len(s) == len(GLX) else None)
        if g is None:
            x24, w24 = np.polynomial.legendre.leggauss(24); s = (u + v) / 2 + (v - u) / 2 * x24; g = w24
        for si, gi in zip(s, g):
            w = wp * si
            n = int(min(max(256, 60 / (1 - abs(w))), 400000))
            tot += gi * (v - u) / 2 * wp * Wdisc(F, w, n)
    return tot


def analyse(C, prev=None):
    C = normdet_near(C)
    F = Fcoef(C)
    cr = crit(C)
    re = sorted([c for c in cr if c['real']], key=lambda c: np.angle(c['w']))
    kinds = [c['kind'] for c in re]; r = len(re)
    th = np.array([np.angle(c['w']) for c in re])
    sols = types_from_word(kinds)
    if len(sols) != 1:
        raise RuntimeError('types %s' % ''.join(kinds))
    types = sols[0]
    nonre = [c for c in cr if not c['real']]
    inner = [c for c in nonre if abs(c['w']) < 1]
    if len(inner) * 2 != len(nonre):
        raise RuntimeError('pairs')
    # subdivision of the arcs at the angles of the non-real levels near the circle
    ang = np.array([np.angle(c['w']) for c in inner if abs(c['w']) > .3])
    Vint = np.zeros(r); Rint = np.zeros(r)
    sub = []
    for i in range(r):
        a = th[i]; b = th[(i + 1) % r] + (2 * np.pi if i == r - 1 else 0)
        inside = sorted(x for x in np.concatenate([ang, ang + 2 * np.pi]) if a + 1e-13 < x < b - 1e-13)
        pts = [a] + list(inside) + [b]
        for u, v in zip(pts[:-1], pts[1:]):
            L = v - u
            tt = np.where(XN < 0, u + L * OP / 2, v - L * OM / 2)
            R, V, ind = clean(F, np.exp(1j * tt))
            want = 2 if types[i][0] == 'O' else 1
            if round(float(np.median(ind))) != want:
                raise RuntimeError('index %s %s' % (types[i], np.median(ind)))
            sub.append((i, u, v, tt, R, V, np.where(XN < 0, L - L * OP / 2, L * OM / 2)))
            Vint[i] += np.sum(V * DX) * L / 2; Rint[i] += np.sum(R * DX) * L / 2
    # im I and re I with mean value 0
    val = {}
    for which, zero, coef in (('im', 'N', QV), ('re', 'G', PV)):
        s = 1; run = 0.; mean = 0.; atend = {}; last = None
        for (i, u, v, tt, R, V, bmt) in sub:
            if i != last and types[i] == zero:
                s = -s
            last = i
            g = (V if which == 'im' else R) * coef[types[i]] * s / (2 * np.pi)
            mean += run * (v - u) + np.sum(g * bmt * DX) * (v - u) / 2
            run += np.sum(g * DX) * (v - u) / 2
            if types[i] == zero:
                atend[i] = run
        if abs(run) > 1e-6:
            raise RuntimeError('period %g' % run)
        mean /= 2 * np.pi
        val[which] = {i: x - mean for i, x in atend.items()}
    Ns = sorted(val['im'], key=lambda i: -val['im'][i]); Gs = sorted(val['re'], key=lambda i: -val['re'][i])
    if len(Ns) != 2 or len(Gs) != 2:
        raise RuntimeError('N/G')
    # sign of im I and re I: compare with I at one interior point
    test = .5 * np.exp(1j * (th[Ns[0]] + 1e-3))
    # harmonic extension of the boundary function im I at 0.5 e^{i theta}: use derivative W(0) = 1 : I(w) ~ w
    # first Fourier coefficient of im I must be that of im w: int im I sin(theta) dtheta = pi
    s1 = c1 = 0.
    run = 0.; s = 1; last = None; base = None
    f_im = []
    for (i, u, v, tt, R, V, bmt) in sub:
        if i != last and types[i] == 'N':
            s = -s
        last = i
        g = V * QV[types[i]] * s / (2 * np.pi)
        # int (im I) sin = [-(im I) cos] + int g cos = int g cos (periodic)
        s1 += np.sum(g * np.cos(tt) * DX) * (v - u) / 2
    sg_im = np.sign(s1)
    c_ = 0.; s = 1; last = None
    for (i, u, v, tt, R, V, bmt) in sub:
        if i != last and types[i] == 'G':
            s = -s
        last = i
        g = R * PV[types[i]] * s / (2 * np.pi)
        c_ += -np.sum(g * np.sin(tt) * DX) * (v - u) / 2      # int (re I) cos = -int g sin
    sg_re = np.sign(c_)
    chk = (s1 * sg_im / np.pi, c_ * sg_re / np.pi)            # both must be 1
    imN = {i: sg_im * x for i, x in val['im'].items()}; reG = {i: sg_re * x for i, x in val['re'].items()}
    Ns = sorted(imN, key=lambda i: -imN[i]); Gs = sorted(reG, key=lambda i: -reG[i])
    fp = 4 * np.pi
    ym = {}; yp = {}
    for j, (n, g) in enumerate(zip(Ns, Gs), 1):
        ym['b%d' % j] = Vint[n]; ym['h%d' % j] = fp * abs(imN[n])
        if kinds[(n - 1) % r] == 's':
            ym['a%d' % j] = Vint[(n - 1) % r]
        if kinds[(n + 2) % r] == 's':
            ym['c%d' % j] = Vint[(n + 1) % r]
        yp['b%d' % j] = Rint[g]; yp['h%d' % j] = fp * abs(reG[g])
        if kinds[(g - 1) % r] == 'e':
            yp['a%d' % j] = Rint[(g - 1) % r]
        if kinds[(g + 2) % r] == 'e':
            yp['c%d' % j] = Rint[(g + 1) % r]
    if imN[Ns[0]] <= 0 or imN[Ns[1]] >= 0 or reG[Gs[0]] <= 0 or reG[Gs[1]] >= 0:
        raise RuntimeError('signs')
    # tracking of the non-real pairs
    cross = []
    if prev is None:
        order = inner
    else:
        order = []
        pool = list(range(len(nonre)))
        for pw in prev:
            k = min(pool, key=lambda k: abs(nonre[k]['w'] - pw['w']) + abs(nonre[k]['x'] ** 2 - pw['x'] ** 2) + abs(nonre[k]['y'] ** 2 - pw['y'] ** 2))
            c = nonre[k]
            if abs(c['w']) > 1:
                sc = min(inner, key=lambda e: abs(e['w'] - 1 / np.conj(c['w'])))
                order.append(sc); cross.append((len(order) - 1, np.angle(c['w'])))
            else:
                order.append(c)
        if len(set(id(o) for o in order)) != len(order):
            raise RuntimeError('tracking')
    Is = [Iradial(F, c['w']) for c in order]
    for k, I in enumerate(Is):
        ym['D%d' % k] = fp * I.imag; yp['D%d' % k] = fp * I.real
    cur = (dict(ym), dict(yp))
    # values of the classes of the previous coin if a pair has crossed the circle
    for k, an in cross:
        i = max([i for i in range(r) if th[i] <= an], default=r - 1)
        t = types[i]
        if t == 'N':
            j = Ns.index(i) + 1; e = 1 if j == 1 else -1; h = 'h%d' % j
            d = ym['D%d' % k]
            ym['b%d' % j] += ym[h] - e * d
            ym['D%d' % k] = 2 * e * ym[h] - d
        elif t == 'G':
            j = Gs.index(i) + 1; e = 1 if j == 1 else -1; h = 'h%d' % j
            d = yp['D%d' % k]
            yp['b%d' % j] += yp[h] - e * d
            yp['D%d' % k] = 2 * e * yp[h] - d
        else:
            raise RuntimeError('non-real level crosses a phase of type ' + t)
    gaps = np.diff(np.append(th, th[0] + 2 * np.pi)); dk = []
    for i in range(r):
        a, b = re[i], re[(i + 1) % r]
        dk.append(min(np.hypot(abs(a['x'] - b['x']), abs(a['y'] - b['y'])), np.hypot(abs(a['x'] + b['x']), abs(a['y'] + b['y']))))
    pd = [min(abs(c['x'] - 1 / np.conj(c['x'])) + abs(c['y'] - 1 / np.conj(c['y'])), abs(c['x'] + 1 / np.conj(c['x'])) + abs(c['y'] + 1 / np.conj(c['y'])))
          + abs(c['w'] - 1 / np.conj(c['w'])) for c in order]
    return dict(C=C, word=''.join(kinds), r=r, types=types, ym=ym, yp=yp, cur=cur, chk=chk, gaps=gaps, dk=np.array(dk), pairs=order,
                cross=[(k, types[max([i for i in range(r) if th[i] <= an], default=r - 1)]) for k, an in cross], pd=pd, Ns=Ns, Gs=Gs)


def names_of(y):
    o = ['a1', 'b1', 'c1', 'h1', 'a2', 'b2', 'c2', 'h2'] + ['D%d' % k for k in range(8)]
    return [n for n in o if n in y]


def gram0(names):
    n = len(names); G = np.zeros((n, n))
    for i, s in enumerate(names):
        for j, t in enumerate(names):
            if s[0] in 'abc' and t[0] in 'abc' and s[1] == t[1]:
                G[i, j] = -2 if s == t else (1 if 'b' in (s[0], t[0]) else 0)
            elif {s[0], t[0]} == {'b', 'h'} and s[1] == t[1]:
                G[i, j] = 1
            elif s[0] == 'h' and t[0] == 'h':
                G[i, j] = -.5 if s == t else .5
            elif s[0] == 'D' and t[0] == 'D':
                G[i, j] = -2.5 if s == t else -.5
            elif {s[0], t[0]} == {'D', 'h'}:
                h = s if s[0] == 'h' else t
                G[i, j] = -.5 if h == 'h1' else .5
    return G


def find_m2(y, G0, R=3):
    n = len(y)
    ev, U = np.linalg.eigh(G0)
    small = np.where(abs(ev) < 1e-9)[0]
    if n != 8 or len(small) != 1:
        raise RuntimeError('rank of G0: n=%d, nullity %d' % (n, len(small)))
    K = U[:, small[0]]; last = int(np.argmax(abs(K)))
    idx = [i for i in range(8) if i != last]
    Gp = np.linalg.pinv(G0, rcond=1e-9)
    relK = K @ y / np.linalg.norm(y)
    L = Gp @ y
    Lr = L[idx] - L[last] * K[idx] / K[last]
    rg = range(-R, R + 1)
    left = np.array(list(itertools.product(rg, repeat=4))); right = np.array(list(itertools.product(rg, repeat=3)))
    lv = left @ Lr[:4]; rv = -(right @ Lr[4:]); order = np.argsort(rv); rvs = rv[order]
    tol = 1e-6 * np.linalg.norm(Lr)
    lo = np.searchsorted(rvs, lv - tol); hi = np.searchsorted(rvs, lv + tol)
    out = []
    for i in np.where(hi > lo)[0]:
        for k in range(lo[i], hi[i]):
            m7 = np.concatenate([left[i], right[order[k]]]).astype(float)
            ml = -(m7 @ K[idx]) / K[last]
            if abs(ml - round(ml)) > 1e-6:
                continue
            m = np.zeros(8); m[idx] = m7; m[last] = ml
            if abs(m @ Gp @ m + 2) < 1e-6:
                out.append((abs(lv[i] - rvs[k]) / np.linalg.norm(Lr), m))
    if not out:
        return None, relK
    out.sort(key=lambda t: t[0])
    return (np.round(out[0][1]).astype(int), out[0][0]), relK


def vec(y, names):
    return np.array([y[n] for n in names])


def field2(names, G, x):
    """(I)-(III) of Section 10.4 for J = empty, q <= 3"""
    Gp = np.linalg.pinv(G, rcond=1e-9)
    idx = [i for i, n in enumerate(names) if n[0] in 'ach']
    Gs = G[np.ix_(idx, idx)]; M = G[:, idx]
    ev, U = np.linalg.eigh(Gs)
    dimL = np.linalg.matrix_rank(M, tol=1e-8)
    npos = (ev > 1e-8).sum(); nneg = (ev < -1e-8).sum()
    if npos + nneg == dimL:
        xL = M @ (np.linalg.pinv(Gs, rcond=1e-9) @ x[idx]); xO = x - xL
        q = xL @ Gp @ xL
        if npos == 0:
            sh = np.sqrt(-q); ch = np.sqrt(1 + sh * sh)
            return 'I', dimL, sh / ch * xO + ch / sh * xL
        ch = np.sqrt(q); sh = np.sqrt(ch * ch - 1)
        return 'II', dimL, sh / ch * xL + ch / sh * xO
    for i in range(len(ev)):
        if abs(ev[i]) < 1e-8:
            v = M @ U[:, i]
            if np.linalg.norm(v) > 1e-8:
                return 'III', dimL, x - v / (x @ Gp @ v)
    raise RuntimeError('field')


def evalnorm(d, nm, np_, Gp0):
    ym = vec(d['ym'], nm); yp = vec(d['yp'], np_)
    V = ym @ Gp0 @ ym
    return np.concatenate([ym, yp]) / np.sqrt(V), V


def jac2(d0, nm, np_, Gp0, h=2e-5):
    J = []
    for H in HB:
        res = []
        for s in (1, -1):
            d = analyse(d0['C'] @ expi(s * h * H), d0['pairs'])
            res.append(evalnorm(d, nm, np_, Gp0)[0])
        J.append((res[0] - res[1]) / (2 * h))
    return np.array(J).T


def run(C, tmax=40., maxstep=150, verbose=True, tlimit=600):
    t0 = time.time()
    d = analyse(C)
    word0 = d['word']; r0 = d['r']
    nm = names_of(d['ym']); np_ = names_of(d['yp'])
    G0 = gram0(nm); Gp0 = np.linalg.pinv(G0, rcond=1e-9)
    fm, relK = find_m2(vec(d['ym'], nm), G0)
    fp, relKp = find_m2(vec(d['yp'], np_), gram0(np_))
    if fm is None or fp is None:
        print('no m', word0, relK, relKp, d['chk']); return None
    m = fm[0]; Lcls = [n for n in nm if n[0] in 'ach']; mL0 = {n: m[nm.index(n)] for n in Lcls}
    x, V = evalnorm(d, nm, np_, Gp0); Vmax = V; V0 = V
    tau = 0.; dt = .02; status = 'max'; ncross = []; steps = 0
    typ, dimL, f = field2(nm, G0 + np.outer(m, m) / 2, x[:8])
    while steps < maxstep:
        if time.time() - t0 > tlimit:
            status = 'time'; break
        d = analyse(d['C'], d['pairs'])
        try:
            J = jac2(d, nm, np_, Gp0)
        except Exception as ex:
            try:
                J = jac2(d, nm, np_, Gp0, 1e-6)
            except Exception as ex2:
                status = 'jac ' + repr(ex2)[:60]; break
        G = G0 + np.outer(m, m) / 2; Gp = np.linalg.pinv(G, rcond=1e-9)
        x, V = evalnorm(d, nm, np_, Gp0)
        typ, dimL, f = field2(nm, G, x[:8])
        ok = False
        while dt > 1e-8:
            xm = x[:8] + dt / 2 * f; _, _, fmid = field2(nm, G, xm)
            tgt = x[:8] + dt * fmid; tgt = tgt / np.sqrt(tgt @ Gp @ tgt)
            goal = np.concatenate([tgt, x[8:]])
            cur = x; dn = d; good = True
            try:
                for it in range(8):
                    df = goal - cur
                    if np.max(abs(df)) < 2e-8:
                        break
                    c, *_ = np.linalg.lstsq(J, df, rcond=1e-6)
                    if np.linalg.norm(c) > .05:
                        good = False; break
                    dn = analyse(dn['C'] @ expi(sum(ci * H for ci, H in zip(c, HB))), d['pairs'])
                    if dn['word'].count('s') != d['word'].count('s'):
                        good = False; break
                    cur, Vn = evalnorm(dn, nm, np_, Gp0)
                good = good and np.max(abs(goal - cur)) < 2e-7
            except Exception as ex:
                good = False
            if good:
                ok = True; break
            dt /= 2
        if not ok:
            status = 'step->0'; break
        # accept; re-base to the current classes
        if dn['cross']:
            ncross += [t for _, t in dn['cross']]
        d = dict(dn); d['ym'], d['yp'] = dn['cur']; d['pairs'] = dn['pairs']
        tau += dt; dt *= 1.5; steps += 1
        fm, relK = find_m2(vec(d['ym'], nm), G0)
        if fm is None:
            status = 'm lost (relK %.1e)' % relK; break
        m = fm[0]
        if {n: m[nm.index(n)] for n in Lcls} not in (mL0, {k: -v for k, v in mL0.items()}):
            print('   !!! constant integers changed', mL0, {n: m[nm.index(n)] for n in Lcls}, fm[1])
        V = evalnorm(d, nm, np_, Gp0)[1]; Vmax = max(V, Vmax)
        yb = min(d['ym']['b1'], d['ym']['b2'])
        if d['gaps'].min() < 1e-5 or (d['pd'] and min(d['pd']) < 2e-2):
            status = 'end'; break
        if tau > tmax:
            status = 'tmax'; break
    i = int(np.argmin(d['gaps'])); pair = d['word'][i] + d['word'][(i + 1) % d['r']]
    isb = i in d['Ns']
    if verbose:
        print('r=%2d L:%s dim %d type %-3s | tau %.3f steps %3d V %.0f->%.0f | crossings %s | "%s" min gap %.1e pair %s%s |dk| %.3g; non-real pair distance %.2e; min_b %.2e' % (
            r0, ''.join(Lcls), dimL, typ, tau, steps, V0, V, ','.join(ncross), status, d['gaps'].min(), pair, ' (on N: s_b s_c)' if isb else '', d['dk'][i],
            min(d['pd']) if d['pd'] else np.nan, min(d['ym']['b1'], d['ym']['b2'])), flush=True)
    return d


if __name__ == '__main__':
    mode = sys.argv[1]
    seed = int(sys.argv[2]); want = int(sys.argv[3])
    rng = np.random.default_rng(seed); done = 0
    if mode == 'gram':
        while done < want:
            C = normdet(haar(rng))
            try:
                d = analyse(C)
                nm = names_of(d['ym']); np_ = names_of(d['yp'])
                fm, relK = find_m2(vec(d['ym'], nm), gram0(nm)); fp, relKp = find_m2(vec(d['yp'], np_), gram0(np_))
                V1 = vec(d['ym'], nm) @ np.linalg.pinv(gram0(nm), rcond=1e-9) @ vec(d['ym'], nm)
                V2 = vec(d['yp'], np_) @ np.linalg.pinv(gram0(np_), rcond=1e-9) @ vec(d['yp'], np_)
                print('r=%2d %s chk %.2e %.2e relK %.1e %.1e V- %.8f V+ %.8f m- %s res %.1e  m+ %s res %.1e' % (
                    d['r'], d['word'], d['chk'][0] - 1, d['chk'][1] - 1, relK, relKp, V1, V2,
                    None if fm is None else ' '.join('%s:%+d' % t for t in zip(nm, fm[0])), np.nan if fm is None else fm[1],
                    None if fp is None else ' '.join('%s:%+d' % t for t in zip(np_, fp[0])), np.nan if fp is None else fp[1]), flush=True)
            except Exception as ex:
                print('failed', repr(ex)[:100]); continue
            done += 1
    else:
        rr = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        while done < want:
            C = normdet(haar(rng))
            try:
                w, re, cr = word(C)
            except AssertionError:
                continue
            if len(w) == 16 or (rr and len(w) != rr):
                continue
            try:
                if run(C) is not None:
                    done += 1
            except Exception as ex:
                print('failed', repr(ex)[:100])

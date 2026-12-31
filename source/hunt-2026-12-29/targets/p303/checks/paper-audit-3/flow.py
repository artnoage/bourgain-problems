"""End-to-end numerical test of Sections 9-12 for q = 4 (r = 16): integrate the flow id x f_tau of Section 10.4 in the space of coins.
The proof says: the trajectory cannot live for all times, cannot leave M, and no saddle-saddle wall can be hit; so it has to end in a fold
(a letter s and a letter e merge in one point k).  Independent code (audit 3)."""
import sys, itertools, time
import numpy as np
from walk import *
from periods import *
from gram_test import arcs, types_from_word
import gram_test


def clean(F, w):
    """real and imaginary periods with the index of the middle node; nodes with rounding trouble take the nearest good node"""
    R, V, ind = real_imag(F, w)
    mid = np.round(np.median(ind))
    good = np.where(abs(ind - mid) < 1e-3)[0]
    if len(good) < len(w):
        near = good[np.argmin(abs(np.arange(len(w))[:, None] - good[None, :]), axis=1)]
        R, V, ind = R[near], V[near], ind[near]
    return R, V, ind


gram_test.real_imag = clean


def arc_data(F, th, i):
    r = len(th)
    a = th[i]; b = th[(i + 1) % r]
    if i == r - 1:
        b += 2 * np.pi
    L = b - a
    tt = np.where(XN < 0, a + L * OP / 2, b - L * OM / 2)
    R, V, ind = clean(F, np.exp(1j * tt))
    return np.sum(V * DX) * L / 2, np.sum(R * DX) * L / 2, ind[len(ind) // 2], L


def imI(F, th, kinds, types):
    return gram_test.imI(F, th, kinds, types)

import warnings
warnings.filterwarnings('ignore')

names = ['a1', 'b1', 'c1', 'h1', 'a2', 'b2', 'c2', 'h2']
G0 = np.zeros((8, 8))
for o in (0, 4):
    for i in range(3):
        G0[o + i, o + i] = -2
    G0[o, o + 1] = G0[o + 1, o] = G0[o + 1, o + 2] = G0[o + 2, o + 1] = 1
    G0[o + 3, o + 1] = G0[o + 1, o + 3] = 1
    G0[o + 3, o + 3] = -.5
G0[3, 7] = G0[7, 3] = .5
G0p = np.linalg.pinv(G0)
KER = np.array([.5, 1, .5, 1, -.5, -1, -.5, -1])

# basis of su(4)+u(1) Hermitian matrices
HB = []
for i in range(4):
    E = np.zeros((4, 4), complex); E[i, i] = 1; HB.append(E)
    for j in range(i):
        E = np.zeros((4, 4), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); HB.append(E)
        E = np.zeros((4, 4), complex); E[i, j] = 1j / np.sqrt(2); E[j, i] = -1j / np.sqrt(2); HB.append(E)
HB = [H for H in HB]


def expi(H):
    w, U = np.linalg.eigh(H)
    return (U * np.exp(1j * w)) @ U.conj().T


def data(C, ref=None):
    """returns (Yminus(8), Yplus(8), V, info); ref = angle of the first letter of N_1 for consistent labels"""
    C = normdet_near(C)
    w, re, cr = word(C)
    if len(w) != 16:
        raise RuntimeError('word %s' % w)
    F = Fcoef(C)
    th, kinds = arcs(re)
    sols = types_from_word(kinds)
    if len(sols) != 1:
        raise RuntimeError('types')
    types = sols[0]
    r = 16
    ints = [arc_data(F, th, i) for i in range(r)]
    im, re_ = imI(F, th, kinds, types)
    Ns = [i for i in range(r) if types[i] == 'N']; Gs = [i for i in range(r) if types[i] == 'G']
    if ref is not None:
        d = [abs(np.angle(np.exp(1j * (th[n] - ref)))) for n in Ns]
        if d[1] < d[0]:
            Ns = Ns[::-1]
    # G_1 = first G phase after N_1
    Gs.sort(key=lambda g: (g - Ns[0]) % r)
    ym = []; yp = []
    for n in Ns:
        ym += [ints[(n - 1) % r][0], ints[n][0], ints[(n + 1) % r][0], 4 * np.pi * abs(im[n])]
    for g in Gs:
        yp += [ints[(g - 1) % r][1], ints[g][1], ints[(g + 1) % r][1], 4 * np.pi * abs(re_[g])]
    ym = np.array(ym); yp = np.array(yp)
    V = ym @ G0p @ ym
    gaps = np.diff(np.append(th, th[0] + 2 * np.pi))
    pts = sorted(re, key=lambda c: np.angle(c['w']))
    dk = []
    for i in range(r):
        a, b = pts[i], pts[(i + 1) % r]
        d1 = np.hypot(abs(a['x'] - b['x']), abs(a['y'] - b['y'])); d2 = np.hypot(abs(a['x'] + b['x']), abs(a['y'] + b['y']))
        dk.append(min(d1, d2))
    return ym, yp, V, dict(th=th, kinds=kinds, types=types, gaps=gaps, dk=np.array(dk), ref=th[Ns[0]], C=C)


def normdet_near(C):
    return C * np.exp(-1j * np.angle(np.linalg.det(C)) / 4)


def find_m(y, R=3):
    L = G0p @ y
    rg = range(-R, R + 1)
    left = np.array(list(itertools.product(rg, repeat=4))); right = np.array(list(itertools.product(rg, repeat=3)))
    Lr = L[:7] - L[7] * KER[:7] / KER[7]
    lv = left @ Lr[:4]; rv = -(right @ Lr[4:7]); order = np.argsort(rv); rvs = rv[order]
    tol = 1e-6 * np.linalg.norm(Lr)
    lo = np.searchsorted(rvs, lv - tol); hi = np.searchsorted(rvs, lv + tol)
    best = None
    for i in np.where(hi > lo)[0]:
        for k in range(lo[i], hi[i]):
            m = np.concatenate([left[i], right[order[k]]]).astype(float)
            m8 = np.append(m, -(m @ KER[:7]) / KER[7])
            if abs(m8 @ G0p @ m8 + 2) < 1e-6:
                res = abs(lv[i] - rvs[k])
                if best is None or res < best[0]:
                    best = (res, m8)
    return None if best is None else np.round(best[1]).astype(int)


def patterns_e(m, x):
    """vector e of Lemma 10.6 as its 8 products (alpha,beta,gamma,z)_j; follows the statement of the lemma: search for a vector with
    e^2 < 0, products >= 0 with a,b,c and with h_j for mu_j = 0.  Solved here by own small search over the extreme rays."""
    mu = [m[3], m[7]]
    s = lambda v: v[0] + 2 * v[1] + v[2]
    # linear conditions: KER.y = 0 , m G0p y = 0
    A = np.array([KER, m @ G0p])
    nn = [i for i in range(8) if i not in (3, 7) or m[i] == 0]
    best = None
    # extreme rays of {A y = 0, y_nn >= 0}: vectors with few nonzero coordinates
    for k in range(1, 5):
        for S in itertools.combinations(range(8), k):
            B = A[:, S]
            u, sv, vt = np.linalg.svd(B)
            rank = (sv > 1e-9).sum()
            if k - rank != 1:
                continue
            v = vt[-1]; y = np.zeros(8); y[list(S)] = v
            for sg in (1, -1):
                z = sg * y
                if all(z[i] >= -1e-9 for i in nn):
                    q = z @ G0p @ z
                    if q < -1e-9:
                        z = z / np.sqrt(-q)
                        c = sum(z[i] > 1e-9 for i in nn)
                        if best is None or c > best[0]:
                            best = (c, z)
    return None if best is None else best[1]


def field(m, xm):
    """vector field of the flow (pairings with the 8 classes) at xm (pairings of x_-, normalised)"""
    Gm = G0 + np.outer(m, m) / 2
    Gp = np.linalg.pinv(Gm, rcond=1e-9)
    idx = [i for i in range(8) if i not in (3, 7) or m[i] == 0]
    Gs = Gm[np.ix_(idx, idx)]
    ev, U = np.linalg.eigh(Gs)
    rank = (abs(ev) > 1e-9).sum()
    Lspan = np.zeros((8, len(idx)));
    # pairings of the elements of L with all classes: columns Gm[:, idx]
    M = Gm[:, idx]
    dimL = np.linalg.matrix_rank(M, tol=1e-9)
    if dimL == 6:
        e = patterns_e(m, xm)
        assert e is not None, 'no e'
        sh = -(xm @ Gp @ e); ch = np.sqrt(1 + sh * sh)
        return 'IV', sh / ch * xm + e / ch
    # orthogonal projection to L (if nondegenerate): coefficients c solve Gs c = xm[idx]
    npos = (ev > 1e-9).sum(); nneg = (ev < -1e-9).sum()
    if npos + nneg == dimL:
        xL = M @ (np.linalg.pinv(Gs, rcond=1e-9) @ xm[idx]); xO = xm - xL
        q = xL @ Gp @ xL
        if npos == 0:          # negative definite: x = cosh y + sinh u, u in L
            sh = np.sqrt(-q); ch = np.sqrt(1 + sh * sh)
            return 'I', sh / ch * xO + ch / sh * xL
        ch = np.sqrt(q); sh = np.sqrt(ch * ch - 1)
        return 'II', sh / ch * xL + ch / sh * xO
    # degenerate: n0 = kernel vector of Gs mapped to T_-
    cand = [U[:, i] for i in range(len(ev)) if abs(ev[i]) < 1e-9]
    n0 = None
    for c in cand:
        v = M @ c
        if np.linalg.norm(v) > 1e-9:
            n0 = v
    ip = xm @ Gp @ n0
    return 'III', xm - n0 / ip


def jac(C, info, h=2e-5):
    J = []
    for H in HB:
        res = []
        for s in (1, -1):
            ym, yp, V, _ = data(C @ expi(s * h * H), info['ref'])
            res.append(np.concatenate([ym, yp]) / np.sqrt(V))
        J.append((res[0] - res[1]) / (2 * h))
    return np.array(J).T


def run(C, verbose=True, tmax=30., maxstep=400):
    ym, yp, V, info = data(C)
    m = find_m(ym)
    if m is None:
        return None
    mp = find_m(yp)
    xm = ym / np.sqrt(V); xp0 = yp / np.sqrt(V)
    tau = 0.; dt = 0.02
    typ, f = field(m, xm)
    word0 = ''.join(info['kinds'])
    log = [(tau, V, info['gaps'].min())]
    status = 'max steps'
    for step in range(maxstep):
        try:
            J = jac(C, info)
        except Exception as ex:
            status = 'jac: %s' % ex; break
        typ, f = field(m, xm)
        ok = False
        while dt > 1e-7:
            # midpoint predictor for the target, Newton corrections with the same Jacobian
            xmid = xm + dt / 2 * f; _, fm = field(m, xmid)
            tgt = xm + dt * fm
            Gp = np.linalg.pinv(G0 + np.outer(m, m) / 2, rcond=1e-9)
            tgt = tgt / np.sqrt(tgt @ Gp @ tgt)
            goal = np.concatenate([tgt, xp0])
            Cn = C; cur = np.concatenate([xm, xp0]); good = True; inf = info
            try:
                for it in range(6):
                    d = goal - cur
                    if np.max(abs(d)) < 1e-8:
                        break
                    c, *_ = np.linalg.lstsq(J, d, rcond=1e-6)
                    if np.linalg.norm(c) > 0.05:
                        good = False; break
                    Cn = Cn @ expi(sum(ci * H for ci, H in zip(c, HB)))
                    a, b, Vn, inf = data(Cn, inf['ref'])
                    cur = np.concatenate([a, b]) / np.sqrt(Vn)
                good = good and np.max(abs(goal - cur)) < 1e-7
            except Exception as ex:
                good = False
            if good:
                ok = True; break
            dt /= 2
        if not ok:
            status = 'step size -> 0'; break
        C = inf['C']; info = inf; xm = cur[:8]; V = Vn; tau += dt
        dt *= 1.5
        log.append((tau, V, info['gaps'].min()))
        if info['gaps'].min() < 1e-5:
            status = 'gap'; break
        if tau > tmax:
            status = 'tmax'; break
    i = int(np.argmin(info['gaps']))
    pair = info['kinds'][i] + info['kinds'][(i + 1) % 16]
    if verbose:
        print('m=%s type %s start gap %.3g V %.1f | tau_end %.4f steps %d status "%s" V_end %.1f min gap %.2e pair %s |dk| %.3g ; min(x_-,s)=%.3f' % (
            ''.join('%+d' % v for v in m), typ, log[0][2], log[0][1], tau, len(log), status, V, info['gaps'].min(), pair, info['dk'][i], xm.min()), flush=True)
    return dict(m=m, typ=typ, tau=tau, status=status, pair=pair, dk=info['dk'][i], gap=info['gaps'].min(), V=V, C=C)


if __name__ == '__main__':
    seed = int(sys.argv[1]); want = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    done = 0
    while done < want:
        C = normdet(haar(rng))
        try:
            w, re, cr = word(C)
        except Exception:
            continue
        if len(w) != 16:
            continue
        try:
            t0 = time.time()
            res = run(C)
            if res is None:
                print('no m'); continue
        except Exception as ex:
            print('failed', repr(ex)); continue
        done += 1

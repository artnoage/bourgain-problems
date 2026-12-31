"""Numerical illustration (audit 3) of the only way in which a class b_j can change inside a component of G:
a pair p, sigma(p) of non-real critical points crosses the N-phase N_j.
B(s) = int_{N_j} |int_v lambda_w| d theta is V^{1/2} (x_-, b_j) as long as b_j is defined.  If b_j changes by +- the
sphere over the short arc from w_p to 1/conj(w_p) (circles delta_0 = +-r), then the one-sided analytic continuations of B
differ by +- 2 R(theta_p) log|w_p|, where R = |int_r lambda|.  We compare the jump of B'(s) with 2 R d/ds log|w_p|."""
import sys
import numpy as np
from scipy.linalg import expm
from walk import *
from periods import real_imag

GX, GW = np.polynomial.legendre.leggauss(16)


def graded(a, b, sing_a, sing_b, levels=26):
    """nodes and weights on [a,b], geometrically graded towards the marked end points"""
    m = (a + b) / 2
    xs, ws = [], []
    for lo, hi, end in ((a, m, 'a'), (m, b, 'b')):
        L = hi - lo
        s = sing_a if end == 'a' else sing_b
        cuts = [0.0] + [L * 0.35 ** k for k in range(levels, -1, -1)] if s else [0.0, L]
        for u, v in zip(cuts[:-1], cuts[1:]):
            x = (u + v) / 2 + (v - u) / 2 * GX
            xs.append(lo + x if end == 'a' else hi - x)
            ws.append((v - u) / 2 * GW)
    return np.concatenate(xs), np.concatenate(ws)


def data(C):
    w, re, cr = word(C)
    return w, re, cr


def track(cr, w0):
    return min((c for c in cr if not c['real']), key=lambda c: abs(c['w'] - w0))


def B(C, tb, tc, tp):
    F = Fcoef(C)
    tot = 0
    for a, b in ((tb, tp), (tp, tc)):
        x, wt = graded(a, b, True, True)
        R, V, idx = real_imag(F, np.exp(1j * x))
        assert np.max(abs(idx - 1)) < 1e-5, idx
        tot += np.sum(wt * V)
    return tot


def letters(re, tb, tc):
    """angles of the two letters s_b, s_c continued from tb, tc"""
    a = np.array([np.angle(c['w'] * np.exp(-1j * tb)) + tb for c in re if c['kind'] == 's'])
    b = np.array([np.angle(c['w'] * np.exp(-1j * tc)) + tc for c in re if c['kind'] == 's'])
    return a[np.argmin(abs(a - tb))], b[np.argmin(abs(b - tc))]


rng = np.random.default_rng(int(sys.argv[1]))
found = 0
for t in range(100000):
    C = normdet(haar(rng))
    try:
        w, re, cr = data(C)
    except AssertionError:
        continue
    if len(w) != 8:
        continue
    cand = [c for c in cr if not c['real'] and 1e-4 < abs(np.log(abs(c['w']))) < 0.05 and abs(c['w']) < 1]
    if not cand:
        continue
    th = np.array([np.angle(c['w']) for c in re])
    for c in cand:
        tp = np.angle(c['w'])
        i = np.searchsorted(th, tp)
        l, r = re[i - 1], re[i % 8]
        if l['kind'] + r['kind'] != 'ss':
            continue
        tb = tp - (tp - np.angle(l['w'])) % (2 * np.pi)
        tc = tp + (np.angle(r['w']) - tp) % (2 * np.pi)
        if min(tp - tb, tc - tp) < 0.1:
            continue
        H = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); H = H + H.conj().T; H -= np.trace(H) / 4 * np.eye(4)
        H /= np.linalg.norm(H)
        try:
            # Newton for the crossing parameter
            s, wp, ok = 0.0, c['w'], False
            f = lambda s, w0: track(crit(C @ expm(1j * s * H)), w0)['w']
            for it in range(12):
                w0 = f(s, wp); w1 = f(s + 1e-4, w0)
                d = (np.log(abs(w1)) - np.log(abs(w0))) / 1e-4
                if abs(np.log(abs(w0))) < 1e-7 or (it and abs(st) < 1e-6):
                    ok = True; break
                st = -np.log(abs(w0)) / d
                if abs(st) > 0.05:
                    break
                s += st; wp = w0
            if not ok:
                continue
            s0 = s - np.log(abs(w0)) / d; slope = d
            hs = 0.02 / abs(slope) * np.array([0.1, 0.2, 0.35, 0.5, 0.7, 0.9, 1.1])
            if hs[-1] > 0.03:
                continue
            res = {}
            for sg in (-1, 1):
                vals, lg = [], []
                for h in hs:
                    CC = C @ expm(1j * (s0 + sg * h) * H)
                    W, RE, CR = data(CC)
                    assert len(W) == 8
                    ttb, ttc = letters(RE, tb, tc)
                    q = track(CR, wp)
                    ttp = tp + np.angle(q['w'] * np.exp(-1j * tp))
                    vals.append(B(CC, ttb, ttc, ttp)); lg.append(np.log(abs(q['w'])))
                res[sg] = np.polyfit(sg * hs, vals, 5)[::-1], np.array(lg)
            CC = C @ expm(1j * s0 * H)
            q = track(crit(CC), wp)
            R, V, idx = real_imag(Fcoef(CC), np.array([np.exp(1j * (np.angle(q['w']) + 1e-9))]))
            jump = res[1][0][1] - res[-1][0][1]
            print('coin %d word %s arc (%.3f, %.3f) theta_p %.3f  B(s0) from both sides %.9f %.9f   jump of B\' %.7f   2 R dlog|w_p|/ds %.7f   ratio %.6f' % (
                t, w, tb, tc, tp, res[-1][0][0], res[1][0][0], jump, 2 * R[0] * slope, jump / (2 * R[0] * slope)), flush=True)
            found += 1
        except (AssertionError, ValueError) as e:
            continue
    if found >= int(sys.argv[2]):
        break

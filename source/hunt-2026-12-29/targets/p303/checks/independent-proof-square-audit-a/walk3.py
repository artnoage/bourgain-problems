"""Walk on a Dirac wall to the first other event; then the local picture of W^c on a small circle around C_1."""
import numpy as np, sys, time
from scipy.linalg import expm, logm
from multiprocessing import Pool
from qw import critical_points, Z, summary
from walls import dirac_plane, dirac_coin, balanced_in, herm, refine, conormal_pair
from dirac import Plane, HD
from walk import path34

PI = np.pi
EPS = 2e-3
NP = 24
MC = 48


def coin(P, c):
    return dirac_coin(P.E, P.K(*c), P.F)


def modpi(x):
    return (x + PI / 2) % PI - PI / 2


def sig_wall(C, N=40, iters=50):
    """critical points other than the Dirac pair, sorted by energy in (0,pi); Dirac energy = 0"""
    r = critical_points(C, N=N, iters=iters, tol=1e-9)
    r = [x for x in r if not (np.linalg.norm(x['T'] - 1) < 1e-7)]
    s = summary(r)
    ok = (s['sad'] - s['min'] - s['max'] == 2)
    return r, ok


def same(a, b):
    return np.linalg.norm(a['T'] - b['T']) < 0.35 and abs(np.vdot(a['u'], b['u'])) > 0.9


def order_labels(r_old, lab_old, r_new):
    """match new to old by nearest"""
    lab = []
    used = set()
    for x in r_new:
        d = [np.linalg.norm(x['T'] - y['T']) + (1 - abs(np.vdot(x['u'], y['u']))) for y in r_old]
        i = int(np.argmin(d)) if d else -1
        if i >= 0 and d[i] < 0.3 and i not in used:
            lab.append(lab_old[i])
            used.add(i)
        else:
            lab.append(None)
    return lab


def interp(pts, t):
    i = min(int(np.floor(t)), len(pts) - 2)
    return pts[i] + (t - i) * (pts[i + 1] - pts[i])


def classify(sa, sb):
    """sa, sb: lists of critical points before/after (sorted by energy)"""
    if len(sa) != len(sb):
        return 'fold'
    return None


def run(seed):
    rng = np.random.default_rng(seed)
    while True:
        P = Plane(dirac_plane(rng))
        if P.cond < 12:
            break
    c0 = rng.standard_normal(4) * rng.choice([0.5, 1, 2], 4)
    pts, case = path34(P, c0, npts=NP)
    # go a little beyond f=0
    last=pts[-1].copy(); wl=last[:2]; ang=0.02
    d=np.sign(pts[-2][0]*wl[1]-pts[-2][1]*wl[0]) or 1.0
    R=np.array([[np.cos(d*ang),-np.sin(d*ang)],[np.sin(d*ang),np.cos(d*ang)]])
    ext=last.copy(); ext[:2]=R@wl
    if HD(ext)*HD(last)>0: pts=pts+[ext]
    out = {'seed': seed, 'case': '/'.join(case), 'HD': HD(c0)}
    # remove repeated points
    q = [pts[0]]
    for x in pts[1:]:
        if np.linalg.norm(x - q[-1]) > 1e-9:
            q.append(x)
    pts = q
    r, ok = sig_wall(coin(P, pts[0]))
    out['start'] = (summary(r), ok)
    if not ok:
        return out
    lab = list(range(len(r)))
    prev = (0.0, r, lab)
    ev = None
    i = 1
    while i < len(pts):
        r2, ok2 = sig_wall(coin(P, pts[i]))
        if not ok2:
            r2, ok2 = sig_wall(coin(P, pts[i]), N=48, iters=60)
        lab2 = order_labels(prev[1], prev[2], r2)
        if len(r2) != len(prev[1]) or lab2 != prev[2]:
            (ta, ra, la), (tb, rb, lb) = prev, (float(i), r2, lab2)
            for it in range(40):
                tm = (ta + tb) / 2
                rm, okm = sig_wall(coin(P, interp(pts, tm)))
                lm = order_labels(ra, la, rm)
                if len(rm) == len(ra) and lm == la:
                    ta, ra, la = tm, rm, lm
                else:
                    tb, rb, lb = tm, rm, lm
                if tb - ta < 1e-7:
                    break
            if len(ra) == len(rb):
                om = np.array([x['omega'] for x in ra])
                gaps = np.concatenate([[om[0]], np.diff(om), [PI - om[-1]]])
                if min(gaps) > 1e-6:  # tracking artefact, not an event: continue
                    prev = (float(i), r2, list(range(len(r2))))
                    i += 1
                    continue
            ev = True
            break
        prev = (float(i), r2, lab2)
        i += 1
    if ev is None:
        out['event'] = 'none'
        return out
    t1 = (ta + tb) / 2
    # which event
    typ = None
    if len(ra) != len(rb):
        typ = 'fold'
    else:
        om = np.array([x['omega'] for x in ra])
        gaps = np.concatenate([[om[0]], np.diff(om), [PI - om[-1]]])
        i = int(np.argmin(gaps))
        out['mingap'] = gaps[i]
        typ = 'third point at the Dirac energy' if i in (0, len(ra)) else 'pair of two other points'
    out['event'] = typ
    out['t1'] = t1
    out['path_end_f0_event_param'] = len(pts) - 1
    # local picture
    C1 = coin(P, interp(pts, t1))
    dt = 1e-5
    Ah = logm(C1.conj().T @ coin(P, interp(pts, t1 + dt))) / (1j * dt)
    Ah = (Ah + Ah.conj().T) / 2
    Ah /= np.linalg.norm(Ah)
    b1, b2 = balanced_in(P.E)
    nu = conormal_pair(b1, b2)
    nu /= np.linalg.norm(nu)
    eps = EPS
    res = []
    M = MC
    phis = (np.arange(M) + 0.5) * 2 * PI / M
    prevr = None
    cross = []
    info = []
    for ph in list(phis) + [phis[0]]:
        C = C1 @ expm(1j * eps * (np.cos(ph) * Ah + np.sin(ph) * nu))
        # full search plus refinement started from the Dirac pair
        r = critical_points(C, N=24, iters=40, tol=1e-9)
        for b in (b1, b2):
            o, k, u, rs, sm = refine(C, 0.0, [0, 0], b)
            T = np.exp(1j * o) * np.exp(1j * (k @ Z))
            if rs < 1e-10 and not any(np.linalg.norm(T - x['T']) < 1e-7 and abs(abs(np.vdot(u, x['u'])) - 1) < 1e-8 for x in r):
                r.append(dict(T=T, u=u, omega=np.mod(o, PI), type='dir', det=0))
        r.sort(key=lambda x: x['omega'])
        if prevr is not None:
            lab_old = list(range(len(prevr)))
            lab_new = []
            for x in r:
                d = [np.linalg.norm(x['T'] - y['T']) + 3 * (1 - abs(np.vdot(x['u'], y['u']))) for y in prevr]
                lab_new.append(int(np.argmin(d)))
            if len(r) != len(prevr):
                cross.append('F')
            else:
                # cyclic order comparison
                inv = 0
                L = lab_new
                n = len(L)
                # count adjacent transpositions modulo rotation
                best = 99
                for s in range(n):
                    R = L[s:] + L[:s]
                    c = sum(1 for a in range(n) for b in range(a + 1, n) if R[a] > R[b])
                    best = min(best, c)
                if best > 0:
                    cross.append('X%d' % best)
        prevr = r
        info.append(len(r))
    out['crossings'] = cross
    out['npoints'] = sorted(set(info))
    return out


if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3:
        NP, MC = int(sys.argv[3]), int(sys.argv[4])
        EPS = float(sys.argv[6]) if len(sys.argv) > 6 else 2e-3
    with Pool(8) as p:
        for o in p.imap_unordered(run, (list(range(a, b)) if len(sys.argv) < 6 else [int(x) for x in sys.argv[5].split(',')])):
            print(o, flush=True)

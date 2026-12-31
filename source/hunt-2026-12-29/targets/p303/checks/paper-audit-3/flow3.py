"""Cascade test of Sections 10.4 and 12.5 (audit 3): the flow on Z_J for J = {}, {j}, {1,2}, r <= 14.
Stage J: x_- is moved by the vector field (I)-(III) of the paper for T_J (projections of a_i, c_i and of h_j, j not in J; h_1 if there is none).
The pairing with b_j, j in J, is kept at a small constant value (the trajectory runs parallel to the stratum at a distance of about 1e-3 in
the gap of the two saddles).  If s_b, s_c on N_i meet for a new i, the next stage J + {i} starts.
Expected by the paper: every cascade ends with a fold (neighbouring s and e merge, or a non-real pair becomes real); never a_i -> 0 or c_i -> 0,
never an exit from M (V -> infinity or another singular surface).
usage: python flow3.py SEED WANT [r]"""
import sys, time
import numpy as np
from walk import *
from periods import *
from flow import HB, expi
from flow2 import analyse, names_of, gram0, find_m2, vec, evalnorm, jac2
import warnings
warnings.filterwarnings('ignore')


def fieldJ(names, G, x, J):
    Gp = np.linalg.pinv(G, rcond=1e-9)
    B = [names.index('b%d' % j) for j in J]
    if B:
        GB = G[np.ix_(B, B)]
        ev = np.linalg.eigvalsh(GB)
        if ev.max() > -1e-6:
            raise RuntimeError('b_j not negative definite: %s' % ev)
        GJ = G - G[:, B] @ np.linalg.solve(GB, G[B, :])
        xJ = x - G[:, B] @ np.linalg.solve(GB, x[B])
    else:
        GJ = G; xJ = x
    nrm = np.sqrt(xJ @ Gp @ xJ); xn = xJ / nrm
    idx = [i for i, n in enumerate(names) if n[0] in 'ac' or (n[0] == 'h' and int(n[1]) not in J)]
    if not idx:
        idx = [names.index('h1')]
    pos = min(xn[i] for i in idx)
    Gs = GJ[np.ix_(idx, idx)]; M = GJ[:, idx]
    ev, U = np.linalg.eigh(Gs)
    dimL = np.linalg.matrix_rank(M, tol=1e-8)
    npos = (ev > 1e-8).sum(); nneg = (ev < -1e-8).sum()
    if npos + nneg == dimL:
        xL = M @ (np.linalg.pinv(Gs, rcond=1e-9) @ xn[idx]); xO = xn - xL
        q = xL @ Gp @ xL
        if npos == 0:
            sh = np.sqrt(-q); ch = np.sqrt(1 + sh * sh)
            return 'I', dimL, nrm * (sh / ch * xO + ch / sh * xL), pos
        ch = np.sqrt(q); sh = np.sqrt(ch * ch - 1)
        return 'II', dimL, nrm * (sh / ch * xL + ch / sh * xO), pos
    for i in range(len(ev)):
        if abs(ev[i]) < 1e-8:
            v = M @ U[:, i]
            if np.linalg.norm(v) > 1e-8:
                return 'III', dimL, nrm * (xn - v / (xn @ Gp @ v)), pos
    raise RuntimeError('field')


def stage(d, J, tlimit=500, maxstep=200):
    t0 = time.time()
    r0 = d['r']; nm = names_of(d['ym']); np_ = names_of(d['yp'])
    G0 = gram0(nm); Gp0 = np.linalg.pinv(G0, rcond=1e-9)
    fm, relK = find_m2(vec(d['ym'], nm), G0)
    if fm is None:
        return d, 'no m (relK %.1e)' % relK, None
    m = fm[0]
    Lcls = [n for n in nm if n[0] in 'ach'] + ['b%d' % j for j in J]
    mL0 = {n: m[nm.index(n)] for n in Lcls}
    x, V0 = evalnorm(d, nm, np_, Gp0); Vmax = V0
    tau = 0.; dt = .02; ncross = []; steps = 0; end = 'maxstep'; minpos = np.inf; typ = '?'; dimL = 0
    while steps < maxstep:
        if time.time() - t0 > tlimit:
            end = 'time'; break
        try:
            Jc = jac2(d, nm, np_, Gp0)
        except Exception as ex:
            try:
                Jc = jac2(d, nm, np_, Gp0, 1e-6)
            except Exception as ex2:
                end = 'jac ' + repr(ex2)[:60]; break
        G = G0 + np.outer(m, m) / 2; Gp = np.linalg.pinv(G, rcond=1e-9)
        x, V = evalnorm(d, nm, np_, Gp0)
        typ, dimL, f, pos = fieldJ(nm, G, x[:8], J); minpos = min(minpos, pos)
        ok = False
        while dt > 1e-8:
            good = True; dn = d; cur = x
            try:
                xm = x[:8] + dt / 2 * f
                fmid = fieldJ(nm, G, xm, J)[2]
                tgt = x[:8] + dt * fmid; tgt = tgt / np.sqrt(tgt @ Gp @ tgt)
                goal = np.concatenate([tgt, x[8:]])
                for it in range(8):
                    df = goal - cur
                    if np.max(abs(df)) < 2e-8:
                        break
                    c, *_ = np.linalg.lstsq(Jc, df, rcond=1e-6)
                    if np.linalg.norm(c) > .05:
                        good = False; break
                    dn = analyse(dn['C'] @ expi(sum(ci * H for ci, H in zip(c, HB))), d['pairs'])
                    if dn['r'] != r0:
                        good = False; break
                    cur, Vn = evalnorm(dn, nm, np_, Gp0)
                good = good and np.max(abs(goal - cur)) < 2e-7
            except Exception as ex:
                good = False
            if good:
                ok = True; break
            dt /= 2
        if not ok:
            end = 'step->0'; break
        ncross += [t for _, t in dn['cross']]
        d = dict(dn); d['ym'], d['yp'] = dn['cur']; d['pairs'] = dn['pairs']; d['cross'] = []
        tau += dt; dt *= 1.5; steps += 1
        fm, relK = find_m2(vec(d['ym'], nm), G0)
        if fm is None:
            end = 'm lost (relK %.1e)' % relK; break
        m = fm[0]
        now = {n: m[nm.index(n)] for n in Lcls}
        if now not in (mL0, {k: -v for k, v in mL0.items()}):
            print('   !!! constant integers changed', mL0, now, fm[1])
        V = evalnorm(d, nm, np_, Gp0)[1]; Vmax = max(V, Vmax)
        g = np.array(d['gaps']); done = False
        for j in (1, 2):
            i = d['Ns'][j - 1]
            if j in J:
                g[i] = np.inf
            elif g[i] < 1e-3:
                end = 'wall b%d' % j; done = True
        if done:
            break
        i = int(np.argmin(g)); pair = d['word'][i] + d['word'][(i + 1) % d['r']]
        if g[i] < 1e-5:
            end = ('FOLD %s |dk| %.3g' % (pair, d['dk'][i])) if pair in ('se', 'es') else '!!! levels meet: %s (phase %s)' % (pair, d['types'][i]); break
        if d['pd'] and min(d['pd']) < 2e-2:
            end = 'FOLD (non-real pair becomes real, distance %.1e)' % min(d['pd']); break
    g = np.array(d['gaps'])
    for j in J:
        g[d['Ns'][j - 1]] = np.inf
    i = int(np.argmin(g)); pair = d['word'][i] + d['word'][(i + 1) % d['r']]
    info = 'J=%s %s dimL %d tau %.3f steps %d V %.0f->%.0f (max %.0f) min pairing on Sigma_J %.2e crossings %s; min gap %.1e %s(%s) |dk| %.2g pd %.1e' % (
        '{' + ','.join(map(str, J)) + '}', typ, dimL, tau, steps, V0, V, Vmax, minpos, ','.join(ncross) or '-', g[i], pair, d['types'][i], d['dk'][i], min(d['pd']) if d['pd'] else np.nan)
    return d, end, info


if __name__ == '__main__':
    seed = int(sys.argv[1]); want = int(sys.argv[2]); rr = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rng = np.random.default_rng(seed); done = 0
    while done < want:
        C = normdet(haar(rng))
        try:
            w, re, cr = word(C)
        except AssertionError:
            continue
        if len(w) == 16 or (rr and len(w) != rr):
            continue
        try:
            d = analyse(C)
        except Exception as ex:
            print('start failed', repr(ex)[:80]); continue
        print('--- coin %d.%d r=%d %s classes %s' % (seed, done, d['r'], d['word'], ' '.join(names_of(d['ym']))), flush=True)
        J = []
        for st in range(4):
            try:
                d, end, info = stage(d, J)
            except Exception as ex:
                print('   stage failed', repr(ex)[:120]); break
            print('   ', info, '=>', end, flush=True)
            if end.startswith('wall'):
                J = sorted(J + [int(end[-1])])
            else:
                break
        done += 1

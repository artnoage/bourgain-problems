"""Pointwise test (no proof) of Lemma G7 (i), (iii) of NOTE-LAW-FOR-RARE-LABELS.md.
At one place the lemma uses only: |g^{m,i}|<=1, alpha|Dg^{m,i}|<=C_1 abar, sum_i pi_m(i)|g^{m,i}|<=eta_m, sum_i pi_m(i) alpha|Dg^{m,i}|<=C_1 eta_m abar.
Random numbers with these properties are drawn (alpha = abar = C_1 = 1), E^o is computed exactly over all values of the free labels,
and the quotients  E^o|Z_J-Z^o|/(bar-eta^2 Z^o),  E^o X_J/(bar-eta^2 Z^o) (C_2=1) are maximised by random search with local improvement."""
import sys, time, itertools
import numpy as np
from numba import njit, prange
from zoom_law import phi_point, R0, R1, RHO11
T0 = np.array(R0); T1 = np.array(R1)

@njit
def expect(zf, vf, pf, zS, vS, Smask, t, t0, s, A, halfZ, gs, dgs, T0, T1):
    """zf, vf, pf: (q, V) values of the free labels (for labels in S: one value of probability one). returns E|Z_J-Z^o|, E X_J, Z^o, E n"""
    q, V = zf.shape; tot = 1
    for m in range(q):
        if not Smask[m]: tot *= V
    b = 1.0 / (4 * s + 2)
    z0 = np.where(Smask, zS, 0.0); v0 = np.where(Smask, vS, 0.0)
    R = np.empty(s + q); P, H0 = phi_point(z0, v0, t, t0, s, T0, T1, R)
    E1 = np.zeros(tot); E2 = np.zeros(tot); E3 = np.zeros(tot)
    for code in range(tot):
        c = int(code) + 0; pr = 1.0; z = z0.copy(); v = v0.copy(); Rl = np.empty(s + q); nex = 0
        for m in range(q):
            if Smask[m]: continue
            i = c % V; c = c // V; pr *= pf[m, i]; z[m] = zf[m, i]; v[m] = vf[m, i]
            if abs(z[m]) > 0.5 * t[m]: nex += 1
        P1, H1 = phi_point(z, v, t, t0, s, T0, T1, Rl)
        E1[code] = pr * b * abs(H1 - H0)
        ph = gs + z.sum(); dp = dgs + v.sum()
        E2[code] = pr * dp * dp * ((1.0 if abs(ph) > A else 0.0) + (1.0 if abs(dp) > A else 0.0))
        E3[code] = pr * nex
    return E1.sum(), E2.sum(), halfZ + b * H0, E3.sum()

def evaluate(par, s, A, C1=1.0):
    """par: dict of raw parameters -> admissible data -> quotients"""
    eta = par['eta']; q = len(eta); eb = np.sqrt(eta).sum()
    if eb > 1: eta = eta / eb ** 2; eb = 1.0
    beta = 1 / (eb * np.sqrt(eta)); t = np.sqrt(eta) / (16 * eb); t0 = min(eb ** 2, 0.5 * RHO11 * t.min() ** 2)
    z = np.clip(par['z'], -1, 1); v = np.clip(par['v'], -1, 1); p = np.abs(par['p']); p = p / p.sum(1, keepdims=True)
    # value 0 is the inactive one; reduce the probabilities of the others until (G.1) holds
    z[:, 0] = 0; v[:, 0] = 0
    for m in range(q):
        need = max((p[m, 1:] * np.abs(z[m, 1:])).sum() / eta[m], (p[m, 1:] * np.abs(v[m, 1:])).sum() / (C1 * eta[m]), 1e-300)
        if need > 1: p[m, 1:] /= need
        p[m, 0] = 1 - p[m, 1:].sum()
    Sm = par['S']; zS = np.clip(par['zS'], -1, 1); vS = np.clip(par['vS'], -1, 1)
    halfZ = 0.5 * (par['dgs'] ** 2 + sum(beta[m] * (p[m] * v[m] ** 2).sum() for m in range(q) if not Sm[m]))
    E1, E2, Zo, En = expect(z, v, p, zS, vS, Sm, t, t0, s, A, halfZ, par['gs'], par['dgs'], T0, T1)
    return E1 / (eb ** 2 * Zo), E2 / (eb ** 2 * Zo), En / eb ** 2

def draw(rng, q, V, s):
    k = int(rng.integers(0, s + 1)); S = np.zeros(q, bool); S[rng.choice(q, min(k, q), replace=False)] = True
    eta = 10.0 ** rng.uniform(-6, 0, q) if rng.random() < .5 else np.full(q, 1.0)
    eta = eta * (10.0 ** rng.uniform(-2, 0) / np.sqrt(eta).sum()) ** 2
    t = np.sqrt(eta) / 16 / np.sqrt(eta).sum()
    z = rng.choice([-1, 1], (q, V)) * np.minimum(1, t[:, None] * 10.0 ** rng.uniform(-.5, 2.5, (q, V)))
    v = rng.choice([-1, 1], (q, V)) * 10.0 ** rng.uniform(-3, 0, (q, V))
    return dict(eta=eta, z=z, v=v, p=10.0 ** rng.uniform(-6, 0, (q, V)), S=S, zS=rng.uniform(-1, 1, q) * 10.0 ** rng.uniform(-3, 0, q),
                vS=rng.uniform(-1, 1, q) * 10.0 ** rng.uniform(-3, 0, q), gs=rng.uniform(-1, 1), dgs=rng.uniform(-1, 1) * 10.0 ** rng.uniform(-6, 0))

def perturb(rng, par, sc):
    r = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in par.items()}
    for k in ('eta', 'z', 'v', 'p', 'zS', 'vS'):
        if rng.random() < .5: r[k] = r[k] * np.exp(sc * rng.standard_normal(r[k].shape))
    if rng.random() < .2: r['dgs'] = r['dgs'] * np.exp(sc * rng.standard_normal())
    return r

if __name__ == '__main__':
    t00 = time.time(); rng = np.random.default_rng(5); Ntr = int(sys.argv[1])
    for s in (1, 2):
        A = 2 * s + 3.0                                     # (s+1)C_1+s+2 with C_1=1
        for q, V in ((2, 2), (3, 2), (5, 2), (8, 2), (11, 2), (4, 3), (6, 3)):
            best = [(-1, None), (-1, None)]; En = 0
            for it in range(Ntr):
                par = draw(rng, q, V, s); e = evaluate(par, s, A); En = max(En, e[2])
                for a in (0, 1):
                    if e[a] > best[a][0]: best[a] = (e[a], par)
            raw = [b[0] for b in best]
            for a in (0, 1):
                sc = 0.5
                for it in range(2 * Ntr):
                    par = perturb(rng, best[a][1], sc); e = evaluate(par, s, A); En = max(En, e[2])
                    if e[a] > best[a][0]: best[a] = (e[a], par)
                    if it % (Ntr // 2) == 0: sc *= .7
            print('s=%d q=%2d values %d: E|Z_J-Zo|/(eb^2 Zo): random %.2f, improved %.2f;  EX/(eb^2 Zo) (A=%g): random %.3f, improved %.3f;  E n/eb^2 <= %.1f (bound 32)' % (
                s, q, V, raw[0], best[0][0], A, raw[1], best[1][0], En), flush=True)
    print('time %.0f' % (time.time() - t00))

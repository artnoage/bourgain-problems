"""Adversarial test of (7.5) and of the steps of my second derivation (one ring variable, cluster of 4 sites).
Weight b: indicator of a set with gaps at all scales around v2 AND around a second point p1 (gap ratio there large), pruned so that (3.1) holds
with the explicit theta_0 computed below.  Final state: V_y = z.  Exterior pole s = xi+i eta anywhere (also in gaps, also almost real).
Reports min over the search of  len_y * N^2 / theta_loc  (theta_loc = theta_0/(k+1)^2 with the k of the interval J of the proof),
and the maximal violation (should be <=0) of each single inequality of the chain (1)-(5)."""
import numpy as np
rng = np.random.default_rng(4)
C = 4; phi0 = np.array([1, .7, -.6, .45]); E = 0.
Zs = np.array([[0.3, -1, .25, -.4], [-1, 0, -1, 0], [.25, -1, -.2, .5], [-.4, 0, .5, .1]])
v2 = 0.2371; h = 1/4; w = 1/64; c0 = 0.02
lo = np.floor(v2/h)*h-h; hi = lo+3*h                       # sfW: dyadic interval of v2 and its two neighbours
# fine dyadic model of b: cells of length 2^-LEV
LEV = 18
n = int(round((hi-lo)*2**LEV)); edges = lo+np.arange(n+1)*2.0**-LEV; mid = 0.5*(edges[1:]+edges[:-1])
m = np.ones(n, bool)
for c, fr in ((v2, .25), (0.41, .8), (0.05, .95), (0.3, .6)):
    for k in range(LEV-3):
        for sg in (-1, 1):
            f = fr/(1 if c != v2 else (1+k)**.7); u = rng.uniform(0, 1-f); d = 0.3*2.0**-k
            a, b_ = sorted((c+sg*d*(.5+.5*u), c+sg*d*(.5+.5*(u+f)))); m &= ~((mid > a) & (mid < b_))
theta0 = 0.02
for k in range(LEV, 1, -1):                                 # pruning of Lemma 3.2
    I = np.floor(mid*2.0**k).astype(np.int64); I -= I.min()
    mass = np.bincount(I, m)*2.0**-LEV
    bad = mass < theta0/(k+1)**2*2.0**-k; m &= ~bad[I]
print('mass of b on W: %.4f of %.4f' % (m.sum()*2.0**-LEV, hi-lo))
cum = np.concatenate([[0], np.cumsum(m)])*2.0**-LEV

def run(sig, xi, eta, beta, direc, phi):
    s = xi+1j*eta; S0 = c0*sig
    k = np.sqrt(beta)*direc; D = v2-1j*w-s; z = v2-1j*w
    Zp = Zs@phi; M = np.diag(np.concatenate([[Zp[0]], Zp[1:]/phi[1:]]))-Zs
    R = lambda v: (z-v)/((v-s)*(z-s))
    kap = lambda v: k/(v-s)                                 # kappa_y(v), so Xi(v) = kk^T/( s - v)*(-1)...
    Xi = lambda v: -np.outer(k, k)/(v-s)*(-1)               # Xi(v) = A_{C,y} G_yy A_{y,C} = kk^T/(v-s)
    e0 = np.eye(C)[0]
    X = lambda v: M-Xi(v)-1j*sig*np.outer(e0, e0)
    def G(v):
        x = np.linalg.solve(X(v), e0); return x[0], kap(v)@x
    Xis = np.linalg.norm(Xi(z), 2)
    if Xis > 2*S0: return None
    # non-inert points v0 of supp b
    r = np.abs(mid-s); t = beta*np.abs(mid-z)/(r*abs(D))
    ni = m & (t >= S0)
    if not ni.any(): return None
    lam = beta/(S0*abs(D))
    i0 = rng.choice(np.where(ni)[0]); v0 = mid[i0]; r0 = r[i0]
    top = min(h, max(r0, lam)); kk = int(np.ceil(-np.log2(top))); LJ = 2.0**-kk
    if kk > LEV: return None
    ja = np.floor(v0/LJ)*LJ; ia = int(round((ja-lo)*2**LEV)); ib = ia+int(round(LJ*2**LEV))
    mJ = cum[ib]-cum[ia]; th = theta0/(kk+1)**2
    g0, y0 = G(z); gs = sig*g0; us = np.sqrt(sig)*y0
    # arc: exact by integrating |a|/|v-zeta_y|^2 over cells
    # g(v) is Moebius: get pole from two values
    v_a, v_b = lo-1.0, hi+1.3
    ga, gb = sig*G(v_a)[0], sig*G(v_b)[0]
    # u_y^2 = -dg/dv = A/(v-p)^2 -> 1/u_y linear in v
    ia_, ib_ = 1/(np.sqrt(sig)*G(v_a)[1]), 1/(np.sqrt(sig)*G(v_b)[1])
    sl = (ib_-ia_)/(v_b-v_a); p = v_a-ia_/sl; A = 1/abs(sl)**2
    F = (np.arctan2(edges-p.real, p.imag))/max(p.imag, 1e-300)*A if p.imag > 0 else None
    if F is None: return None
    ln = np.sum(np.diff(F)[m])
    out = dict(ratio=ln/th, q=abs(1/g0)/sig, Xi=Xis/S0)
    khp = abs(direc@phi)
    out['mJ'] = th*LJ-mJ
    out['us_up'] = abs(us)**2*4*w-1
    out['J_t'] = max(0, (w*S0/6)-np.min(beta*np.abs(mid[ia:ib]-z)/(np.abs(mid[ia:ib]-s)*abs(D))))/S0
    vv = mid[ia:ib][::max(1, (ib-ia)//50)]
    e1 = 0
    for v in vv:
        g, y = G(v); e1 = max(e1, abs(abs(sig*g-gs)-abs(v-z)*abs(us)*np.sqrt(sig)*abs(y))/abs(sig*g-gs))
    out['id'] = e1; out['disp'] = min(abs(sig*G(v)[0]-gs) for v in vv)/c0
    out['khp'] = khp
    return out

best = np.inf; worst = {}
cnt = 0; rec = []
from collections import defaultdict
worst = defaultdict(lambda: -np.inf); mind = np.inf
for trial in range(int(__import__("sys").argv[1])):
    sig = 10**rng.uniform(-6, -2); S0 = c0*sig
    xi = rng.choice([v2, .41, .05, .3, rng.uniform(lo-.5, hi+.5)])+rng.choice([-1, 1])*10**rng.uniform(-6, -1)
    eta = 10**rng.uniform(-9, 1)
    d = rng.normal(size=C)+1j*rng.normal(size=C)*rng.choice([0, 1]); d[1] = 0; d = d/np.linalg.norm(d)
    phi = phi0+np.array([0, *rng.uniform(-.1, .1, 3)])
    if abs(d@phi) < .1: continue
    D = abs(v2-1j*w-xi-1j*eta)
    beta = S0*D*10**rng.uniform(-6, 0.3)
    o = run(sig, xi, eta, beta, d, phi)
    if o is None: continue
    cnt += 1; rec.append((np.log10(sig), np.log10(eta), np.log10(beta/(S0*D)), o['ratio']))
    if o['ratio'] < best: best = o['ratio']; arg = (sig, xi, eta, beta/(S0*D), o)
    for key in ('mJ', 'us_up', 'J_t', 'id'): worst[key] = max(worst[key], o[key])
    mind = min(mind, o['disp'])
print('admissible non-inert cases', cnt)
print('min len_y/theta_loc = %.3g at' % best, arg)
print('max of (theta|J|-int_J b), (4w|u_*|^2-1), (violation of t>=w S0/6 on J), relative error of |g-g_*|=|v-z||u_*||u_y|:', {k: float(v) for k, v in worst.items()})
print('min over J of |g-g_*|/c0 = %.3g' % mind)

rec = np.array(rec)
for nm, c, bins in (('log10 sigma', 0, range(-6, -1)), ('log10 eta', 1, range(-9, 2)), ('log10 lambda=beta/(S0|D|)', 2, range(-6, 2))):
    print(nm, [(b, int(((rec[:, c] >= b) & (rec[:, c] < b+1)).sum()), '%.2g' % rec[(rec[:, c] >= b) & (rec[:, c] < b+1), 3].min()) for b in bins if ((rec[:, c] >= b) & (rec[:, c] < b+1)).any()])

#!/usr/bin/env python3
"""
(S2), both points exceptional for the same label, R << d:  does the maximum of the quotient stay bounded for R/d -> 0?
One configuration of the points of H, ONE maximal family and one choice of the z_a (Lemma S2) are fixed; p is fixed, and p' moves to p
in a fixed direction, R/d = 10^-1, ..., 10^-7.  For every R the linear programme of lp_s2b.py is solved (all functions are free).
Expected from the proof: the values converge (to the maximum of a directional derivative), and the limits are bounded.
"""
import sys, math, os
import numpy as np
import lp_s2b as L

seed = int(sys.argv[1]); n = int(sys.argv[2]); Abar = float(sys.argv[3])
rng = np.random.default_rng(77000+seed)
NS = int(os.environ.get('NS', '7')); SC = float(os.environ.get('SC', '1'))
steps = 10.0**-np.arange(1, NS+1)
# In lp_ratio the variables are measured in units of R.  For very small R the programme is badly conditioned (values up to 1e9);
# SC > 1: units SC*R (the value of the programme is invariant under this scaling).
# The objective is multiplied by OS=1e3 in lp_s2b.py; with OS=1 the solver stops too early for R/d=1e-7 (dual tolerance).
real = L.linprog
def scaled(c, A_ub, b_ub, bounds, method):
    r = real(c, A_ub=A_ub, b_ub=b_ub/SC, bounds=bounds, method=method)
    if r.status == 0: r.fun = r.fun*SC
    return r
L.linprog = scaled
rows = []
for it in range(n):
    conf = L.Conf(rng)
    d0 = 10**rng.uniform(-2, -0.3); t0 = rng.uniform(-3.5, 3.5); y0 = rng.uniform(-3, 3)
    conf.strands.append(L.Strand(rng, y0, t0, True)); conf.pts.append((0, t0, 0.0))
    conf.strands.append(None); conf.pts.append((1, t0, 0.0))            # p', filled in below
    for _ in range(rng.integers(3, 30)):
        dd = d0*10**rng.uniform(0, 1.0) if rng.random() < .6 else d0*rng.uniform(1, 1.6)
        lam = rng.uniform(0, 1)
        y = y0+rng.choice([-1, 1])*lam*dd; t = min(max(t0+rng.choice([-1, 1])*(1-lam)*dd/L.TH, L.I0), L.I1)
        aff = rng.random() < .6
        conf.strands.append(L.Strand(rng, y, t, aff))
        conf.pts.append((len(conf.strands)-1, t, 0.0 if (aff and rng.random() < .6) else min(1.0, dd*10**rng.uniform(-2, 0.1))))
    conf.N[1] |= {0, 1}
    dirn = rng.choice([math.pi/2, -math.pi/2, rng.uniform(0, 2*math.pi)])
    slope = rng.uniform(-2*L.TH, 2*L.TH)
    d = min(max(L.nrm(conf.xh(0)-conf.xh(z)), conf.pts[z][2]) for z in range(2, len(conf.pts)))
    if d <= 0: continue
    pos = []
    for s in steps:
        t1 = t0+s*d*math.cos(dirn); y1 = y0+s*d*math.sin(dirn)
        pos.append((t1, y1))
    # the partition for all positions at once; p' needs a strand while conf.H is evaluated
    conf.strands[1] = conf.strands[0]
    phis, za = L.partition(conf, 1, [conf.xh(0)]+[np.array(x) for x in pos], rng)
    def dct(ph):
        o = {}
        for a, v in enumerate(ph):
            if v > 0: o[za[a]] = o.get(za[a], 0)+v
        return o
    val = []
    for j, (t1, y1) in enumerate(pos):
        st = L.Strand(rng, y1, t1, True); st.ys = np.array([y1+slope*(L.I0-t1), y1+slope*(L.I1-t1)])
        conf.strands[1] = st; conf.pts[1] = (1, t1, 0.0)
        fixed = {0: dct(phis[0]), 1: dct(phis[j+1])}
        L.refs = lambda c, k, pl, r, fixed=fixed: {z: fixed[z] for z in pl}
        r = L.lp_ratio(conf, 0, 1, Abar, L.TH, 0.5, rng)
        val.append(np.nan if r is None else r[0]/(Abar+1))
    rows.append(val)
v = np.array(rows)
q = np.nanmax(v, axis=0)
print(f'seed {seed} Abar {Abar} configurations {len(v)}: max ratio for R/d=1e-1..1e-{NS}:', ' '.join('%.2f' % x for x in q))
rel = np.abs(v[:, 1:]-v[:, -1:])/np.maximum(v[:, -1:], 1e-9)
print('   largest relative difference to the value at the smallest R/d, for R/d=1e-2, 1e-3, ...:', ' '.join('%.1e' % x for x in np.nanmax(rel[:, :-1], axis=0)), flush=True)
if len(sys.argv) > 4:
    for j in np.argsort(-rel[:, -2])[:5]:      # the configurations which are not yet stable at the last but one R/d
        print('   config', j, ' '.join('%.5f' % x for x in v[j]))

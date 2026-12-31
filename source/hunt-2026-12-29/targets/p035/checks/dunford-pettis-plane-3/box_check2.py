#!/usr/bin/env python3
"""The configurations of box_check.py whose value depends on the artificial bound: values for a sequence of bounds, with R rescaled.
In the programme the right sides are divided by R; here they are also computed with the variables in units of 100 R and of 10^4 R (the value is
invariant under this scaling), so that the artificial bound can be made much larger without bad conditioning."""
import sys, io, contextlib
import numpy as np
import lp_s2b as L
seed, n, Abar = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = np.random.default_rng(5000+seed)
real = L.linprog
scale = [1.0]
def scaled(c, A_ub, b_ub, bounds, method):
    r = real(c, A_ub=A_ub, b_ub=b_ub/scale[0], bounds=bounds, method=method)
    if r.status == 0: r.fun = r.fun*scale[0]
    return r
L.linprog = scaled
for it in range(n):
    conf = L.conf_special(rng, 'far')
    st = rng.bit_generator.state; out = []
    for B, sc in ((1e9, 1.0), (5e9, 1.0), (1e9, 100.0), (1e9, 1e4)):
        rng.bit_generator.state = st; L.BOX = B; scale[0] = sc
        buf = io.StringIO(); info = {}
        with contextlib.redirect_stdout(buf):
            r = L.lp_ratio(conf, 0, 1, Abar, L.TH, 0.5, rng, info=info)
        out.append(np.nan if r is None or 'LP status' in buf.getvalue() else r[0]/(Abar+1))
        if B == 5e9 and not (np.isnan(out[0]) or np.isnan(out[1])) and abs(out[0]-out[1]) <= 1e-3*max(out): break
    if len(out) > 2:
        print(f'seed {seed} Abar {Abar} it {it} R {info["R"]:.1e} R/d {info["R"]/conf.d(1, conf.xh(0)):.1e}: bound/R 1e9: {out[0]:.4f}  5e9: {out[1]:.4f}  1e11: {out[2]:.4f}  1e13: {out[3]:.4f}', flush=True)

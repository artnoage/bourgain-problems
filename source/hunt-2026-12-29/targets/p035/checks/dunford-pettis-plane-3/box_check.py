#!/usr/bin/env python3
"""Check of the artificial bound |variable| <= BOX in lp_s2b.py: every configuration of the kind 'far' is solved with BOX=1e9 and with BOX=5e9
(the same random numbers); configurations for which one of the programmes was not solved are counted separately."""
import sys, io, contextlib
import numpy as np
import lp_s2b as L
seed, n, Abar = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = np.random.default_rng(5000+seed)
worst = 0.0; uns = 0; cnt = 0; small = 0; mx = [0.0, 0.0]
for it in range(n):
    conf = L.conf_special(rng, 'far')
    st = rng.bit_generator.state; val = []; bad = False
    for B in (1e9, 5e9):
        rng.bit_generator.state = st; L.BOX = B
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r = L.lp_ratio(conf, 0, 1, Abar, L.TH, 0.5, rng)
        bad |= 'LP status' in buf.getvalue()
        val.append(np.nan if r is None else r[0]/(Abar+1))
    if np.isnan(val[0]): continue
    if bad: uns += 1; continue
    cnt += 1; worst = max(worst, abs(val[0]-val[1])/max(val)); small += abs(val[0]-val[1]) > 1e-3*max(val)
    mx = [max(mx[0], val[0]), max(mx[1], val[1])]
print(f'seed {seed} Abar {Abar} compared {cnt}, not solved {uns}; largest relative difference {worst:.1e}; differences > 1e-3: {small}; maxima {mx[0]:.3f} {mx[1]:.3f}', flush=True)

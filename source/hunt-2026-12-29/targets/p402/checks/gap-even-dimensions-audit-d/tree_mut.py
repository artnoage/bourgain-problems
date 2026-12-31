#!/usr/bin/env python3
"""Negative controls for tree_sim.py: change one rule of the tree, the program must report failures."""
import re, sys
from collections import Counter
src = open('tree_sim.py').read().split("if __name__ == '__main__':")[0]
MUT = [
 ('(B2) uses i_c instead of the last 0-free time', "i0 = s.pat.last(om, ic, F0)\n        if i0 is None:", "i0 = ic\n        if i0 is None:"),
 ('Prop 6.2 uses omega_c instead of the first 0-free time', "i0 = s.pat.first(oc, al, F0)", "i0 = oc"),
 ('Case 3.1 up to t+5K8 instead of t+3K8', "if ic <= t + 3 * K8:", "if ic <= t + 5 * K8:"),
 ("Case 3.1: z' = last 1-free time", "zz = pat.last(t, ic, F0); need(zz is not None, 'Case 3.1: z\\' exists')", "zz = pat.last(t, ic, F1)"),
 ('z~ = first 1-free time in (x2)', "zt = i if x1 else pat.first(i5, ic, F0)", "zt = i if x1 else i5"),
 ('3.2.2 also for |g_c| < 3K3', "if gclen >= K3:\n            zt", "if gclen >= 60 * K3:\n            zt"),
 ('3.2.2: z# = omega_c-N0+K', "zs = oc - N0 + 3 * K", "zs = oc - N0 + K"),
 ('splitting region alpha+10K', "region = (al + 20 * K, al + K3 - 20 * K)", "region = (al + 10 * K, al + K3 - 20 * K)"),
 ('J shifted by K', "J0, J1 = z + N0 - 2 * K, z + N0 - K\n        region", "J0, J1 = z + N0 - K, z + N0\n        region"),
 ('Case 2 with gaps up to 3K4', "long = [g for g in gaps if g[1] - g[0] >= K4]", "long = [g for g in gaps if g[1] - g[0] >= 3 * K4]"),
 ('(A) with distance K/1000', "if f is not None and 2 * (l - f) >= K:\n            v1, v0 = f, l", "if f is not None and l > f:\n            v1, v0 = f, l"),
 ('b used with i_c-1 (range too far left)', "a = ('a' + tag, om - 1 - K, v1 + K)", "a = ('a' + tag, al - 1 - K, v1 + K)"),
]
nn = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
for name, old, new in MUT:
    assert old in src, name
    ns = {}
    exec(compile(src.replace(old, new), 'mut', 'exec'), ns)
    stat, bad = ns['main'](nn, 5, verbose=False)
    c = Counter(b[1] for b in bad)
    print(f'{len(bad):6d} failures of {nn}: {name}: {dict(c.most_common(2))}')

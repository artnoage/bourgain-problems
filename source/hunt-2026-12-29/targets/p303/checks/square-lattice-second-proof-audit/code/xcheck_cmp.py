"""C++ pairings against pairings.py on random coins."""
import numpy as np, subprocess, sys
from auditlib import *
from pairings import *
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2])
Cs = [haar(rng) for _ in range(n)]
inp = '\n'.join(' '.join('%.17g %.17g' % (x.real, x.imag) for x in C.ravel()) for C in Cs)
out = subprocess.run(['./xcheck'], input=inp, capture_output=True, text=True).stdout.splitlines()
mx = 0
for C, L in zip(Cs, out):
    f = L.split(); P = Periods(C)
    v = [float(x) for x in f[4:20]]
    w = []
    for tab in (P.minus, P.plus):
        for k in (1, 2): w += [tab['h', k], tab['b', k], tab.get(('a', k), 0), tab.get(('c', k), 0)]
    e = max(abs(a-b)/max(1, abs(b)) for a, b in zip(v, w)); mx = max(mx, e)
    print(f[0], f[1], f[2] == P.K.word(), 'track err', f[3], 'max rel diff %.1e' % e, 'V', f[21], f[22], 'ms', f[24], f[25], flush=True)
print('max', mx)

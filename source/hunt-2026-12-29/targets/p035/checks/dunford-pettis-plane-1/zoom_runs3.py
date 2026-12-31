"""(a) label 2 excited at ALL scales with probability pi (one window): the pathwise damping can be weak there, only the sure bound |u|<=A_1 helps;
expected: E^o|u|/bar-eta^2 bounded by a multiple of A_1 = 10, uniformly in the number of scales.  (b) other densities |y|^gamma, long windows.  (c) s=2."""
import time
from zoom_test import *
t00 = time.time()
print('(a) one window', flush=True)
for w in (100, 200, 400, 800):
    run(0.0, 1.2, 1, w, 10.0, 1.0, 1.0)
print('(b) gamma = 2 and -0.6', flush=True)
for nwin in (1, 2, 4):
    run(2.0, 1.2, nwin, 100, 10.0, 0.5, 1.0)
for nwin in (1, 2, 4):
    run(-0.6, 1.2, nwin, 100, 10.0, 0.5, 1.0, X=12.0)
print('(c) s = 2', flush=True)
for nwin in (1, 2, 4):
    run(0.0, 1.2, nwin, 100, 10.0, 1.0, 1.0, s=2)
print('time %.0f' % (time.time() - t00), flush=True)

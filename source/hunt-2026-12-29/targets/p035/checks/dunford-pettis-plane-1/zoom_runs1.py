import time
from zoom_test import *
t00 = time.time()
for nwin in (3, 6, 12, 24):
    run(0.0, 3.0, nwin, 25, 10.0, 0.3, 1.0)
print('time %.0f' % (time.time() - t00), flush=True)
for nwin in (3, 6, 12, 24):
    run(2.0, 3.0, nwin, 25, 10.0, 0.15, 1.0, X=5.0)
print('time %.0f' % (time.time() - t00), flush=True)

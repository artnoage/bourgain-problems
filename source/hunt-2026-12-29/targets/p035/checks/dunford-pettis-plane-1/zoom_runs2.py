import time
from zoom_test import *
t00 = time.time()
for om in (0.7, 1.2, 2.0, 4.0):
    run(0.0, om, 1, 40, 10.0, 0.5, 1.0)
for nwin in (1, 2, 4, 8):
    run(0.0, 1.2, nwin, 100, 10.0, 1.0, 1.0)
print('time %.0f' % (time.time() - t00), flush=True)

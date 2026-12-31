"""F3: dependence on A_1 = K_1 (toy truncation A = 1); conditioned label of amplitude 1, rare label with slope 1 at all scales."""
from zoom_long import *
for K1 in (10.0, 20.0):
    for w in (800, 1600, 3200, 6400):
        long_run('F3b', 0.0, (1.2,), 1.0, 1, w, 1.0, 1, K1=K1, etac=1e-8, dn=0.1, show=[1], old=False)

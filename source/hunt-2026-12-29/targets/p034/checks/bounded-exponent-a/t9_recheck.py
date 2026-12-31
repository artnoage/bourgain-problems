# The line of t8 with z = -3.5 (group Z_4^3, |A| = 45, t = 0.3, 80 samples) repeated with fresh seeds and more samples.
import numpy as np
import t3_flow
for seed in (101, 102, 103):
    t3_flow.rng = np.random.default_rng(seed)
    t3_flow.run((4, 4, 4), 45, 0.3, 0.7, (0.3,), 1200)

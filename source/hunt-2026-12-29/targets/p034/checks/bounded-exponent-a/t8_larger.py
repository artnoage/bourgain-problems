# The same test as t3 in larger groups (up to 128 points, up to 127 constraints).
import numpy as np
import t3_flow
t3_flow.rng = np.random.default_rng(8)
t3_flow.run((2,) * 6, 40, 0.3, 0.7, (0.3, 1.0), 120)
t3_flow.run((4, 4, 4), 45, 0.3, 0.7, (0.3, 1.0), 80)
t3_flow.run((3, 3, 3, 3), 60, 0.35, 0.7, (0.3, 1.0), 80)
t3_flow.run((2,) * 7, 100, 0.3, 0.6, (0.3, 1.0), 60)

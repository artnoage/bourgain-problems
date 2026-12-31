"""(3) Large quadruples: kappa.omega/(kappa.z) at the standing wave of mode 1 with mass I (all orders in I), f = b y + c y^2.
If omega_j had a term c_1/j, the ratio would grow like a (Lemma 3.11(a), G = t^(-1/2)).  The leading term must be -(b^2/4) I^2."""
import numpy as np
from quadruple_divisor import spectrum, quads
qs = [q for q in quads(150) if q[0] >= 20]
K = 220
for (b, c, I) in ((1.0, 0.0, 0.05), (1.0, 0.0, 0.5), (-1.0, 0.0, 0.3), (1.0, 2.0, 0.05), (1.0, -3.0, 0.3)):
    om = spectrum(I, b, c, K)
    rows = []
    for (a, bb, cc, d) in qs:
        kz = 1 / a**2 + 1 / bb**2 - 1 / cc**2 - 1 / d**2
        kw = om[a-1] + om[bb-1] - om[cc-1] - om[d-1]
        rows.append((a, kw / kz, kz * a * a, kw))
    r = np.array(rows)
    lo, hi = r[r[:, 0] < 40], r[r[:, 0] >= 60]
    print("b=%4.1f c=%4.1f I=%.2f: %d quadruples, kappa.z*a^2 from %.4f to %.3f ; ratio for 20<=a<40 in [%.6f,%.6f], for a>=60 in [%.6f,%.6f] ; -(b^2/4)I^2 = %.6f"
          % (b, c, I, len(r), r[:, 2].min(), r[:, 2].max(), lo[:, 1].min(), lo[:, 1].max(), hi[:, 1].min(), hi[:, 1].max(), -b*b*I*I/4))

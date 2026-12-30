"""
Trace count for P_0 = I - G F (numerical evidence only).

From the proof of Prop. 2.3(3):  int_{-X}^{X} (p^2 - q^2) dy = X + delta'(k) - sin(2kX + 2 delta(k))/(2k) + o(1).
Compare with the free waves cos(ky) (even) and sin(ky) (odd) and integrate over 0 < k < infinity.
As delta(0) = 0, this gives for the real dimension of Ran P_0

    even sector:  1 - 2 delta_+(infinity)/pi ,      odd sector:  - 2 delta_-(infinity)/pi .

(S2), (S3), (S4) predict 4 (iQ, Lambda Q, i y^2 Q, rho) and 2 (Q', i y Q).
An additional eigenvalue, inside or outside the essential spectrum, would change the count.
"""
import numpy as np
from dw import Waves

k = np.concatenate([[1e-6], np.linspace(0.01, 12, 1200), np.linspace(12.05, 60, 960)])
W = Waves(k, L=6.0, n=12000)
for s, free in (("+", 1), ("-", 0)):
    d = W.delta[s]
    m = k > 20
    # delta(k) = delta_inf + a/k + b/k^3
    M = np.stack([np.ones(m.sum()), 1 / k[m], 1 / k[m] ** 3], axis=1)
    c, *_ = np.linalg.lstsq(M, d[m], rcond=None)
    print("sigma", s, " delta(0)=%.2e" % d[0], " delta(12)/pi=%.5f" % (np.interp(12, k, d) / np.pi),
          " delta(60)/pi=%.5f" % (d[-1] / np.pi), " delta(inf)/pi=%.6f" % (c[0] / np.pi),
          " dim =", round(float(free - 2 * c[0] / np.pi), 5), " largest phase step", float(np.max(np.abs(np.diff(d)))))

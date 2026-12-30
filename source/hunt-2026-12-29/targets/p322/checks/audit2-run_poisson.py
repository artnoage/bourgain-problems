"""Runs poisson.c in parallel and averages; prints mean, second factorial moment, TV distance to the product Poisson law
with intensity N'(E0) (value from (0.2))."""
import re
import subprocess
import sys
import numpy as np
from math import exp, factorial
from common import Law

lam, E0 = float(sys.argv[1]), float(sys.argv[2])
xs = sys.argv[3].split(",")
hh = 2e-3
rho = (Law(lam, E0 + hh, M=2 ** 18).N()[0] - Law(lam, E0 - hh, M=2 ** 18).N()[0]) / (2 * hh)
print(f"lambda={lam} E0={E0} N'(E0)~{rho:.5f} windows {xs}")
for n, S in [(500, 400000), (2000, 200000), (8000, 100000), (32000, 40000), (128000, 12000)]:
    ps = [subprocess.Popen(["./poisson", str(lam), str(E0), str(n), str(S), str(100 * n + s)] + xs,
                           stdout=subprocess.PIPE, text=True) for s in range(8)]
    outs = [p.communicate()[0] for p in ps]
    k = len(xs) - 1
    mean = np.zeros(k); fac = np.zeros(k); fail = np.zeros(k); P = np.zeros((k, 7)); cross = 0.0
    for o in outs:
        w = re.findall(r"mean=(\S+)\s+E X\(X-1\)=(\S+)\s+mean\^2=\S+\s+P\(cut fails\)=(\S+)\n\s+P\(k\):(.*)\n", o)
        for i, (a, b, c, d) in enumerate(w):
            mean[i] += float(a) / 8; fac[i] += float(b) / 8; fail[i] += float(c) / 8
            P[i] += np.array([float(z) for z in d.split()]) / 8
        cross += float(re.search(r"E X1X2=(\S+)", o).group(1)) / 8
    line = f"n={n:6d}:"
    for i in range(k):
        m = rho * (float(xs[i + 1]) - float(xs[i]))
        pois = np.array([exp(-m) * m ** j / factorial(j) for j in range(7)])
        tv = 0.5 * np.abs(P[i] - pois).sum()
        line += f"  [U{i+1}: mean {mean[i]:.4f} (limit {m:.4f}); E X(X-1) {fac[i]:.4f} (limit {m*m:.4f}); TV {tv:.4f}; cut fails {fail[i]:.4f}]"
    line += f"  cov(X1,X2)={cross-mean[0]*mean[1]:+.4f}"
    print(line, flush=True)

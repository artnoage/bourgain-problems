import numpy as np, re
from dirac import Plane, HD
from walls import dirac_plane
from walk import path34
rows = []
for l in open('walk2c.txt'):
    m = re.search(r"'seed': (\d+), .*'event': '([^']*)', 't1': ([0-9.e+-]+)", l)
    if m:
        rows.append((int(m.group(1)), m.group(2), float(m.group(3))))
for seed, ev, t1 in rows:
    rng = np.random.default_rng(seed)
    while True:
        P = Plane(dirac_plane(rng))
        if P.cond < 12:
            break
    c0 = rng.standard_normal(4) * rng.choice([0.5, 1, 2], 4)
    pts, case = path34(P, c0, npts=40)
    last = pts[-1].copy(); wl = last[:2]; ang = 0.02
    d = np.sign(pts[-2][0] * wl[1] - pts[-2][1] * wl[0]) or 1.0
    R = np.array([[np.cos(d * ang), -np.sin(d * ang)], [np.sin(d * ang), np.cos(d * ang)]])
    ext = last.copy(); ext[:2] = R @ wl
    if HD(ext) * HD(last) > 0:
        pts = pts + [ext]
    q = [pts[0]]
    for x in pts[1:]:
        if np.linalg.norm(x - q[-1]) > 1e-9:
            q.append(x)
    i = min(int(np.floor(t1)), len(q) - 2)
    c = q[i] + (t1 - i) * (q[i + 1] - q[i])
    w = c[:2] / np.linalg.norm(c[:2])
    g = [w[0] * P.al[j] + w[1] * P.be[j] for j in (0, 1)]
    print(seed, ev, 't1 %.3f of %d' % (t1, len(q) - 1), 'f/|w|^2 = %.2e' % (g[0] * g[1]), 'factors %.1e %.1e' % tuple(g))

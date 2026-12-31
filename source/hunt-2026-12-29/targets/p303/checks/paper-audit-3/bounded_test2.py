"""Triple real point (non-minimal limit): V grows, min pairing * sqrt(V) stays bounded (Proposition 11.2). usage: python bounded_test2.py"""
from bounded_test import *
for seed in range(11, 23):
    rng = np.random.default_rng(seed)
    u = rng.normal(size=4) + 1j * rng.normal(size=4); u /= np.linalg.norm(u)
    al = rng.uniform(1, 5)
    Cb = np.eye(4) + (np.exp(1j * al) - 1) * np.outer(u, u.conj())
    H = randherm(rng)
    out = []
    for e in (.3, .2, .14, .1, .07, .05, .035, .025):
        try:
            d, V, p, ph = row(Cb @ expi(e * H)); out.append('%.3g: V %.0f min %.3f m*sqrtV %.2f' % (e, V, min(p), min(p) * V ** .5))
        except Exception as ex:
            out.append('%.3g: -' % e)
    print('seed', seed, ' | '.join(out), flush=True)

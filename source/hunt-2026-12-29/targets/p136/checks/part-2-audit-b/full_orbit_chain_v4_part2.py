"""Remaining runs of full_orbit_chain_v4.py, one per process: python3 full_orbit_chain_v4_part2.py {fast|long|above|strong|lemma}"""
import sys, numpy as np
import full_orbit_chain_v4 as V
from full_orbit_chain_v4 import P, R, half, mid, chain, info, e_
_h, _m = V.half, V.mid
TOL = 2e-9
V.half = lambda *a, **k: _h(*a, tol=TOL, **k); V.mid = lambda *a, **k: _m(*a, tol=TOL, **k)
job = sys.argv[1]; P.vs = 1e-3; b = 36000
if job == 'fast': info(); chain([(b, 3*b+6*j) for j in range(5)], 'still faster')
if job == 'long': info(); chain([(b, 3*b+3*j) for j in range(13)], 'longer chain')
if job == 'above': info(); chain([(b, 3*b+20*j) for j in range(4)], 'force ratio above 1')
if job == 'strong': P.vs = 0.05; info(); chain([(900, 2700+j) for j in range(5)], 'coupling too strong for (10.17), slow turning')
if job == 'lemma':
    info(); print("Lemma 10.7(c): g=(Q0,X0), g'=(Q1,X1) with phases away from pi; value of d(g,g')-R l'-S_e^+(g)-S_e^-(g')")
    g, g1 = (1e-3, 0.4/P.k1, -0.3/P.k2), (-2e-3, -0.7/P.k1, 0.5/P.k2); al = 0.65; e = e_(al); H = lambda *a: _h(*a, tol=1e-10); Sp, Sm = H(1, al, g), H(-1, al, g1)
    print(f"   S_e^+(g)={Sp['exc']:.12f}, S_e^-(g')={Sm['exc']:.12f}, unit vs*sqrt(mu)={P.vs*np.sqrt(P.mu):.2e}, residual {max(Sp['res'],Sm['res']):.0e}", flush=True)
    for l_ in (3e2, 1e3, 1e4, 1e5):
        th = al
        for _ in range(5):
            a, c = H(1, th, g), H(-1, th, g1); gap = l_*e-(a['z1'][1:3]-a['z0'][1:3])-(c['z1'][1:3]-c['z0'][1:3]); new = np.arctan2(gap[1], gap[0]); ch = abs(new-th); th = new
            if ch < 1e-13: break
        d = a['act']+c['act']+R*np.hypot(*gap); print(f"   l'={l_:.0e}: {d-R*l_-Sp['exc']-Sm['exc']:+.3e}   (times l': {(d-R*l_-Sp['exc']-Sm['exc'])*l_:+.3e}), direction differs from e by {th-al:+.1e}", flush=True)

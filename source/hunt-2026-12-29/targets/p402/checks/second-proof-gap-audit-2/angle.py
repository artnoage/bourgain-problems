"""Test of the angle lemma 4.2 in the critical example: generators that turn R by a right angle.
For letters b in S_tau with q_b near Q1 and p_b near Q2 (precision tau^th), Q1,Q2 circles contained in the limit set's closure family
{R, h(R)}, we compute the angle beta(b) between b(Q2) and Q1 and the share of letters with ||beta|| > tau^0.3."""
import numpy as np
from sim import gens, delta_and_h
from words import letters
np.seterr(all="ignore")
def dirclass(w): return np.angle(w) % np.pi
def norm(t): t = t % np.pi; return np.minimum(t, np.pi-t)
for kind in ("turn", "turn2"):
    g = gens(kind); s, m1, W, Zp, mu = delta_and_h(g, 4)
    # circles: R itself (M(w) = -1/(w-37)), and the line g5(R): through q=5 with direction i  (M(w) = -i*(...)): M = -1/( (w-5)/i - 37)
    M = {"R": (37.0+0j, 1.0+0j), "iR+5": (5+37j, 1j)}   # (pole P, residue B), M(w) = A - B/(w-P); Im M=0 on the circle
    def val(name, w): P, B = M[name]; return -B/(w-P)
    def der(name, w): P, B = M[name]; return B/(w-P)**2
    for tau in (1e-2, 1e-3, 1e-4, 1e-5):
        S, _, _ = letters(g, tau); n = len(S); row = []
        for th in (0.85, 0.45):
            for Q1 in M:
                for Q2 in M:
                    near = (np.abs(val(Q1, S[:, 0]).imag) <= tau**th*1e-3*1.37**2) & (np.abs(val(Q2, S[:, 1]).imag) <= tau**th*1e-3*1.37**2)
                    be = norm(dirclass(S[:, 2])+dirclass(der(Q1, S[:, 0]))+dirclass(der(Q2, S[:, 1])))
                    row.append(f"{th}:{Q1},{Q2}: near {near.sum()/n:.3f} bad {(near & (be > tau**0.3)).sum()/n:.4f}")
        print(kind, f"tau={tau:.0e} #S={n}", " | ".join(row))

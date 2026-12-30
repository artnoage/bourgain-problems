"""Consistency test (not needed for the proof): the validated signs change exactly where the (non-rigorous) finite elements put the best constants.
fem_check.py:  (A) 0.0846, (B) 0.2347, (C) 0.2852, (D) 0.3359, (E) 0.3436."""
import own_validated as o
beta = o.hull(o.rat(o.M0, 10**50), o.rat(o.M0+1, 10**50))
P = {p[0]: p for p in o.PROBLEMS}
for name, d1, d2 in (("A", 845, 847), ("B", 2346, 2349), ("C", 2850, 2854), ("D", 3357, 3361), ("E", 3434, 3438)):
    for d in (d1, d2):
        delta = (d, 10000)
        y, st, zeros, pos, n, _ = o.sweep(beta, delta, (P[name],), 24, 44, 80)
        Winf, res, nozero = o.tail(y, st[name], 24, delta, P[name])
        txt = f"({name}) delta = {d/10000:.4f}: zeros {len(zeros[name])}, no further zero {nozero}, W_inf = {o.show(Winf, 10)}"
        if res:
            txt += f", (phi,f) = {o.show(res[1], 8)}  -> {'negative' if res[1][1] < 0 else 'POSITIVE' if res[1][0] > 0 else 'undecided'}"
        print(txt, flush=True)

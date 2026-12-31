"""The single 'violation' printed by the published script second-proof-check1.py: recompute that trial with exact lifts."""
import re, numpy as np, math
import check2_deterministic as c2
src = open('../second-proof-check1.py').read()
src = src.replace("        bad += 1", "        bad += 1; print('trial', trial, 'lam', lam, 'n', n, 'j', j, 'gap', w, 'grid sum/pi', s/np.pi); SAVED.append((lam, V.copy(), I, j))")
SAVED = []
exec(src.split("# check 4")[0], globals())
for lam, V, I, j in SAVED:
    V = [int(v) for v in V]
    La, Lb = c2.left_phases(V, float(lam), I[0]), c2.left_phases(V, float(lam), I[1])
    Ra, Rb = c2.right_phases(V, float(lam), I[0]), c2.right_phases(V, float(lam), I[1])
    print("exact lifts: (osc L + osc R)/pi =", ((La[j] - Lb[j]) + (Rb[j] - Ra[j])) / math.pi)

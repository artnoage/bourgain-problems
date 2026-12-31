"""Tests with the maximiser nu^M in small groups:
 (1.2) of Proposition 1; q(Act) <= 8 delta^-4 D; the second order estimate of Lemma 2.1 of [BE] with the projection Pi_M;
 the ratio |Act(M)| / (kappa^2 d) for Gaussian M (observation only)."""
import numpy as np, time, itertools, sys
from maximiser import *
from t1_helpers import qmax

rng = np.random.default_rng(34)
t0 = time.time()

def run(shape, nA, v, delta, reps, second=False):
    chi = characters(shape)
    allchar = [k for k in np.ndindex(*shape) if any(k)]
    sl12, slq, na, ratio2 = [], [], [], []
    l1max, l2max = 0, 0
    for r in range(reps):
        A = [allchar[i] for i in rng.choice(len(allchar), size=nA, replace=False)]
        M = {a: np.sqrt(v / nA) * complex(*rng.standard_normal(2)) for a in A}
        f = function_of(M, shape)
        g, kh, V, viol, gap, it = solve(f, delta)
        if viol > 1e-9 or gap > 1e-9:
            print("  not converged", shape, viol, gap, it); continue
        act, D = info(g, delta)
        na.append(len(act))
        # omega
        om = 0.0
        for a in A:
            for h in (chi(a).real, chi(a).imag):
                p, c = projection(h, act, g, chi)
                om += np.mean(p * p * g)
                l1max = max(l1max, np.abs(c[1:]).sum() if len(act) else 0)
                l2max = max(l2max, (np.abs(c[1:]) ** 2).sum() ** .5 if len(act) else 0)
        om /= nA
        X = sum(chi(a).real for a in A) / nA          # X/d
        for w in (0.1 * v, v, 10 * v):
            left = 16 * w * om
            right = 2 * D + 0.5 * (len(act) + 1) * np.log(2) + logmean(32 * w * X)
            sl12.append(left / right)
            assert left <= right + 1e-9
        q = qmax([tuple(a) for a in act], shape) if 0 < len(act) <= 14 else None
        if q:
            assert q <= 8 * delta ** -4 * D + 1e-9
            slq.append(q / (8 * delta ** -4 * D))
        if second and act:
            xi = {a: complex(*rng.standard_normal(2)) for a in A}
            nrm = sum(abs(z) for z in xi.values())
            hx = function_of(xi, shape) / nrm
            p, _ = projection(hx, act, g, chi)
            quad = 0.5 * np.mean((hx - p) ** 2 * g)
            for s in (3e-2, 1e-2):
                g2, _, V2, vi2, ga2, _ = solve(f + s * hx, delta, tol=1e-13, k0=kh)
                ratio2.append((s, (V2 - V - s * np.mean(hx * g)) / (s * s * quad)))
    print(f"G={shape}, |A|={nA}, kappa^2 d={v}, delta={delta}: mean |Act|={np.mean(na):.2f} (max {max(na)}), "
          f"|Act|/(2 kappa^2 d)={np.mean(na)/(2*v):.2f}, max left/right in (1.2)={max(sl12):.3f}, "
          f"max q/(8 delta^-4 D)={max(slq) if slq else float('nan'):.4f}, max l1 coeff sum={l1max:.2f}, max l2={l2max:.2f}")
    if ratio2:
        for s in (3e-2, 1e-2):
            print(f"   second order quotient [V(M+xi)-V(M)-int H_xi]/(half norm of (1-Pi)H_xi squared) at size {s}: min {min(x for t,x in ratio2 if t==s):.4f}")
    sys.stdout.flush()

run((11,), 10, 1.0, 0.3, 12, second=True)
run((11,), 5, 3.0, 0.3, 12, second=True)
run((31,), 12, 2.0, 0.2, 12)
run((31,), 30, 4.0, 0.2, 10)
run((5, 5), 12, 3.0, 0.25, 10, second=True)
run((2, 2, 2, 2), 9, 3.0, 0.25, 10)
run((101,), 40, 4.0, 0.15, 6)
print(f"time {time.time()-t0:.1f} s")

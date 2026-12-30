"""The gap of Lemma 4.8 in the model on the curve Theta = 0.1 itself (toy_excess.py uses the coarse grid of phases k pi/4, where Theta >= 0.29).
S_e^+-(g) by the boundary value problem of toy_excess.py; 32 points of the curve; several directions e."""
import numpy as np
from multiprocessing import Pool
from toy import params
from toy_excess import solve_half

R = 0.5


def curve(n):
    out = []
    for k in range(n):
        th = 2 * np.pi * (k + 0.5) / n
        lo, hi = 0.0, 1.0          # radius with 2 - cos(r cos) - cos(r sin) = 0.1
        for _ in range(60):
            r = 0.5 * (lo + hi)
            if 2 - np.cos(r * np.cos(th)) - np.cos(r * np.sin(th)) < 0.1:
                lo = r
            else:
                hi = r
        out.append((r * np.cos(th), r * np.sin(th)))
    return out


def job(a):
    kap, the, T = a
    par = params(kap=kap); mu, eps0 = par[0], par[1]
    e = np.array([np.cos(the), np.sin(the)])
    X0 = np.array([np.pi / 2, np.pi / 2]) / kap
    res = []
    for sign in (1, -1):
        c0 = solve_half((0, *X0), e, par, R, sign, T=T)[0]
        v = [((solve_half((0, *(X0 + np.array(p) / (2 * kap))), e, par, R, sign, T=T)[0] - c0) / (eps0 * np.sqrt(mu)), p) for p in curve(32)]
        res.append(min(v) + max(v)[:1])
    return a, res


if __name__ == "__main__":
    jobs = [(k, th, 60.0) for k in (0.5, 0.35, 0.2, 0.1, 0.05, 0.02) for th in (0.7, 2.2, 3.9, 5.5)]
    with Pool() as p:
        out = p.map(job, jobs, chunksize=1)
    for k in (0.5, 0.35, 0.2, 0.1, 0.05, 0.02):
        sel = [o for o in out if o[0][0] == k]
        mn = min((r[0], r[1], o[0][1], s) for o in sel for s, r in zip("+-", o[1]))
        mx = max(r[2] for o in sel for r in o[1])
        print(f"kappa={k}: kappa/sqrt(mu)={k/np.sqrt(0.1):.2f}: gap/(eps0 sqrt mu) on Theta=0.1, 4 directions e, S^+ and S^-: min {mn[0]:+.4f} (phi=({mn[1][0]:+.2f},{mn[1][1]:+.2f}), angle of e {mn[2]}, S^{mn[3]}), max {mx:+.4f}")

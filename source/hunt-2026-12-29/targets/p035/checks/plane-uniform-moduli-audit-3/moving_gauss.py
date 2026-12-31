"""Gaussian averages for the moving law (illustration of Proposition 23 of [V], not a proof).
f = (w_k cos(2 pi k (y-b_k t))/(2 pi k), w_k sin(...)/(2 pi k))_k, sum w_k^2=1, |b_k|<=1, so |f'|=1, |d_t f|<=1; xi standard Gaussian in R^6.
Prints E int lam |D_t T|^2(n_0) / Lambda and E int_{n_0}^{n_0+1} int lam |T'|^2 / Lambda for several A, and the defect of (16.2) for one xi per A.
usage: moving_gauss.py N seed nsamp s0
"""
import sys, re, io, contextlib
import numpy as np
from multiprocessing import Pool
N_, seed_, ns_ = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
src = open("moving_law.py").read()
head = src.split("S = 1.0\ntt =")[0]
s0_ = sys.argv[4] if len(sys.argv) > 4 else "2e-3"
sys.argv = ["moving_law.py", str(N_), "1.0", str(seed_), "0.37", "1.0", "20.0", "2e-3", s0_, "1.0"]
exec(head)
ks = np.array([1, 2, 4]); wk = np.array([0.75, 0.6, 0.0]); wk[2] = np.sqrt(1 - (wk ** 2).sum()); bk = np.array([0.9, -0.7, 0.5])
nu = 6


def fvec(t):
    out = np.zeros((nu, N))
    for i, k in enumerate(ks):
        out[2 * i] = wk[i] * np.cos(2 * np.pi * k * (yg - bk[i] * t)) / (2 * np.pi * k)
        out[2 * i + 1] = wk[i] * np.sin(2 * np.pi * k * (yg - bk[i] * t)) / (2 * np.pi * k)
    return out


RT, AT = 1e-9, 1e-11
S = 2.0
tt = [t0 - 2 * dt, t0 - dt, t0, t0 + dt, t0 + 2 * dt]
wt = np.array([1, -8, 0, 8, -1]) / (12 * dt)
fw = [solve_forward(t, S) for t in tt]
Lam = data(t0)[0].mean()
GX, GW = np.polynomial.legendre.leggauss(8)
XI = np.random.default_rng(1000 + seed_).normal(size=(ns_, nu))
AS = [0.5, 0.75, 1.0, 1.5, 2.0]


def job(arg):
    global A, A1, xi
    j, A = arg
    A1 = K1 * A
    xi = XI[j]
    law = [solve_law(tt[i], fw[i], S) for i in range(5)]
    s = s0
    L = [fw[i]["fields"](s) for i in range(5)]
    v = fw[2]["v"](s)
    T = [law[i](-s) - xi @ L[i][1] for i in range(5)]
    om = sum(wt[i] * T[i] for i in range(5)) + v * (D1 @ T[2])
    lam = L[2][0] ** -2
    a1 = np.mean(lam * om ** 2)
    a2 = 0.0
    for x, w in zip(GX, GW):
        s = np.exp(n0 + (x + 1) / 2)
        c, h, G, al, Q = fw[2]["fields"](s)
        Tp = D1 @ (law[2](-s) - xi @ h)
        a2 += w / 2 * np.mean(c ** -2 * Tp ** 2)
    ph = xi @ L[2][2] / L[2][3]
    return j, A, a1 / Lam, a2 / Lam, np.mean(np.abs(ph) > A)


if __name__ == "__main__":
    jobs = [(j, A_) for A_ in AS for j in range(ns_)]
    with Pool(8) as p:
        R = p.map(job, jobs, chunksize=1)
    R = np.array(R)
    print(f"N={N_} seed={seed_} samples={ns_} Lambda={Lam:.4f}")
    for A_ in AS:
        r = R[R[:, 1] == A_]
        print(f"A={A_}: E int lam|D_t T|^2(n0)/Lam = {r[:,2].mean():.3e} +- {r[:,2].std()/np.sqrt(ns_):.1e};  E int int lam|T'|^2/Lam = {r[:,3].mean():.3e} +- {r[:,3].std()/np.sqrt(ns_):.1e};  mean P(|phat|>A) at n0 = {r[:,4].mean():.4f};  exp(-A^2/2)={np.exp(-A_**2/2):.3f}", flush=True)

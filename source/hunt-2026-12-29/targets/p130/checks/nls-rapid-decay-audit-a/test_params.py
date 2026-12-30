"""Test 5: (4), (5) and Lemma 3(b) for a large random real analytic potential (kappa_i = kappa_i' = K0*exp(-a i), V_1 a fixed trigonometric polynomial).
   lambda_j^{(N)}(v), derivatives by first order perturbation theory in a sine basis of size M."""
import numpy as np, itertools, math
from nls import W_cos, eig
rng = np.random.default_rng(11)
N = 24; M = 90; a = 1.0; K0 = 6.0
Wk = [W_cos(M, k) for k in range(0, 2*N+1)]       # -2cos(kx)
W1 = sum(c*Wk[k] for k, c in {1: 5.0, 2: -4.0, 3: 6.0, 4: 3.0, 7: -2.0}.items())+3*np.eye(M)
kap = np.array([K0*np.exp(-a*i) for i in range(1, N+1)])
def lamB(v, vp):
    W = W1.copy()
    for i in range(1, N+1): W += v[i-1]*Wk[2*i]+vp[i-1]*Wk[2*i-1]
    lam, U = eig(M, W)
    B = np.array([[U[:, j]@(Wk[2*i]@U[:, j]) for i in range(1, N+1)] for j in range(N)])
    Bp = np.array([[U[:, j]@(Wk[2*i-1]@U[:, j]) for i in range(1, N+1)] for j in range(N)])
    return lam[:N], B, Bp
samples = []
for r in range(12):
    v = kap*rng.uniform(-1, 1, N); vp = kap*rng.uniform(-1, 1, N)
    if r < 4: v = kap*rng.choice([-1, 1], N); vp = kap*rng.choice([-1, 1], N)
    samples.append((v, vp)+lamB(v, vp))
j = np.arange(1, N+1)
C1 = max(np.abs(s[2]-j**2).max() for s in samples)
C2 = (np.max([np.abs(s[3]) for s in samples], axis=0)+np.max([np.abs(s[4]) for s in samples], axis=0)).sum(1).max()
print(f"sup|lambda_j-j^2| = {C1:.2f}, sup_j sum_i sup(|d lambda_j/dv_i|+|d lambda_j/dv_i'|) = {C2:.2f}  (sampled)")
E = [s[3]-np.eye(N) for s in samples]
print("row sums |B-1|+|B'| at the first sample, j=1..12:", np.round(np.abs(E[0]).sum(1)+np.abs(samples[0][4]).sum(1), 3)[:12])
print("||E|| =", max(np.abs(x).sum(1).max() for x in E), " (so 1+E is not a small perturbation of 1)")
# (5): choice of e, e' as in Lemma 3 of [B']
def choose(B, Bp, eps, Js):
    Em = B-np.eye(N)
    epp = np.where(j > Js, eps, 0.0)
    r = np.where(j <= Js, eps-Em@epp, 0.0)
    X = np.hstack([np.eye(N)+Em, Bp])
    sol = np.linalg.lstsq(X, r, rcond=None)[0]     # minimal l2 norm solution of (6)
    eh, ehp = sol[:N], sol[N:]
    return np.where(j <= Js, eh, eps), np.where(j <= Js, ehp, 0.0)
for Js in [2, 4, 8, 12, 16]:
    worst = 0; big = 0
    for (v, vp, lam, B, Bp) in samples:
        for t in range(60):
            eps = rng.choice([-1, 0, 1], N)
            e, ep = choose(B, Bp, eps, Js)
            worst = max(worst, np.abs(B@e+Bp@ep-eps).max()); big = max(big, np.abs(e).max(), np.abs(ep).max())
    print(f"  J_*={Js}: max_j |sum(e d+e' d')lambda_j - eps_j| = {worst:.4f} (needs <= 1/8, 1/16 at the centre), max|e| = {big:.2f}")
# Lemma 3(b): Monte Carlo with the true lambda_j(v) in a box of half-side 2^-m around a sample point (linearised + exact check)
Js = 12; C0 = max(C1, C2, 2*Js)
m = 8; side = 2.0**-m
v, vp, lam, B, Bp = samples[5]
lv, _, _ = lamB(v+side*rng.uniform(-1, 1, N), vp+side*rng.uniform(-1, 1, N)*(j <= N))
Jn = 5
n = 200000
print(f"Lemma 3(b): C0={C0:.1f}; J_n={Jn}; ratio  P(|l.omega|<=chi | B)/(16 C0^2 2^m chi), chi = 2^-m/20, linearised frequencies, resonant centre")
low = side*(kap > side)+kap*(kap <= side)           # half sides tau_i
dv = np.hstack([rng.uniform(-1, 1, (n, N))*low, rng.uniform(-1, 1, (n, N))*low])
worst = 0
for t in range(400):
    l = np.zeros(N, int)
    for _ in range(rng.integers(1, 6)): l[rng.integers(0, Jn)] += rng.choice([-1, 1])
    hi = rng.integers(0, 3)
    for _ in range(hi): l[rng.integers(Jn, N)] += rng.choice([-1, 1])
    if not l[:Jn].any(): continue
    g = np.concatenate([l@B, l@Bp])
    x = dv@g; chi = side/20
    c = np.quantile(x, rng.uniform(0, 1))           # shift: worst position of the resonance
    p = (np.abs(x-c) <= chi).mean()
    worst = max(worst, p/(2**m*chi))
print(f"   max over 400 vectors l of P/(2^m chi) = {worst:.3f};  bound 16 C0^2 = {16*C0**2:.0f}")
